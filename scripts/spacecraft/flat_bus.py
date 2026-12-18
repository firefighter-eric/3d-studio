"""Common exterior fabrication details for the flat-panel Starlink buses."""

finishes.update(
    {
        "aluminium-face": ("c2c5c9", 0.61, 0.327),
        "polished-face": ("d6d9dd", 0.755, 0.24),
        "magnesium": ("a1a9b6", 0.72, 0.417),
        "radome": ("edece8", 0.09, 0.43),
        "ceramic-liner": ("ebe0c7", 0.145, 0.334),
        "cobalt-glass": ("16254d", 0.594, 0.115),
        "thermal-tape": ("a06b37", 0.584, 0.371),
        "bronze-boss": ("814627", 0.762, 0.386),
    }
)


def clip_plate(s, mat, outline, z, h, b=0.002):
    # The inset follows the local edge normals, including inside corners.
    inset = []
    for i, (x, y) in enumerate(outline):
        a = Vector((x, y)) - Vector(outline[i - 1])
        c = Vector(outline[(i + 1) % len(outline)]) - Vector((x, y))
        a.normalize()
        c.normalize()
        t = b / (1 + a.dot(c))
        inset.append((x - (a.y + c.y) * t, y + (a.x + c.x) * t))
    loft(
        s,
        mat,
        [
            [(x, y, l) for x, y in loop]
            for loop, l in ((inset, z), (outline, z + b), (outline, z + h - b), (inset, z + h))
        ],
        smooth=False,
        caps=True,
    )


def clipped_pad(s, mat, x, y, z, w, h, t, c):
    a, b = w / 2, h / 2
    corners = [
        (-a + c, -b),
        (a - c, -b),
        (a, -b + c),
        (a, b - c),
        (a - c, b),
        (-a + c, b),
        (-a, b - c),
        (-a, -b + c),
    ]
    clip_plate(s, mat, [(x + u, y + v) for u, v in corners], z, t, min(0.0015, t / 3))


def flat_aperture(parent, label, at, width, height, coating):
    s = skin()
    clipped_pad(s, "seal", 0, 0, 0.012, width + 0.006, height + 0.006, 0.009, 0.036)
    clipped_pad(s, "magnesium", 0, 0, 0.006, width, height, 0.012, 0.034)
    clipped_pad(s, coating, 0, 0, 0, width - 0.006, height - 0.006, 0.008, 0.032)
    for d in (-1, 1):
        for i in range(5):
            x = (i - 2) * (width - 0.118) / 4
            y = d * (height / 2 - 0.007)
            drum(s, "seam", 0.00246, -0.00055, 0.0005, 10, (x, y, 0))
            drum(s, "steel", 0.00273, 0.008, 0.011, 10, (d * (width / 2 - 0.002), x, 0))
        for a in (-1, 1):
            for h in (-1, 1):
                box(
                    s,
                    "steel",
                    (a * (width / 2 - 0.049) + 0.009 * h, d * (height / 2 + 0.003), 0.013),
                    (0.009, 0.012, 0.007),
                    bevel=0.0012,
                )
    return finish(s, label, parent, at)


def stack_fittings(parent, coords, hi=0.22):
    group = node("stack-interfaces", parent)
    s = skin()
    # Hollow bosses with a continuous inner wall. The three locations form a triangle.
    turn(
        s,
        "bronze-boss",
        [
            (0.063, 0),
            (0.067, 0.002),
            (0.067, 0.022),
            (0.061, 0.026),
            (0.061, hi - 0.018),
            (0.067, hi - 0.015),
            (0.067, hi - 0.002),
            (0.065, hi),
            (0.047, hi),
            (0.047, 0),
            (0.063, 0),
        ],
        64,
    )
    turn(s, "heat", [(0.047, hi), (0.045, hi - 0.004), (0.046, 0.004), (0.047, 0)], 64)
    for upper in (False, True):
        z = hi - 0.011 if upper else 0.009
        turn(
            s,
            "copper",
            [
                (0.069, z - 0.004),
                (0.070, z - 0.002),
                (0.070, z + 0.002),
                (0.069, z + 0.004),
                (0.063, z + 0.004),
                (0.063, z - 0.004),
                (0.069, z - 0.004),
            ],
            64,
        )
        for i in range(4):
            a = i * pi / 2 + pi / 4
            box(s, "bronze-boss", radial(a, 0.069, z), (0.017, 0.021, 0.012), a, 0.0018)
            rod(s, "steel", radial(a, 0.072, z - 0.008), radial(a, 0.072, z + 0.008), 0.0046, 10)
    for i, (x, y, az) in enumerate(coords):
        name = "spool-" + str(i + 1)
        hub = linked(master, group, name) if i else finish(s, name, group)
        if not i:
            master = hub
        hub.location = (x, y, 0)
        hub.rotation_euler.z = az
        if i:
            continue
        s1 = skin()
        for d in (-1, 1):
            box(s1, "magnesium", (d * 0.073, 0.058, 0.087), (0.023, 0.166, 0.056), d * 0.09, 0.004)
            for z in (0.046, 0.117):
                box(s1, "steel", (d * 0.068, 0.109, z), (0.041, 0.167, 0.008), d * 0.09, 0.0028)
                for yy in (0.081, 0.166):
                    drum(s1, "engine-alloy", 0.009, z - 0.007, z + 0.008, 14, (d * 0.068, yy, 0), 0.0007)
                    drum(s1, "steel", 0.006, z - 0.009, z + 0.009, 6, (d * 0.068, yy, 0))
        finish(s1, "gussets", hub)


