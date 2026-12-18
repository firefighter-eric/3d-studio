"""Early ships. Ring stock, welded panel sections, instrument openings and hardware."""

finishes.update(
    {
        "sheen-steel": ("c0c3c3", 0.89, 0.215),
        "mill-steel": ("c7c7c3", 0.85, 0.267),
        "tinted-steel": ("b1b5b8", 0.86, 0.277),
        "weld": ("8e887e", 0.82, 0.356),
        "weld-gold": ("a39279", 0.8, 0.326),
        "scorched": ("625c58", 0.73, 0.473),
        "brushed-steel": ("cbcfd1", 0.69, 0.353),
    }
)


def shell_sections(s, lo, hi, count, panels=1, width=4.5, dent=0.004, polish=False):
    """Use a common outer tangent for seams and flat weld beads with varying sheet deflection."""
    palette = (
        ("sheen-steel", "mill-steel", "sheen-steel", "mill-steel", "tinted-steel")
        if polish
        else ("steel", "mill-steel", "steel", "mill-steel", "tinted-steel")
    )
    height = (hi - lo) / count
    for i in range(count):
        z = lo + i * height
        offset = (i % 2) * 0.038 + (i % 3) * 0.369

        def point(a, t):
            wave = (
                sin(5 * a + z) * sin(t * 4.5 + z)
                + 0.54 * cos(17 * a + z + 4 * t)
                + 0.38 * sin(23 * a + cos(t * 7) + i * 0.39)
            )
            rho = width - 0.007 * (1 - t) ** 6 - 0.003 * t**9 + dent * wave * sin(pi * t)
            return radial(a, rho, z + t * height)

        for j in range(panels):
            start = offset + j * tau / panels
            end = start + tau / panels
            key = palette[(i * 2 + j) % 5]
            steps = 144 // panels
            loft(
                s,
                key,
                [
                    [point(a, t) for a in circle(start, end, steps)]
                    for t in (0, 0.026, 0.14, 0.35, 0.55, 0.79, 0.946, 0.99, 1)
                ],
                closed=False,
            )
            tube(s, "weld", [point(start, t) for t in circle(0, 1, 12)], 0.009, 6)
        band(s, "weld-gold" if i % 4 == 3 else "weld", width + 0.003, z + 0.006, 0.021, 144)
        band(s, "brushed-steel", width + 0.004, z + 0.023, 0.009, 144)


def twin_port(s, a, z, r=4.5, scale=1):
    for key, start, size, depth in (
        ("weld", -0.117, 0.759, 0.132),
        ("engine-alloy", 0.007, 0.691, 0.031),
        ("mill-steel", 0.029, 0.645, 0.039),
    ):
        bolt(s, key, a, r + start, z, size * scale, depth, n=72)
    for d in (-1, 1):
        for key, start, size, depth in (
            ("titanium", 0.061, 0.243, 0.044),
            ("rim", 0.099, 0.211, 0.028),
            ("shadow", 0.121, 0.161, 0.017),
        ):
            bolt(s, key, a, r + start, z, size * scale, depth, d * 0.263 * scale, 40)
    for j in range(18):
        theta = tau * j / 18
        bolt(
            s,
            "rim",
            a,
            r + 0.064,
            z + 0.567 * scale * sin(theta),
            0.028 * scale,
            0.037,
            0.567 * scale * cos(theta),
            8,
        )


def joint_cover(s, a, z0, z1, w, d, r=4.494):
    shape = [
        (-0.5, -0.36),
        (-0.5, 0.59),
        (-0.474, 0.79),
        (-0.386, 0.926),
        (-0.211, 0.987),
        (0, 1),
        (0.211, 0.987),
        (0.386, 0.926),
        (0.474, 0.79),
        (0.5, 0.59),
        (0.5, -0.36),
    ]
    loft(
        s,
        "mill-steel",
        [
            [radial(a, r + d * k * v, z, w * u) for u, v in shape]
            for z, k in (
                (z0, 0.9),
                (z0 + 0.073, 1),
                (z1 - 0.984, 1),
                (z1 - 0.55, 0.781),
                (z1 - 0.178, 0.31),
                (z1, 0.035),
            )
        ],
        caps=True,
    )
    for j in range(int((z1 - z0) / 1.28)):
        z = z0 + 0.106 + j * 1.28
        tube(s, "weld", [radial(a, r + d * v, z, w * u) for u, v in shape], 0.012, 7)


