"""Das Medium: sichtbare Farbe + unsichtbares Energiefeld auf einem Torus (2D oder 3D).

Konvention: Punkte sind (x, y) bzw. (x, y, z); Arrays sind [y, x] bzw. [z, y, x].
"""
import numpy as np
from PIL import Image


class Canvas:
    def __init__(self, shape):
        if len(shape) not in (2, 3):
            raise ValueError("shape muss (H, W) oder (D, H, W) sein")
        self.shape = tuple(int(n) for n in shape)
        self.ndim = len(self.shape)
        self.size = np.array(self.shape[::-1], dtype=np.float64)  # (W, H[, D])
        self.rgb = np.ones((*self.shape, 3), dtype=np.float32)     # weiße Leinwand
        self.energy = np.zeros(self.shape, dtype=np.float32)
        self.frozen = np.zeros(self.shape, dtype=bool)             # Kristalle
        self.density = None
        if self.ndim == 3:
            self.density = np.zeros(self.shape, dtype=np.float32)
            self.color = self.rgb  # 3D-Name für dieselbe Farbschicht

    # ---------- Vektorisierte Zugriffe (viele Punkte auf einmal) ----------
    def indices(self, points):
        """Punkte (n, ndim) -> Array-Indizes mit Wrap-Around."""
        cells = np.floor(points).astype(np.int64)[:, ::-1]
        return tuple(np.mod(cells, self.shape).T)

    def sample(self, points):
        return self.energy[self.indices(points)]

    def paint(self, points, color, alpha, mode="mix"):
        """mode: 'mix' (Deckfarbe), 'multiply' (subtraktiv), 'add' (additiv)."""
        idx = self.indices(points)
        free = ~self.frozen[idx]                  # Kristalle werden nicht übermalt
        idx = tuple(i[free] for i in idx)
        old = self.rgb[idx]
        color = np.asarray(color, dtype=np.float32)
        alpha = np.float32(alpha)
        if mode == "multiply":
            new = old * (1 - alpha * (1 - color))
        elif mode == "add":
            new = old + color * alpha
        else:
            new = old * (1 - alpha) + color * alpha
        self.rgb[idx] = new
        if self.density is not None:
            self.density[idx] += alpha * (1 - self.density[idx])

    def inject(self, points, amount):
        np.add.at(self.energy, self.indices(points), np.float32(amount))

    def brush(self, points, radius):
        """Erweitert jeden Punkt zu einer Scheibe (2D) bzw. Kugel (3D)."""
        r = int(radius)
        axis = np.arange(-r, r + 1)
        grid = np.stack(np.meshgrid(*[axis] * self.ndim, indexing="ij"), -1)
        offsets = grid.reshape(-1, self.ndim)
        offsets = offsets[(offsets ** 2).sum(1) <= radius * radius]
        return (points[:, None, :] + offsets[None, :, :]).reshape(-1, self.ndim)

    # ---------- Einzelpunkt-Schnittstelle ----------
    def _point(self, x, y, z):
        return np.array([[x, y] if self.ndim == 2 else [x, y, z or 0]], dtype=np.float64)

    def get_state_at(self, x, y, z=None):
        return float(self.sample(self._point(x, y, z))[0])

    def deposit_color(self, x, y, color, alpha, z=None, mode="mix"):
        self.paint(self._point(x, y, z), color, alpha, mode)

    def add_energy(self, x, y, amount, z=None):
        self.inject(self._point(x, y, z), amount)

    # ---------- Abgeleitete Felder, Stabilität, Bild ----------
    @property
    def gradient_x(self):
        return (np.roll(self.energy, -1, -1) - np.roll(self.energy, 1, -1)) * 0.5

    @property
    def gradient_y(self):
        return (np.roll(self.energy, -1, -2) - np.roll(self.energy, 1, -2)) * 0.5

    def clamp(self):
        for layer in (self.rgb, self.energy, self.density):
            if layer is not None:
                np.clip(layer, 0.0, 1.0, out=layer)

    def to_array(self):
        """8-Bit-RGB. In 3D: Blick entlang z auf den jeweils dichtesten Voxel."""
        rgb = self.rgb
        if self.ndim == 3:
            z = self.density.argmax(axis=0)[None]
            alpha = np.take_along_axis(self.density, z, 0)[0][..., None]
            color = np.take_along_axis(self.rgb, z[..., None], 0)[0]
            rgb = color * alpha + (1 - alpha)
        return (rgb * 255.0 + 0.5).astype(np.uint8)

    def to_image(self):
        return Image.fromarray(self.to_array())
