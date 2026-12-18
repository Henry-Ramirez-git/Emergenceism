"""Orchestrator: Tick-Schleife, Snapshots und Export (PNG, GIF, JSON, PLY, OBJ)."""
import hashlib
import json
import time
from pathlib import Path

import numpy as np
from PIL import Image


class Engine:
    def __init__(self, canvas, artists, ticks, snapshot_every=0, preview_size=512):
        self.canvas, self.artists, self.ticks = canvas, artists, ticks
        self.snapshot_every, self.preview_size = snapshot_every, preview_size
        self.frames = []

    def run(self, verbose=True):
        start = time.time()
        for tick in range(self.ticks):
            for artist in self.artists:               # feste Reihenfolge!
                artist.step(self.canvas, tick)
            self.canvas.clamp()
            if self.snapshot_every and (tick + 1) % self.snapshot_every == 0:
                self._snapshot()
            if verbose and (tick + 1) % max(1, self.ticks // 10) == 0:
                print(f"  Tick {tick + 1}/{self.ticks}  ({time.time() - start:.1f} s)")
        return self.canvas

    def _snapshot(self):
        image = self.canvas.to_image()
        scale = self.preview_size / max(image.size)
        size = (round(image.width * scale), round(image.height * scale))
        self.frames.append(image.resize(size, Image.Resampling.LANCZOS))

    def fingerprint(self):
        """SHA-256 über den kompletten Endzustand - zum Beweis des Determinismus."""
        digest = hashlib.sha256()
        for layer in (self.canvas.rgb, self.canvas.energy, self.canvas.density):
            if layer is not None:
                digest.update(np.ascontiguousarray(layer).tobytes())
        return digest.hexdigest()

    def export(self, out_dir, config):
        out = Path(out_dir)
        out.mkdir(parents=True, exist_ok=True)
        self.canvas.to_image().save(out / "final_artwork.png")
        if self.frames:
            hold = [self.frames[-1]] * 20             # Endbild kurz stehen lassen
            self.frames[0].save(out / "emergence.gif", save_all=True,
                                append_images=self.frames[1:] + hold, duration=80, loop=0)
        if self.canvas.ndim == 3:
            export_ply(self.canvas, out / "sculpture.ply")
            export_obj(self.canvas, out / "sculpture.obj")
        manifest = {
            "kunstform": "Kausaler Emergentismus",
            "artists": [a.name for a in self.artists],
            "config": config,
            "numpy_version": np.__version__,
            "sha256": self.fingerprint(),
        }
        (out / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")


def export_ply(canvas, path, level=0.35):
    """Farbige Punktwolke: ein Punkt pro ausreichend dichtem Voxel."""
    z, y, x = np.nonzero(canvas.density > level)
    fields = [(n, "<f4") for n in "xyz"] + [(n, "u1") for n in ("red", "green", "blue")]
    data = np.empty(len(x), dtype=fields)
    data["x"], data["y"], data["z"] = x, y, z
    rgb = (canvas.rgb[z, y, x] * 255 + 0.5).astype(np.uint8)
    data["red"], data["green"], data["blue"] = rgb.T
    header = ["ply", "format binary_little_endian 1.0", f"element vertex {len(x)}"]
    header += [f"property float {n}" for n in "xyz"]
    header += [f"property uchar {n}" for n in ("red", "green", "blue")]
    with open(path, "wb") as f:
        f.write(("\n".join(header + ["end_header"]) + "\n").encode("ascii"))
        f.write(data.tobytes())


def export_obj(canvas, path, level=0.35):
    """Würfel-Oberfläche: nur Flächen, hinter denen kein Nachbarvoxel liegt."""
    solid = np.pad(canvas.density > level, 1)
    vertex_ids, faces = {}, []
    for axis in range(3):
        for side in (0, 1):
            exposed = solid & ~np.roll(solid, 1 - 2 * side, axis=axis)
            u, v = [a for a in range(3) if a != axis]
            flip = (side == 1) == (axis != 1)          # Normalen zeigen nach außen
            for cell in np.argwhere(exposed):
                quad = []
                for du, dv in ((0, 0), (1, 0), (1, 1), (0, 1)):
                    corner = cell.copy()
                    corner[axis] += side
                    corner[u] += du
                    corner[v] += dv
                    key = tuple(corner[::-1].tolist())  # (x, y, z)
                    quad.append(vertex_ids.setdefault(key, len(vertex_ids) + 1))
                faces.append(quad if flip else quad[::-1])
    with open(path, "w", encoding="ascii") as f:
        f.writelines(f"v {x} {y} {z}\n" for x, y, z in vertex_ids)
        f.writelines("f {} {} {} {}\n".format(*q) for q in faces)
