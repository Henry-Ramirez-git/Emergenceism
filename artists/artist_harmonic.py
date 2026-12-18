"""Prinzip: Schwingung - symmetrische Impulse im Takt von sin(tick * freq)."""
import numpy as np
from core.base_artist import BaseArtist, TAU, dcos, dsin


class HarmonicArtist(BaseArtist):
    def _sources(self, canvas):
        p = self.params
        points = []
        for ring in p["rings"]:
            for i in range(ring["points"]):
                a = TAU * i / ring["points"] + ring["phase"]
                xyz = [ring["radius"] * dcos(a), ring["radius"] * dsin(a), 0.0]
                points.append(xyz[:canvas.ndim])
        return canvas.size / 2 + np.array(points) * min(canvas.size)

    def step(self, canvas, tick):
        wave = dsin(TAU * tick / self.params["period"])
        if wave > 0:
            area = canvas.brush(self._sources(canvas), self.params["radius"])
            canvas.inject(area, self.params["amount"] * wave)
