"""124 m stack, with independent attachment points used by the gallery and film."""


def hot_ring(parent, base=69, depth=3):
    ring_root = node("hotstage", parent, ventCount=36)
    s = skin()
    for z0, z1 in ((0, 0.47), (depth - 0.34, depth)):
        turn(
            s,
            "steel-A",
            [(4.32, base + z0), (4.498, base + z0), (4.50, base + z1), (4.32, base + z1), (4.32, base + z0)],
            160,
        )
        for z in (z0 + 0.044, z1 - 0.051):
            ring(s, "weld", 4.5, base + z, 0.018, 144, 6)
    finish(s, "hotstage-rims", ring_root)
    # Each upright has radiused fillets to both sides of a clear through-opening.
    upright = skin()
    rows = []
    for z, w in (
        (0.452, 0.388),
        (0.48, 0.323),
        (0.52, 0.266),
        (0.59, 0.192),
        (0.69, 0.149),
        (0.86, 0.126),
        (depth - 0.72, 0.126),
        (depth - 0.565, 0.158),
        (depth - 0.46, 0.204),
        (depth - 0.38, 0.298),
        (depth - 0.32, 0.381),
    ):
        rows.append(
            [
                (x * w, -r, base + z)
                for x, r in ((-1, 4.31), (-1, 4.475), (-0.96, 4.492), (0.96, 4.492), (1, 4.475), (1, 4.31))
            ]
        )
    loft(upright, "steel-C", rows, caps=True)
    rod(upright, "titanium", (0, -4.326, base + 0.15), (0, -4.326, base + depth - 0.09), 0.087, 12)
    for z in (0.115, 0.281, depth - 0.198):
        for x in (-0.096, 0.096):
            bolt(upright, "titanium", 0, 4.501, base + z, 0.031, 0.016, x)
    rib = finish(upright, "vent-pier-01", ring_root)
    for i in range(1, 36):
        item = linked(rib, ring_root, "vent-pier-" + str(i + 1).zfill(2))
        item.rotation_euler.z = i * tau / 36
    return ring_root


def catch_fixture(parent, sign):
    # Gallery metres are scaled to the animation's 68 m standalone booster in RecoveryScene.
    z = 62 * 69 / 68
    s = skin()
    box(s, "titanium", (0, -4.441, z - 0.37), (1.59, 0.371, 2.58), bevel=0.11)
    box(s, "engine-alloy", (0, -5.11, z + 0.47), (2.08, 2.03, 0.93), bevel=0.174)
    box(s, "steel-A", (0, -5.10, z + 0.076), (2.31, 2.14, 0.152), bevel=0.045)
    for x in (-0.713, 0.713):
        rod(s, "steel", (x, -4.518, z - 1.41), (x, -5.715, z + 0.126), 0.149, 20)
        for h in (-1.22, -0.78, -0.42, 0.58):
            bolt(s, "weld", 0, 4.627, z + h, 0.057, 0.046, x * 0.89)
    finish(s, "catch-pin-port" if sign < 0 else "catch-pin-starboard", parent, az=pi if sign < 0 else 0)


def super_heavy(parent):
    booster = node("booster", parent)
    s = skin()
    rolled_bands(s, 3.18, 69, 36)
    turn(s, "steel-C", [(4.31, 3.2), (4.34, 1.52), (4.427, 1.48), (4.503, 1.54), (4.503, 3.22)], 144)
    drum(s, "ceramic-black", 4.39, 2.862, 3.27, 128)
    for k in range(20):
        a = (k + 0.5) * tau / 20
        rod(s, "titanium", radial(a, 2.82, 2.85), radial(a, 4.382, 2.85), 0.065)
        rod(s, "steel", radial(a, 3.82, 2.83), radial(a, 4.372, 1.63), 0.061)
        for j in range(4):
            aa = a + tau * j / 80
            plate(s, "steel-B", aa, 4.519, 7.67, 0.087, 12.28, 0.079, 0.014)
    for z in (1.6, 3.24, 13.81, 61.34, 66.51, 68.91):
        ring(s, "weld", 4.51, z, 0.036, 128, 6)
    for a in (0.424, pi + 0.424):
        raceway(s, a, 3.21, 63.14, 0.382, 0.304)
    for i in range(4):
        a = (i + 0.5) * tau / 4
        raceway(s, a, 2.28, 26.71, 1.214, 0.879, key="steel-A")
        service_cover(s, a, 59.2, 0.81, 1.018)
        for z in (26.81, 28.7, 30.43):
            bolt(s, "shadow", a, 4.51, z, 0.074, 0.036, 0, 20)
        grid_super(booster, i + 1, a, 65.1)
    for a in (1.462, 4.62):
        for z in (5.4, 14.66, 41.77, 57.27, 67.81):
            service_cover(s, a, z)
    turn(s, "titanium", [(4.489 * cos(a), 67.14 + 1.678 * sin(a)) for a in circle(0, pi / 2, 26)], 112)
    turn(s, "steel-C", [(4.5, 69), (4.41, 69), (4.41, 67.21)], 128)
    finish(s, "super-heavy-tanks", booster)
    for sign in (-1, 1):
        catch_fixture(booster, sign)
    super_heavy_engines(booster)
    return booster


def orbital_ship(root, base=72):
    ship = node("ship", root, (0, 0, base))
    starship_hull(ship)
    shield(ship)
    for side in (-1, 1):
        ship_flap(ship, False, side)
        ship_flap(ship, True, side)
    ship_engines(ship)
    return ship


def starship(root):
    super_heavy(root)
    hot_ring(root)
    orbital_ship(root)
