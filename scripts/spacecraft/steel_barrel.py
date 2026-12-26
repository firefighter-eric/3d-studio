"""Common stainless stack details. Coordinate stations are local to each reusable section."""

finishes.update(
    {
        "steel-A": ("b6babe", 0.86, 0.285),
        "steel-B": ("bfc1c4", 0.88, 0.264),
        "steel-C": ("b7bbbe", 0.87, 0.308),
        "weld": ("898a86", 0.74, 0.48),
        "insulation": ("deded8", 0.04, 0.82),
        "tile-0": ("3c3e42", 0.05, 0.80),
        "tile-1": ("343539", 0.07, 0.86),
        "tile-2": ("3b3d40", 0.05, 0.85),
        "tile-3": ("414145", 0.06, 0.82),
        "tile-underlay": ("242529", 0.03, 0.94),
    }
)


def ship_radius(z, height):
    # Tangent shoulder blending into the ogive, tip capped by a separate dark heat shield.
    length = workshop.get("forebody", 15.65)
    t = max(0, min(1, (z - height + length) / length))
    return 4.5 * max(0, 1 - t * t) ** 0.744


def rolled_bands(s, z0, z1, num, arc=None):
    for i in range(num):
        a = z0 + (z1 - z0) * i / num
        b = a + (z1 - z0) / num
        key = ("steel-A", "steel-B", "steel-A", "steel-C", "steel-B")[i % 5]
        turn(
            s,
            key,
            [(4.494, a), (4.501, a + 0.029), (4.504, a + 0.19), (4.496, b - 0.048), (4.494, b)],
            112,
            arc=arc,
        )
        band(s, "weld", 4.504, a + 0.009, 0.018, 112, arc)
        for j in range(3):
            az = j * tau / 3 + (i % 3) * 0.41
            if arc is None or arc[0] < az < arc[1]:
                rod(s, "weld", radial(az, 4.501, a + 0.016), radial(az, 4.501, b - 0.011), 0.009, 6)


def raceway(s, a, z0, z1, width, depth, radius=4.49, key="steel"):
    sections = [
        (z0, 0.08, 0.34),
        (z0 + 0.36, 0.61, 0.58),
        (z0 + 0.88, 1, 1),
        (z1 - 0.89, 1, 1),
        (z1 - 0.31, 0.55, 0.7),
        (z1, 0.08, 0.33),
    ]
    rows = []
    for z, k, w in sections:
        rows.append(
            [
                radial(a, radius + k * depth * v, z, w * width * u)
                for u, v in (
                    (-0.5, -0.2),
                    (-0.5, 0.56),
                    (-0.462, 0.85),
                    (-0.34, 1),
                    (0.34, 1),
                    (0.462, 0.85),
                    (0.5, 0.56),
                    (0.5, -0.2),
                )
            ]
        )
    loft(s, key, rows, caps=True)
    for i in range(1, int((z1 - z0) / 1.82)):
        z = z0 + i * 1.82
        plate(s, "weld", a, radius + depth * 0.55, z, width * 1.011, 0.035, depth * 0.99, 0.006)


def service_cover(s, a, z, w=0.65, h=0.79, rad=4.505):
    for key, r, k in (("engine-alloy", 0.01, 1), ("steel-B", 0.031, 0.936)):
        plate(s, key, a, rad + r, z, w * k, h * k, 0.036, 0.015)
    for dx in (-0.4, 0.4):
        for dz in (-0.40, 0, 0.40):
            bolt(s, "titanium", a, rad + 0.046, z + h * dz, 0.02, 0.016, w * dx)
    plate(s, "weld", a, rad + 0.052, z, w * 0.35, 0.052, 0.024, 0.008)