def openwork_panel():
    # One repeating sector of the ribbed skirt. The square lattice and circular
    # holes are open mesh. Their light edges are visible from the engine camera.
    s = skin()
    step = tau / 108
    for k in range(9):
        a = step * (k + 0.5)
        plate(s, "engine-alloy", a - step / 2, 4.365, 2.299, 0.041, 4.411, 0.176, 0.008)
        for j in range(17):
            z = 0.227 + 0.249 * j
            # Clockwise in the local X/Z plane so the lit side faces the centre.
            rows = [[], [], []]
            for angle in circle(0, -tau, 12)[:-1]:
                u, v = cos(angle), sin(angle)
                edge = max(abs(u), abs(v))
                rows[0].append(radial(a, 4.317, z + 0.1245 * v / edge, 0.126 * u / edge))
                rows[1].append(radial(a, 4.317, z + 0.058 * v, 0.058 * u))
                rows[2].append(radial(a, 4.359, z + 0.047 * v, 0.047 * u))
            loft(s, "bell-alloy" if k % 2 else "titanium", rows)
    for z in (1.491, 3.647, 4.344):
        for u in (-0.11, 0.11):
            turn(
                s,
                "steel",
                [(4.445, z + u + 0.02), (4.192, z + u + 0.02), (4.192, z + u - 0.02), (4.445, z + u - 0.02)],
                18,
                arc=(0, tau / 12),
            )
        for k in range(18):
            t1 = k * tau / 216
            t2 = (k + 1) * tau / 216
            y = 0.109 if k % 2 else -0.109
            brace(
                s, "brushed-steel", radial(t1, 4.226, z + y), radial(t2, 4.226, z - y), 0.04, 0.056, t1, 0.006
            )
    return s


def test_bay(parent, positions, name="raptor-ship"):
    bay = node("prototype-bay", parent)
    s = skin()
    turn(
        s,
        "scorched",
        [
            (0, 3.218),
            (0.744, 3.217),
            (1.695, 3.331),
            (2.95, 3.716),
            (4.465, 4.521),
            (4.465, 0.012),
            (4.481, 0),
            (4.502, 0.017),
        ],
        160,
    )
    drum(s, "mill-steel", 1.503, 2.984, 3.431, 112, bevel=0.051)
    for i in range(18):
        a = tau * i / 18
        plate(s, "titanium", a, 1.467, 3.239, 0.178, 0.347, 0.14, 0.027)
        for z in (3.107, 3.354):
            bolt(s, "rim", a, 1.52, z, 0.037, 0.043)
        rod(s, "bell-alloy", radial(a, 1.493, 3.229), radial(a, 4.44, 4.407), 0.043, 12)
    ring(s, "weld", 4.491, 0.025, 0.021, 176)
    ring(s, "steel", 4.354, 0.096, 0.05, 176)
    finish(s, "inner-shield-and-hub", bay)
    ribs = finish(openwork_panel(), "skirt-web-1", bay)
    for i in range(1, 12):
        linked(ribs, bay, "skirt-web-" + str(i + 1)).rotation_euler.z = tau * i / 12
    if not positions:
        return
    layout = []
    s = skin()
    for a, r in positions:
        layout.append((radial(a, r, 0.172), a))
        at = radial(a, r, 0)
        drum(s, "titanium", 0.261, 2.913, 3.067, 48, at, 0.032)
        ring(s, "steel", 0.228, 2.946, 0.031, 48, 8, at)
        for d in (-1, 1):
            pipe(
                s,
                "steel",
                [
                    radial(a, r, 2.274, d * 0.294),
                    radial(a, r + 0.41, 2.527, d * 0.437),
                    radial(a, r + 0.577, 2.954, d * 0.32),
                    radial(a, r + 0.412, 3.161, d * 0.245),
                ],
                0.095,
                16,
            )
            rod(
                s,
                "engine-alloy",
                radial(a, r, 1.53, d * 0.166),
                radial(a, r + 0.618, 3.262, d * 0.692),
                0.059,
                16,
            )
    finish(s, "exposed-plumbing", bay)
    motors(bay, name, layout, raptor(bay))