def star_tracker(parent, label, at, az=0):
    s = skin()
    box(s, "engine-alloy", (0, 0.034, 0), (0.115, 0.084, 0.109), bevel=0.007)
    for size, start, end, key in [
        (0.054, -0.006, 0.013, "steel"),
        (0.049, 0.013, 0.042, "carbon"),
        (0.045, 0.04, 0.055, "titanium"),
        (0.038, 0.055, 0.06, "seal"),
        (0.034, 0.06, 0.065, "cobalt-glass"),
    ]:
        bolt(s, key, 0, start, 0, size, end - start, 0, 48)
    # The hood is hollow. Its sloped rim keeps the objective visible.
    rows = []
    for r, base, rise in ((0.044, 0.048, 0), (0.058, 0.105, 0.033), (0.055, 0.106, 0.033), (0.04, 0.049, 0)):
        rows.append([(r * sin(a), -base - rise * cos(a), r * cos(a)) for a in circle(0, tau, 48)[:-1]])
    loft(s, "carbon-satin", [row[::-1] for row in rows])
    for d in (-1, 1):
        box(s, "titanium", (d * 0.056, 0.03, -0.051), (0.04, 0.078, 0.012), bevel=0.0028)
        for y in (0.009, 0.055):
            drum(s, "rim", 0.0041, -0.058, -0.042, 8, (d * 0.068, y, 0))
    return finish(s, label, parent, at, az)


def hall_head(parent, at, az=0, key="krypton-hall", scale=1):
    s = skin()
    # Annular mouth in the launch webcast. Only the exposed front is modelled.
    drum(s, "engine-alloy", 0.081, -0.112, -0.046, 64, bevel=0.003)
    drum(s, "brass", 0.091, -0.071, -0.056, 72, bevel=0.002)
    turn(
        s,
        "carbon",
        [
            (0.084, -0.061),
            (0.089, -0.059),
            (0.09, -0.053),
            (0.09, -0.007),
            (0.089, -0.003),
            (0.087, 0),
            (0.065, 0),
            (0.063, -0.002),
            (0.063, -0.042),
            (0.084, -0.061),
        ],
        96,
    )
    for r, z, w in (
        (0.089, -0.006, 0.00065),
        (0.09, -0.037, 0.00071),
        (0.079, 0.0003, 0.00093),
        (0.066, -0.001, 0.00076),
    ):
        ring(s, "engine-alloy", r, z, w, 88, 7)
    drum(s, "shadow", 0.065, -0.054, -0.019, 96)
    for r in (0.038, 0.06):
        turn(
            s,
            "ceramic-liner",
            [
                (r, -0.022),
                (r + 0.0026, -0.022),
                (r + 0.0026, -0.005),
                (r + 0.001, -0.004),
                (r, -0.004),
                (r, -0.022),
            ],
            80,
        )
    drum(s, "carbon-satin", 0.038, -0.025, 0.001, 64, bevel=0.0019)
    drum(s, "seal", 0.018, 0.0006, 0.0022, 48, bevel=0.0005)
    drum(s, "titanium", 0.0067, 0.002, 0.0028, 32)
    for i in range(12):
        p = radial(i * tau / 12, 0.073, 0)
        drum(s, "steel", 0.00168, -0.001, 0.00066, 8, p)
        drum(s, "shadow", 0.00096, 0.00056, 0.00081, 6, p)
    for d in (-1, 1):
        box(s, "brass", (d * 0.084, 0, -0.086), (0.025, 0.063, 0.054), bevel=0.002)
        for y in (-0.019, 0.019):
            drum(s, "steel", 0.004, -0.062, -0.054, 6, (d * 0.087, y, 0))
    pipe(
        s,
        "steel",
        [(0.104, 0.059, -0.121), (0.104, 0.059, -0.066), (0.088, 0.057, -0.047), (0.074, 0.053, -0.031)],
        0.0045,
    )
    drum(s, "titanium", 0.015, -0.051, -0.011, 36, (0.074, 0.054, 0), 0.001)
    drum(s, "seal", 0.0095, -0.011, -0.008, 32, (0.074, 0.054, 0))
    obj = finish(s, key, parent, at, az)
    obj.rotation_euler.x = pi / 2
    obj.scale = (scale, scale, scale)
    return obj


def reflector(parent, name, at, az, coating="radome"):
    s = skin()
    profile = [(0.09 * t, 0.025 * t * t) for t in circle(0, 1, 18)]
    turn(s, coating, profile[::-1] + [(0.09 * t, 0.025 * t * t - 0.004) for t in circle(0, 1, 18)], 64)
    ring(s, "brushed-aluminium", 0.089, 0.023, 0.0024, 72, 8)
    # Face the feed toward the centre of the shallow bowl.
    for i in range(3):
        a = i * tau / 3
        rod(s, "magnesium", radial(a, 0.084, 0.022), radial(a, 0.005, 0.067), 0.00107, 9)
        rod(s, "aluminium-face", radial(a, 0.071, 0.011), radial(a, 0.019, -0.014), 0.0022, 8)
    drum(s, "ceramic-white", 0.012, 0.058, 0.073, 32, bevel=0.002)
    drum(s, "steel", 0.006, 0.055, 0.058, 24)
    drum(s, "titanium", 0.021, -0.048, -0.002, 32, bevel=0.003)
    ring(s, "engine-alloy", 0.021, -0.026, 0.004, 32, 8)
    obj = finish(s, name, parent, at, az)
    obj.rotation_euler.x = 1.41
    return obj
