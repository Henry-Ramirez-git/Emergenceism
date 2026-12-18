"""Emergent Atelier - Kausaler Emergentismus.

    python main.py                          volles Werk (2D, 1024x1024)
    python main.py --only gravity,walker    nur ausgewählte Artists
    python main.py --series                 Ablationsreihe als Vergleichstafel
    python main.py --3d                     Voxel-Skulptur (.ply / .obj)
    python main.py --verify                 zweimal rechnen, Fingerabdruck vergleichen
"""
import argparse
import copy
from pathlib import Path

from PIL import Image, ImageDraw

from artists.artist_diffusion import DiffusionArtist
from artists.artist_gravity import GravityArtist
from artists.artist_harmonic import HarmonicArtist
from artists.artist_threshold import ThresholdArtist
from artists.artist_walker import WalkerArtist
from config import CONFIG, CONFIG_3D
from core.canvas import Canvas
from core.engine import Engine

# Reihenfolge = Reihenfolge pro Tick. Eine Zeile auskommentieren = Artist entfernt.
ARTISTS = [
    ("gravity", GravityArtist),
    ("harmonic", HarmonicArtist),
    ("diffusion", DiffusionArtist),
    ("walker", WalkerArtist),
    ("threshold", ThresholdArtist),
]

ROOT = Path(__file__).resolve().parent


def build_config(args):
    config = copy.deepcopy(CONFIG)
    if args.three_d:
        for key, value in CONFIG_3D.items():
            if isinstance(value, dict):
                config[key].update(value)
            else:
                config[key] = value
    if args.size:
        config["shape"] = (args.size,) * len(config["shape"])
    if args.ticks:
        config["ticks"] = args.ticks
    if args.no_gif:
        config["snapshot_every"] = 0
    return config


def create(config, names):
    """Frische Engine mit frischen Artists (Artists haben inneren Zustand)."""
    artists = [cls(name, copy.deepcopy(config[name])) for name, cls in ARTISTS if name in names]
    return Engine(Canvas(config["shape"]), artists, config["ticks"],
                  config["snapshot_every"], config["preview_size"])


def render(config, names, out_dir):
    print(f"Artists: {', '.join(names)}")
    engine = create(config, names)
    engine.run()
    engine.export(out_dir, config)
    print(f"Gespeichert in {out_dir}")
    return engine


def series(config, out_dir):
    """Vom Einzelnen zum Ganzen: dieselben Regeln, immer mehr Akteure."""
    stages = [["gravity"], ["gravity", "diffusion", "walker"], [n for n, _ in ARTISTS]]
    sheet = Image.new("RGB", (3 * 600 + 4 * 20, 660), "white")
    draw = ImageDraw.Draw(sheet)
    for i, names in enumerate(stages):
        engine = render(config, names, out_dir / f"series_{i + 1}")
        x = 20 + i * 620
        sheet.paste(engine.canvas.to_image().resize((600, 600), Image.Resampling.LANCZOS), (x, 20))
        draw.text((x, 632), " + ".join(names), fill="black")
    sheet.save(out_dir / "series.png")


def main():
    parser = argparse.ArgumentParser(description="Kausaler Emergentismus")
    parser.add_argument("--only", help="Kommaliste, z. B. gravity,walker")
    parser.add_argument("--3d", dest="three_d", action="store_true")
    parser.add_argument("--series", action="store_true")
    parser.add_argument("--verify", action="store_true")
    parser.add_argument("--size", type=int, help="Kantenlänge (verändert das Werk)")
    parser.add_argument("--ticks", type=int)
    parser.add_argument("--no-gif", action="store_true")
    parser.add_argument("--out", type=Path, default=ROOT / "output")
    args = parser.parse_args()

    config = build_config(args)
    active = [name for name, _ in ARTISTS]
    if args.only:
        wanted = [n.strip() for n in args.only.split(",")]
        unknown = set(wanted) - set(active)
        if unknown:
            parser.error(f"Unbekannte Artists: {', '.join(sorted(unknown))}")
        active = [n for n in active if n in wanted]

    args.out.mkdir(parents=True, exist_ok=True)
    if args.series:
        series(config, args.out)
        return
    engine = render(config, active, args.out)
    if args.verify:
        second = create(config, active)
        second.run(verbose=False)
        same = engine.fingerprint() == second.fingerprint()
        print("Determinismus bestätigt." if same else "ABWEICHUNG zwischen zwei Läufen!")
        raise SystemExit(0 if same else 1)


if __name__ == "__main__":
    main()
