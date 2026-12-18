"""Prinzip: Chemotaxis - schau nach vorn und zur Seite, dreh dich zum höheren Wert."""
import math
import numpy as np
from core.base_artist import BaseArtist, GOLDEN_ANGLE, dcos, dsin


def _unit(v):
    return v / np.sqrt((v * v).sum(axis=1, keepdims=True))


class WalkerArtist(BaseArtist):
    def __init__(self, name, params):
        super().__init__(name, params)
        self.pos = None  # entsteht beim ersten Schritt (braucht die Canvas-Größe)

    def _spawn(self, canvas):
        """Sonnenblumen-Muster: gleichmäßig verteilt, ganz ohne Zufall."""
        pos, heading = [], []
        for i in range(self.params["count"]):
            a = i * GOLDEN_ANGLE
            r = self.params["spread"] * math.sqrt((i + 0.5) / self.params["count"])
            z = dsin(a * 1.7)
            pos.append([r * dcos(a), r * dsin(a), r * z][:canvas.ndim])
            heading.append([-dsin(a), dcos(a), 0.5 * z][:canvas.ndim])
        self.pos = canvas.size / 2 + np.array(pos) * min(canvas.size)
        self.dir = _unit(np.array(heading))

    def _sides(self, d):
        """Senkrechte zur Blickrichtung: links/rechts (in 3D auch oben/unten)."""
        if d.shape[1] == 2:
            u = np.stack([-d[:, 1], d[:, 0]], axis=1)
            return [u, -u]
        ref = np.where(np.abs(d[:, 2:3]) < 0.9, [0.0, 0.0, 1.0], [1.0, 0.0, 0.0])
        u = _unit(np.cross(d, ref))
        v = np.cross(d, u)
        return [u, -u, v, -v]

    def step(self, canvas, tick):
        if self.pos is None:
            self._spawn(canvas)
        p, d = self.params, self.dir
        sign = 1.0 if p["follow"] == "high" else -1.0
        sides = self._sides(d)
        best = sign * canvas.sample(self.pos + d * p["sensor_distance"])
        choice, turned = np.zeros_like(d), np.zeros(len(d), dtype=bool)
        for side in sides:
            look = d * dcos(p["sensor_angle"]) + side * dsin(p["sensor_angle"])
            value = sign * canvas.sample(self.pos + look * p["sensor_distance"])
            better = value > best
            best = np.where(better, value, best)
            choice[better], turned = side[better], turned | better
        # Ohne Reiz: eine sanfte, konstante Kurve
        choice = np.where(turned[:, None], choice, sides[0])
        cos = np.where(turned, dcos(p["turn_angle"]), dcos(p["curl"]))[:, None]
        sin = np.where(turned, dsin(p["turn_angle"]), dsin(p["curl"]))[:, None]
        self.dir = _unit(d * cos + choice * sin)
        self.pos = np.mod(self.pos + self.dir * p["speed"], canvas.size)
        canvas.paint(self.pos, p["color"], p["alpha"], mode="multiply")
