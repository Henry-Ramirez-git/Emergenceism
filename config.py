"""Die DNA des Kunstwerks. Jede Zahl hier verändert das Universum.

Gravitation rechnet in Welteinheiten, alle anderen Positionen sind relativ
zur kürzeren Canvas-Kante; Geschwindigkeiten und Radien sind Pixel/Voxel.
"""

CONFIG = {
    "shape": (1024, 1024),
    "ticks": 2000,
    "snapshot_every": 40,   # ein GIF-Bild alle N Ticks (0 = kein GIF)
    "preview_size": 400,

    "gravity": {
        "G": 1.0, "softening": 0.002, "dt": 0.012, "substeps": 8, "scale": 0.30,
        # Gestörte "Figure-Eight"-Bahn: beginnt geordnet, driftet ins Chaos
        "bodies": [
            {"mass": 1.00, "pos": (-0.97000436, 0.24308753, 0.05), "vel": (0.4662, 0.4324, 0.03)},
            {"mass": 1.01, "pos": (0.97000436, -0.24308753, -0.05), "vel": (0.4662, 0.4324, -0.02)},
            {"mass": 0.98, "pos": (0.0, 0.0, 0.0), "vel": (-0.9324, -0.8647, 0.0)},
        ],
        "colors": [(0.85, 0.22, 0.16), (0.05, 0.45, 0.62), (0.93, 0.62, 0.08)],
        "trail_radius": 1.5, "alpha": 0.5, "energy_radius": 8, "energy": 0.07,
    },
    "harmonic": {
        "period": 160, "radius": 5, "amount": 0.06,
        "rings": [
            {"points": 6, "radius": 0.40, "phase": 0.0},
            {"points": 3, "radius": 0.14, "phase": 0.5},
        ],
    },
    "diffusion": {"rate": 0.245, "decay": 0.9995},
    "walker": {
        "count": 700, "spread": 0.47, "speed": 1.3, "follow": "low",
        "sensor_distance": 14.0, "sensor_angle": 0.55, "turn_angle": 0.22,
        "curl": 0.008, "color": (0.10, 0.12, 0.22), "alpha": 0.2,
    },
    "threshold": {
        "level": 0.3, "color_ticks": 2000,
        "color_early": (0.06, 0.09, 0.20), "color_late": (0.00, 0.55, 0.52),
    },
}

# Abweichungen für den 3D-Modus (--3d)
CONFIG_3D = {
    "shape": (128, 128, 128),
    "ticks": 1200,
    "gravity": {"trail_radius": 1.0, "energy_radius": 3, "energy": 0.45},
    "harmonic": {"radius": 3, "amount": 0.2},
    "diffusion": {"rate": 0.16},
    "walker": {"count": 160, "sensor_distance": 5.0, "speed": 0.8, "alpha": 0.10},
    "threshold": {"level": 0.25, "color_ticks": 1200},
}
