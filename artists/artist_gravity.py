"""Prinzip: Newtons Gravitation, F = G*m1*m2 / (r^2 + eps)  (N-Körper-Problem)."""
import math
import numpy as np
from core.base_artist import BaseArtist


class GravityArtist(BaseArtist):
    def __init__(self, name, params):
        super().__init__(name, params)
        bodies = params["bodies"]
        self.mass = [b["mass"] for b in bodies]
        self.pos = [list(b["pos"]) for b in bodies]
        self.vel = [list(b["vel"]) for b in bodies]
        total = sum(self.mass)
        for d in range(3):  # Schwerpunkt ruht, damit nichts davondriftet
            drift = sum(m * v[d] for m, v in zip(self.mass, self.vel)) / total
            for v in self.vel:
                v[d] -= drift

    def _accelerations(self):
        acc = [[0.0, 0.0, 0.0] for _ in self.mass]
        for i in range(len(self.mass)):
            for j in range(i + 1, len(self.mass)):
                d = [self.pos[j][k] - self.pos[i][k] for k in range(3)]
                r2 = d[0] * d[0] + d[1] * d[1] + d[2] * d[2] + self.params["softening"]
                f = self.params["G"] / (r2 * math.sqrt(r2))
                for k in range(3):
                    acc[i][k] += f * self.mass[j] * d[k]
                    acc[j][k] -= f * self.mass[i] * d[k]
        return acc

    def _advance(self, dt):
        """Velocity-Verlet: halber Kick, Drift, halber Kick (energieerhaltend)."""
        for kick_then_drift in (True, False):
            for p, v, a in zip(self.pos, self.vel, self._accelerations()):
                for k in range(3):
                    v[k] += 0.5 * dt * a[k]
                    if kick_then_drift:
                        p[k] += dt * v[k]

    def _pixels(self, canvas):
        scale = self.params["scale"] * min(canvas.size)
        return canvas.size / 2 + np.array(self.pos)[:, :canvas.ndim] * scale

    def step(self, canvas, tick):
        p = self.params
        before = self._pixels(canvas)
        for _ in range(p["substeps"]):
            self._advance(p["dt"] / p["substeps"])
        after = self._pixels(canvas)
        for i, color in zip(range(len(self.mass)), p["colors"]):
            n = int(np.abs(after[i] - before[i]).max()) + 1   # lückenlose Spur
            t = (np.arange(n) / n)[:, None]
            line = before[i] + (after[i] - before[i]) * t
            canvas.paint(canvas.brush(line, p["trail_radius"]), color, p["alpha"])
            canvas.inject(canvas.brush(after[i:i + 1], p["energy_radius"]), p["energy"])
