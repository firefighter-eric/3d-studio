"""Visible nozzle and aft trim for the 2010 concepts. No flight article exists.
All fastening, rib and plumbing details are illustrative.
"""

finishes.update(
    {
        "liner-graphite": ("453b37", 0.61, 0.493),
        "liner-sand": ("847365", 0.70, 0.408),
        "brazed-rim": ("baa393", 0.79, 0.344),
        "aft-felt": ("352f30", 0.04, 0.91),
        "alloy-wrap": ("a0a1a6", 0.62, 0.32),
    }
)


def concept_nozzle(parent, radius, height, vacuum=False):
    pivot = node("upper-exit" if vacuum else "nozzle-collar", parent)
    s = skin()
    r, h = radius, height

    def contour(u):
        # Normalised bell silhouette in the contemporary Merlin 2 illustration.
        return (
            r * (1 - 0.267 * u - 0.229 * u * u - 0.202 * u**5)
            if not vacuum
            else r * (1 - 0.242 * u - 0.241 * u * u - 0.262 * u**4)
        )

    ts = circle(0, 1, 42)
    turn(s, "alloy-wrap" if vacuum else "bell-alloy", [(contour(t), 0.028 + h * 0.756 * t) for t in ts], 112)
    turn(s, "liner-graphite", [(contour(t) - r * 0.035, 0.028 + h * 0.756 * t) for t in ts[::-1]], 112)
    turn(
        s,
        "brazed-rim",
        [
            (r * 0.963, 0.043),
            (r * 0.964, 0.014),
            (r * 0.972, 0.003),
            (r * 0.983, 0),
            (r * 0.999, 0),
            (r * 1.008, 0.007),
            (r * 1.012, 0.021),
            (r * 1.011, 0.042),
            (r * 0.99, 0.056),
        ],
        128,
    )
    ring(s, "rim", r * 1.009, 0.036, 0.009, 112)
    for i in range(16):
        z = 0.033 + 0.72 * h * i / 16
        d = contour(i / 16 * 0.952)
        band(s, "liner-sand" if i < 4 else "heat", d - 0.037 * r, z + 0.027, 0.008, 112)
    for i in range(10):
        u = 0.061 + i * 0.075
        ring(
            s,
            "titanium" if i % 3 else "brazed-rim",
            contour(u),
            0.028 + 0.756 * h * u,
            0.018 if i % 3 else 0.031,
            96,
            6,
        )
    for i in range(32):
        a = tau * i / 32
        tube(
            s,
            "rim" if i % 4 else "engine-alloy",
            [radial(a, contour(u) + 0.002, 0.028 + h * 0.756 * u) for u in ts[1:40:2]],
            0.009,
            6,
        )
    at = 0.028 + 0.756 * h
    throat = contour(1)
    turn(
        s,
        "heat",
        [(throat * 0.9, at + 0.06), (throat * 0.82, at + 0.037), (throat - r * 0.036, at - 0.01)],
        80,
    )
    drum(s, "shadow", throat, at + 0.041, at + 0.074, 96)
    turn(
        s,
        "engine-alloy",
        [(throat, at - 0.003), (throat, at + 0.02), (0.461 * r, 0.86 * h), (0.441 * r, 0.933 * h)],
        96,
    )
    for z, q in ((0.788, 0.384), (0.862, 0.469), (0.892, 0.462)):
        ring(s, "steel", q * r, z * h, 0.022, 88)
    drum(s, "seal", 0.528 * r, 0.89 * h, h, 96, bevel=0.037)
    ring(s, "titanium", 0.514 * r, h - 0.051, 0.029, 80)
    finish(s, "flared-bell", pivot)
    trim = skin()
    for a in circle(0, tau, 8)[:-1]:
        for j in range(3):
            b = a + (j - 1) * 0.098
            bolt(trim, "steel", b, r * 0.526, h - 0.11, 0.021, 0.021)
        pipe(
            trim,
            "steel" if vacuum else "engine-alloy",
            [
                radial(a, 0.63 * r, 0.604 * h),
                radial(a, 0.724 * r, 0.674 * h),
                radial(a, 0.727 * r, 0.872 * h),
                radial(a, 0.816 * r, h),
            ],
            0.045,
            14,
        )
        rod(trim, "rim", radial(a, 0.727 * r, 0.708 * h), radial(a, 0.731 * r, 0.775 * h), 0.064, 20)
        if not vacuum:
            pipe(
                trim,
                "copper" if a < pi else "steel",
                [
                    radial(a + 0.283, r * 0.539, h - 0.07),
                    radial(a + 0.331, r * 0.692, 0.887 * h),
                    radial(a + 0.327, r * 0.626, 0.671 * h),
                    radial(a + 0.516, r * 0.749, 0.50 * h),
                ],
                0.021,
            )
    finish(trim, "suspended-trim", pivot)


def concept_deck(parent, core, level, locations, radius):
    master = node("large-bell", parent)
    concept_nozzle(master, radius, level)
    motors(parent, "merlin-2", locations, master)
    s = skin()
    drum(s, "aft-felt", core - 0.054, level, level + 0.231, 160, bevel=0.034)
    ring(s, "steel", core - 0.109, level + 0.044, 0.065, 144)
    for anchor, a in locations:
        for fraction, wire in ((0.937, 0.037), (0.71, 0.016), (0.601, 0.021)):
            ring(s, "titanium", fraction * radius, level - 0.018, wire, 80, 8, anchor)
        for j in range(18):
            b = a + tau * j / 18
            offset = Vector(anchor) + Vector(radial(b, radius * 0.868, level - 0.063))
            drum(s, "steel" if j % 3 else "brass", 0.025, 0, 0.081, 6, offset)
    finish(s, "aft-recess", parent)
