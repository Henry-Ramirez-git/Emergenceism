"""Prinzip: Phasenübergang - über der Schwelle erstarrt das Feld zum Kristall."""
import numpy as np
from core.base_artist import BaseArtist


class ThresholdArtist(BaseArtist):
    def step(self, canvas, tick):
        p = self.params
        mask = canvas.energy >= p["level"]
        if not mask.any():
            return
        # Farbe wandert langsam mit der Zeit: "Jahresringe" des Wachstums
        t = min(tick / p["color_ticks"], 1.0)
        a, b = np.float32(p["color_early"]), np.float32(p["color_late"])
        color = a * np.float32(1 - t) + b * np.float32(t)
        fresh = mask & ~canvas.frozen
        canvas.rgb[fresh] = color
        canvas.frozen |= mask
        if canvas.density is not None:
            canvas.density[fresh] = 1.0
        canvas.energy[mask] = 0.0                        # Energie ist "verbraucht"
