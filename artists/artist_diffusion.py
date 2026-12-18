"""Prinzip: Wärmeleitung, dE/dt = k * Laplace(E)  (3x3-Kern bzw. 3x3x3 in 3D)."""
import numpy as np
from core.base_artist import BaseArtist


class DiffusionArtist(BaseArtist):
    def step(self, canvas, tick):
        e = canvas.energy
        neighbours = np.zeros_like(e)
        for axis in range(e.ndim):                      # Nachbarn pro Achse addieren
            src = np.moveaxis(e, axis, 0)
            dst = np.moveaxis(neighbours, axis, 0)      # View: schreibt in neighbours
            dst[1:] += src[:-1]
            dst[0] += src[-1]                           # Torus-Rand
            dst[:-1] += src[1:]
            dst[-1] += src[0]
        neighbours -= 2 * e.ndim * e                    # = Laplace-Operator
        neighbours *= self.params["rate"] / e.ndim * 2  # stabil für rate <= 0.25
        e += neighbours
        e *= self.params["decay"]
        e[e < 1e-6] = 0.0                               # winzige Reste verlangsamen die CPU
