"""Ship 39 as seen shortly before Flight 12, May 2026."""


def ship_drogue(ship, a, height, index):
    # Small circular recesses on the leeward side, viewed at an oblique angle.
    s = skin()
    for material, profile in (
        ("steel-A", [(0.388, -0.066), (0.425, 0.128), (0.447, 0.499), (0.407, 0.561), (0.384, 0.566)]),
        ("engine-alloy", [(0.384, 0.566), (0.354, 0.533), (0.101, 0.227), (0.097, 0.212)]),
        ("carbon", [(0.098, 0.214), (0, 0.214)]),
    ):
        turn(s, material, profile, 48)
    for i in range(16):
        t = i * pi / 8
        rod(s, "rim", radial(t, 0.403, 0.111), radial(t, 0.405, 0.24), 0.014, 6)
    box(s, "bell-alloy", (0, -0.416, 0.126), (0.235, 0.33, 0.454), bevel=0.041)
    cup = finish(s, "drogue-" + str(index), ship, radial(a, 4.479, height), a)
    cup.rotation_euler.x = pi / 2


def black_panels(ship):
    # On each side of the two tall ducts there are two larger, dark hex fields.
    for idx, (level, across, rows) in enumerate(((12.335, 14, 13), (27.811, 10, 11))):
        s = skin()
        band(s, "tile-underlay", 4.532, level, rows * 0.2055 + 0.168, 32, (-0.027 * across, 0.027 * across))
        for row in range(rows):
            z = level + (row - (rows - 1) / 2) * 0.2055
            for j in range(across - row % 2):
                a = (j - (across - row % 2 - 1) / 2) * 0.052
                start = len(s["v"])
                s["v"].extend(
                    radial(a + 0.02878 * cos(t), 4.559, z + 0.13 * sin(t))
                    for t in circle(pi / 6, 11 * pi / 6, 5)
                )
                face(s, "tile-" + str((row + 3 * j) % 4), list(range(start, start + 6)))
        off = 0.749 if not idx else 0.653
        part = finish(s, "tile-patch-left-" + str(idx), ship, az=pi + off, patch=True)
        linked(part, ship, "tile-patch-right-" + str(idx)).rotation_euler.z = pi - off


def vehicle_ports(ship):
    s = skin()
    # Foreshortened slot with curved ends. Its lower surface sits above
    # the service ducts, so that changing viewpoints never hides the outline.
    for material, r, scale in (("titanium", 4.526, 1.082), ("weld", 4.551, 1.036), ("steel-C", 4.567, 0.987)):
        rows = []
        for t in circle(-pi / 2, pi / 2, 14):
            u = (3.64 + 0.512 * cos(t)) * scale / 4.5
            rows.append([radial(a, r, 34.348 + 0.541 * sin(t) * scale) for a in circle(pi - u, pi + u, 86)])
        loft(s, material, rows, closed=False)
    for d in (-1, 1):
        for k, z in enumerate((3.078, 33.167)):
            ship_drogue(ship, pi + d * (0.617 if not k else 0.692), z, k + 1 + (2 if d > 0 else 0))
        a = pi + 0.302 * d
        raceway(s, a, 2.876, 33.655, 0.55, 0.316, key="steel-A")
        for z, h, w in (
            (3.87, 1.415, 0.852),
            (5.17, 1.047, 0.713),
            (20.581, 1.918, 0.695),
            (30.227, 2.782, 0.733),
        ):
            plate(s, "steel-C", a, 4.743, z, w, h, 0.229, 0.061)
            for m in (-1, 1):
                plate(s, "weld", a, 4.78, z + m * (h / 2 - 0.077), w + 0.056, 0.096, 0.221, 0.012)
        pipe(
            s,
            "titanium",
            [
                radial(a, r, z, d * 0.351)
                for r, z in ((4.531, 1.077), (4.595, 2.561), (4.587, 5.096), (4.393, 5.876))
            ],
            0.04,
            9,
        )
        for z, angle in ((8.239, 0.799), (22.874, 0.944), (25.247, 0.841), (30.651, 0.484), (30.651, 0.72)):
            if z in (8.239, 25.247) and (z < 12) == (d > 0):
                continue
            for key, r, size in (("weld", 4.461, 0.354), ("steel", 4.534, 0.318), ("seal", 4.572, 0.249)):
                bolt(s, key, pi + d * angle, r, z, size, 0.078, 0, 28)
        plate(
            s, "carbon", pi + d * 0.527, ship_radius(40.36, 52.1) + 0.052, 40.36, 0.603, 0.794, 0.134, 0.067
        )
        for z in (39.385, 42.074, 46.091):
            a = pi + d * 0.611
            bolt(s, "weld", a, ship_radius(z, 52.1) - 0.038, z, 0.079, 0.134, n=12)
        plate(s, "titanium", pi, 4.55, 3.711, 0.279, 0.898, 0.134, 0.026, d * 0.177)
        for z in (3.49, 3.867):
            bolt(s, "engine-alloy", pi, 4.611, z, 0.096, 0.07, d * 0.177, 18)
            bolt(s, "bell-alloy", pi, 4.675, z, 0.061, 0.032, d * 0.177, 18)
    for z in (3.48, 5.219, 22.39, 31.741):
        band(s, "weld", 4.52, z, 0.089, 84, (pi / 2, 3 * pi / 2))
    bolt(s, "engine-alloy", pi, 4.447, 33.193, 0.287, 0.151, n=32)
    finish(s, "payload-slot-and-risers", ship)
    bays = skin()
    for k in range(8):
        a = (k + 0.5) * pi / 96
        for z, h in ((3.493, 0.536), (5.239, 0.803), (22.373, 0.298), (31.734, 0.642)):
            plate(bays, "titanium", a, 4.515, z, 0.036, h, 0.055, 0.009)
        if k in (0, 5):
            for h in (5.735, 21.35, 31.937, 35.031):
                for z in circle(h, h + 1.371, 16):
                    bolt(bays, "weld", a, 4.495, z, 0.013, 0.027, n=5)
        for z in circle(4.019, 4.748, 6):
            bolt(bays, "weld", a, 4.494, z, 0.016, 0.024, n=5)
    section = finish(bays, "skirt-doubler-0", ship, az=pi / 2)
    for k in range(1, 12):
        linked(section, ship, "skirt-doubler-" + str(k)).rotation_euler.z = pi / 2 + k * pi / 12


def flight_twelve(root):
    third_generation_booster(root)
    ship = node("ship", root, (0, 0, 72.3))
    workshop["forebody"] = 13.7
    workshop["s39"] = True
    starship_hull(ship, 52.1, door=False)
    shield(ship, 52.1)
    for d in (-1, 1):
        ship_flap(ship, True, d, 52.1, fold=0.164)
        ship_flap(ship, False, d, 52.1, fold=0.022)
    ship_three_cluster(ship)
    vehicle_ports(ship)
    black_panels(ship)
