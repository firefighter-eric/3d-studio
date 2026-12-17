"""First-generation Dragon exterior. Local origins at the base of each module."""

finishes.update(
    {
        "tps-tiles": ("eeeae4", 0.115, 0.55),
        "parachute-door": ("dedacf", 0.26, 0.41),
        "draco": ("403129", 0.61, 0.39),
        "sapphire": ("142739", 0.41, 0.125),
        "insulation": ("c0b6a6", 0.58, 0.53),
        "gasket": ("423d3d", 0.16, 0.57),
    }
)


def envelope(points, z):
    if z < points[0][1]:
        return points[0][0]
    for (r1, z1), (r2, z2) in zip(points, points[1:]):
        if z1 <= z <= z2 and z2 > z1:
            return r1 + (r2 - r1) * (z - z1) / (z2 - z1)
    return points[-1][0]


def conform(s, profile):
    # Develop small panels and markings on a cylinder, then wind onto the local cone.
    s["v"] = [
        (x * (1 + dr), y * (1 + dr), z)
        for x, y, z in s["v"]
        for dr in [(envelope(profile, z) - 1.5) / sqrt(x * x + y * y)]
    ]


def rounded_panel(s, az, z, w, h, radius, paint, border=0.019, lip=0.008, edge="seal"):
    # Thin, radiused hatch edges conform to the tapered hull.
    for mat, r, b in ((edge, 1.503 + lip, 0), (paint, 1.507 + lip, border)):
        outline = []
        for i in range(4):
            for t in circle(i * pi / 2, (i + 1) * pi / 2, 7):
                x = (1 if i == 0 or i == 3 else -1) * (w / 2 - radius)
                y = (1 if i < 2 else -1) * (h / 2 - radius)
                outline.append((x + (radius - b) * cos(t), y + (radius - b) * sin(t)))
        decal(s, mat, az, r, z, outline)


def cargo_tunnel(s):
    # CBM rim, hatch and external keepers. Local z=3.05 under the nose cover.
    drum(s, "shadow", 0.965, 2.96, 2.995, 120)
    drum(s, "ivory", 0.729, 2.992, 3.012, 120, bevel=0.008)
    ring(s, "gasket", 0.708, 3.012, 0.025, 112)
    ring(s, "brushed-aluminium", 0.839, 3.058, 0.039, 120)
    for i in range(16):
        a = tau * i / 16
        plate(s, "titanium", a, 0.836, 3.06, 0.104, 0.091, 0.154, 0.013)
        x, y, _ = radial(a, 0.837, 0)
        drum(s, "brass", 0.027, 3.106, 3.123, 8, (x, y, 0))
        if i % 4 == 0:
            plate(s, "titanium", a + 0.196, 0.698, 3.04, 0.114, 0.109, 0.173, 0.017)
            plate(s, "steel", a + 0.196, 0.71, 3.09, 0.061, 0.046, 0.191, 0.011)


