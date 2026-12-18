"""STARLINK-1130. Keep a removable optical layer over the early V1 geometry."""


def dark_trial(root):
    finishes.update(
        {
            "specular-black": ("16171d", 0.18, 0.259),
            "black-applique": ("24252a", 0.066, 0.763),
            "paint-edge": ("18191c", 0.22, 0.314),
        }
    )
    commercial_link(root)
    # The offset is for depth separation at gallery scale. It does not model a measured paint thickness.
    for target in list(workshop["scene"].objects):
        key = target["part"]
        s = skin()
        if key.startswith("phased-face-"):
            clipped_pad(s, "paint-edge", 0, 0, -0.00105, 0.4994, 0.4944, 0.00125, 0.032)
            clipped_pad(s, "specular-black", 0, 0, -0.00153, 0.496, 0.491, 0.00065, 0.031)
        elif key in ("left-reflector", "right-reflector"):
            # Match the local curvature of the dish rather than putting a disc over the bowl.
            curve = [(0.08794 * t, 0.025 * (0.08794 * t / 0.09) ** 2) for t in circle(0, 1, 32)]
            turn(
                s,
                "specular-black",
                [(r, h - 0.00023) for r, h in curve] + [(r, h + 0.0011) for r, h in curve[::-1]],
                96,
            )
            turn(s, "paint-edge", [(0.087, 0.02438), (0.0885, 0.0246), (0.088, 0.0254), (0.087, 0.02438)], 96)
            drum(s, "black-applique", 0.0125, 0.0576, 0.07345, 40, bevel=0.00144)
        elif key == "four-bearing-brackets":
            for d in (-1, 1):
                w = 0.76 if d > 0 else 0.988
                x = d * (0.183 + w / 2)
                box(s, "black-applique", (x, 0.402, 0.147), (w - 0.015, 0.00217, 0.068), bevel=0.00059)
                box(s, "black-applique", (x, 0.5743, 0.147), (w - 0.016, 0.00244, 0.068), bevel=0.00062)
        elif key == "transverse-electronics":
            for j in range(13):
                x = (j - 6) * 0.175
                for d in (-1, 1):
                    box(
                        s,
                        "black-applique",
                        (x, 0.345 + d * 0.0317, 0.137),
                        (0.161, 0.0017, 0.04),
                        bevel=0.0006,
                    )
            for j in (2, 3):
                x = (j - 1.5) * 0.633
                pad = 0 if j == 2 else 0.004
                for d in (-1, 1):
                    box(
                        s,
                        "black-applique",
                        (x, -0.431 + d * 0.0587, 0.141 + pad),
                        (0.516, 0.0018, 0.058),
                        bevel=0.00066,
                    )
        else:
            continue
        finish(s, "optical-layer-" + key, target, darkTrial=True)