def cots_capsule(parent, datum, show_jets=True):
    capsule = node("dragon-capsule", parent, (0, 0, datum))
    s = skin()
    turn(
        s,
        "carbon",
        [(0, 0), (0.58, 0.022), (1.17, 0.075), (1.59, 0.131), (1.773, 0.192), (1.798, 0.219), (1.798, 0.282)],
        176,
    )
    turn(
        s,
        "ivory",
        [(1.68, 0.141), (1.729, 0.042), (1.807, 0.047), (1.823, 0.067), (1.823, 0.16), (1.809, 0.226)],
        176,
    )
    band(s, "brushed-aluminium", 1.825, 0.083, 0.038, 176)
    for a in circle(0, tau, 32)[:-1]:
        bolt(s, "steel", a, 1.823, 0.137, 0.012, 0.006)
    turn(s, "gasket", [(1.777, 0.212), (1.813, 0.237), (1.818, 0.312)], 176)
    profile = [
        (1.814, 0.283),
        (1.83, 0.319),
        (1.83, 0.44),
        (1.815, 0.547),
        (1.765, 0.758),
        (1.598, 1.316),
        (1.369, 2.08),
        (1.167, 2.762),
        (1.107, 2.956),
        (1.089, 3.01),
    ]
    turn(s, "tps-tiles", profile + [(0.91, 3.01), (0.895, 2.976)], 192)
    # The lower band is broken by the thruster groups and recovery doors.
    for z in (0.37, 0.649, 0.736, 1.27, 1.34, 2.061, 2.104, 2.777, 2.979):
        ring(s, "ivory", envelope(profile, z), z, 0.006 if z > 1 else 0.008, 144, 6)
    for i in range(12):
        a = tau * (i + 0.5) / 12
        tube(s, "ivory", [radial(a, r + 0.001, z) for r, z in profile], 0.005, 6)
        for z in (0.393, 0.703, 1.308, 2.083, 2.764):
            bolt(s, "steel", a, envelope(profile, z) + 0.001, z, 0.009, 0.005)
    cargo_tunnel(s)
    finish(s, "thermal-shell-and-hatch", capsule)
    panels = skin()
    for a in (0, pi):
        rounded_panel(panels, a, 1.007, 1.019, 0.515, 0.106, "enamel")
        rounded_panel(panels, a, 1.78, 1.053, 0.732, 0.132, "tps-tiles", 0.018)
        for dx in (-0.375, 0.375):
            for z in (0.857, 1.155):
                bolt(panels, "steel", a + dx / 1.5, 1.526, z, 0.03, 0.01, n=24)
                bolt(panels, "seal", a + dx / 1.5, 1.535, z, 0.014, 0.006, n=8)
        decal(panels, "brass", a, 1.528, 1.03, [(-0.112, 0.075), (0.112, 0.075), (0, -0.097)])
        for d in (-1, 1):
            rounded_panel(panels, a + d * 0.827, 1.854, 0.385, 0.536, 0.157, "enamel", 0.013, 0.007, "ivory")
            rounded_panel(
                panels, a + d * 1.135, 2.455, 0.441, 0.437, 0.061, "parachute-door", 0.014, 0.004, "ivory"
            )
    for a in (pi / 2, 3 * pi / 2):
        rounded_panel(panels, a, 1.685, 1.37, 1.203, 0.172, "enamel", 0.016, 0.009, "seam")
        rounded_panel(panels, a, 2.627, 0.922, 0.563, 0.092, "tps-tiles", 0.015, 0.005, "seam")
    conform(panels, profile)
    finish(panels, "curved-access-doors", capsule)
    if not show_jets:
        return capsule
    jets = skin()
    for k in range(4):
        a = pi / 4 + k * pi / 2
        for j in range(4 + k % 2):
            az = a + (0.052 if j % 2 == 0 else -0.052)
            z = 0.81 + 0.119 * (j // 2)
            r = envelope(profile, z)
            for key, rad, off in (
                ("draco", 0.074, 0.008),
                ("titanium", 0.06, 0.016),
                ("shadow", 0.051, 0.022),
            ):
                rod(jets, key, radial(az, r - 0.018, z - 0.012), radial(az, r + off, z + off * 0.31), rad, 24)
    finish(jets, "draco-recesses", capsule)
    return capsule


def cots_nose(parent, datum, logo=True):
    part = node("nose-cover", parent, (0, 0, datum))
    s = skin()
    cap = [(1.092, 0), (1.095, 0.032), (1.022, 0.282)]
    slope = 0.292
    radius = (1.095 - 1.358 * slope) * (sqrt(1 + slope**2) + slope)
    for a in circle(0.284, pi / 2, 37):
        cap.append((radius * cos(a), 1.39 - radius * (1 - sin(a))))
    turn(s, "enamel", cap, 192)
    turn(s, "ivory", [(max(0, r - 0.03), z - 0.016 if z > 0.03 else z) for r, z in cap][::-1] + [cap[0]], 144)
    ring(s, "gasket", 1.092, 0.007, 0.008, 144)
    for i in range(24):
        bolt(s, "ivory", i * tau / 24, 1.094, 0.035, 0.012, 0.004)
    drum(s, "spun-bronze", 0.114, 1.379, 1.39, 64, bevel=0.005)
    for i in range(4):
        a = pi / 4 + i * pi / 2
        plate(s, "ivory", a, 1.087, 0.041, 0.132, 0.071, 0.044, 0.014)
        for dx in (-0.041, 0.041):
            bolt(s, "steel", a, 1.108, 0.043, 0.008, 0.003, dx)
    finish(s, "ascent-cap", part)
    if not logo:
        return
    ink = skin()
    for a in (0, pi):
        spacex(ink, a, 1.506, 0.227, 0.231, False, "navy", "enamel")
    conform(ink, cap)
    finish(ink, "nose-wordmark", part)


def cots_trunk(parent, level, covered):
    trunk = node("unpressurized-trunk", parent, (0, 0, level))
    s = skin()
    turn(
        s,
        "ceramic-white",
        [(1.73, 0.007), (1.808, 0.007), (1.823, 0.023), (1.823, 2.774), (1.795, 2.81), (1.71, 2.839)],
        176,
    )
    turn(s, "insulation", [(1.71, 2.84), (1.756, 2.795), (1.756, 0.018), (1.733, 0.007)], 160)
    for z in (0.058, 0.449, 1.966, 2.718):
        band(s, "ivory", 1.827, z, 0.033, 160)
    for z in (0.08, 1.029, 2.08, 2.749):
        ring(s, "brushed-aluminium", 1.751, z, 0.022, 112)
    for i in range(24):
        a = tau * i / 24
        plate(s, "titanium", a, 1.739, 1.44, 0.028, 2.733, 0.038)
        for z in (0.111, 2.651):
            bolt(s, "titanium", a, 1.827, z, 0.014, 0.006)
        if i % 3 == 0:
            hatch(s, a, 0.341, 0.326, 0.328, 1.824, "enamel")
            plate(s, "seal", a, 1.829, 2.493, 0.151, 0.058, 0.022)
            rod(s, "titanium", radial(a, 1.726, 0.102), radial(a + 0.24, 1.734, 0.638), 0.017)
            plate(s, "gasket", a, 1.655, 2.853, 0.159, 0.102, 0.165, 0.018)
    for a in (0, pi):
        hatch(s, a, 1.016, 0.88, 0.801, 1.824, "ceramic-white")
        for d in (-1, 1):
            plate(s, "ivory", a + 0.371 * d, 1.837, 1.288, 0.057, 1.634, 0.037, 0.015)
    for a in (pi / 2, 3 * pi / 2):
        plate(s, "titanium", a, 1.824, 1.564, 0.488, 0.788, 0.188, 0.04)
        for z in (1.345, 1.667):
            rod(s, "steel", radial(a, 1.839, z), radial(a, 2.008, z), 0.097, 36)
    finish(s, "trunk-ring-and-interior", trunk)
    if not covered:
        return trunk
    for side, a in zip(("port", "starboard"), (pi / 2, 3 * pi / 2)):
        cover = skin()
        # Rounded side panniers for the stowed wings. Width follows the hull.
        rows = []
        for z, amount in (
            (0.054, 0.18),
            (0.083, 0.48),
            (0.158, 0.8),
            (0.262, 0.965),
            (0.414, 1),
            (2.404, 1),
            (2.555, 0.96),
            (2.69, 0.704),
            (2.778, 0.406),
            (2.806, 0.02),
        ):
            rows.append(
                [
                    radial(
                        a + u * 0.504,
                        1.776 + (0.34 - 0.049 * u * u) * amount * min(1, sqrt(max(0, 1 - u**6)) * 1.193),
                        z,
                    )
                    for u in circle(-1, 1, 54)
                ]
            )
        loft(cover, "enamel", rows, closed=False)
        for d in (-1, 1):
            for z in (0.643, 1.992):
                plate(cover, "ivory", a + 0.438 * d, 2.036, z, 0.073, 0.097, 0.019, 0.009)
        hatch(cover, a, 0.82, 0.371, 0.168, 2.117, "ceramic-white")
        finish(cover, "array-shroud-" + side, trunk)
    return trunk


finishes["spun-bronze"] = ("946347", 0.56, 0.42)


def dragon_on_ascent(parent, level):
    vehicle = node("dragon", parent, (0, 0, level))
    cots_trunk(vehicle, 0, True)
    cots_capsule(vehicle, 2.8)
    cots_nose(vehicle, 5.81)
