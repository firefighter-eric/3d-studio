"""Ship 37, August 2025. A deployment display calibrated against Flight 10 footage."""


def dispenser(ship):
    frame = node("deployment-rack", ship, (0, 0, DOOR_Z))
    s = skin()
    # A shallow quilted deck and the central cavity seen from above.
    turn(
        s, "titanium", [(4.477, -0.719), (3.741, -0.649), (2.327, -0.561), (0.996, -0.524), (0, -0.518)], 144
    )
    turn(s, "engine-alloy", [(4.209, 6.356), (4.443, 3.294), (4.438, 0.614)], 160)
    for z in (-0.606, 0.806, 1.728, 2.592, 4.412):
        r = 4.426 if z < 2.6 else 4.339
        ring(s, "steel-B", r, z, 0.038, 138, 8)
    for i in range(36):
        a = i * tau / 36
        if abs(a - pi) < 1.156:
            continue
        plate(s, "steel-C", a, 4.379, 1.402, 0.061, 3.932, 0.116, 0.014)
        for z in (-0.351, 1.492, 3.272):
            plate(s, "steel-A", a, 4.312, z, 0.129, 0.257, 0.042, 0.014)
    finish(s, "inner-bay-liner", frame)
    # Four corner guides, lateral diagonal braces, open lower exit.
    s = skin()
    for d in (-1, 1):
        x = 2.734 * d
        for sign in (-1, 1):
            y = 1.709 * sign
            for u in (-0.093, 0.093):
                box(s, "steel-A", (x, y + u, 2.888), (0.137, 0.036, 6.518), bevel=0.007)
            box(s, "enamel", (x + d * 0.071, y, 2.888), (0.047, 0.243, 6.536), bevel=0.007)
            for h in (0, 1.556, 3.177, 4.811):
                box(s, "steel-C", (x + d * 0.096, y, h), (0.146, 0.366, 0.206), bevel=0.018)
                rod(s, "steel-B", (x, y, h), (d * 3.292, y * 1.207, h + 0.216), 0.068, 10)
            box(s, "titanium", (x, y, 6.171), (0.206, 0.269, 0.079), bevel=0.016)
        for h in (-0.296, 1.414, 3.212, 5.844):
            box(s, "steel-A", (x + d * 0.031, 0, h), (0.152, 3.307, 0.116), bevel=0.012)
        for h, q in ((-0.268, 1.363), (1.446, 3.147), (3.262, 5.819)):
            for r in (-1, 1):
                rod(s, "ivory", (x + 0.059 * r, -1.665 * r, h), (x + 0.059 * r, 1.665 * r, q), 0.049, 9)
        box(s, "steel-C", (d * 2.511, 0, -0.342), (0.383, 3.158, 0.27), bevel=0.03)
        box(s, "steel-B", (0, d * 1.692, -0.289), (5.526, 0.193, 0.228), bevel=0.028)
        box(s, "brushed-aluminium", (0, d * 1.677, 5.821), (5.528, 0.214, 0.295), bevel=0.019)
        rod(s, "steel-B", (d * 2.649, -1.823, 1.051), (d * 1.173, -1.823, 3.102), 0.049, 9)
        plate(s, "engine-alloy", pi + 0.848 * d, 3.773, 1.072, 0.115, 2.431, 0.163, 0.018)
        for z in (0.057, 1.719):
            plate(s, "seam", pi + d * 0.848, 3.837, z, 0.116, 0.153, 0.191, 0.02)
    finish(s, "column-braces", frame)

    # Linked rollers flank the narrow parallel tracks. Shafts, sleeves and
    # clips stay below the passing plate and out of the long through slots.
    s = skin()
    for d in (-1, 1):
        x = d * 1.439
        box(s, "engine-alloy", (x, 0.839, -0.291), (0.296, 5.697, 0.196), bevel=0.032)
        for side in (-1, 1):
            v = x + side * 0.137
            box(s, "brushed-aluminium", (v, 0.848, -0.209), (0.039, 5.633, 0.138), bevel=0.013)
            box(s, "brass", (v, 0.849, -0.146), (0.043, 5.363, 0.021), bevel=0.004)
        for k in range(12):
            y = k * 0.441 - 1.597
            for r, half, mat in (
                (0.025, 0.208, "brass"),
                (0.086, 0.096, "spring-steel"),
                (0.072, 0.114, "satin-channel"),
            ):
                rod(s, mat, (x - half, y, -0.176), (x + half, y, -0.176), r, 20)
    finish(s, "roller-tracks", frame, rollerCount=24)


def eight_articles(ship):
    payloads = node("test-payloads", ship)
    article = node("flight-article-1", payloads, (0, 0, DOOR_Z))
    half = simulator_module(article)
    end_channel(half)
    linked(half, article, "opposite-half").rotation_euler.z = pi
    simulator_join(article)
    for i in range(1, 8):
        next_panel = linked(article, payloads, "flight-article-" + str(i + 1))
        next_panel.location.z = DOOR_Z + i * 0.228


def leeward_skin(ship):
    s = skin()
    for d in (-1, 1):
        a = pi + d * 0.284
        raceway(s, a, 3.362, 33.916, 0.306, 0.174)
        plate(s, "steel-B", a, 4.564, 33.521, 0.454, 0.593, 0.394, 0.097)
        plate(s, "carbon", pi + d * 0.081, 4.518, 33.614, 0.663, 0.782, 0.101, 0.037)
        for h in circle(3.86, 32.94, 15):
            plate(s, "steel-C", a, 4.559, h, 0.377, 0.078, 0.226, 0.013)
        for u in (0.431, 0.976):
            for h in (2.015, 4.343, 11.529, 24.671):
                service_cover(s, pi + d * u, h, 0.508, 0.588)
        for a0 in (0.327, 0.668):
            a = pi + d * a0
            plate(s, "steel-B", a, 4.498, 30.19, 0.485, 0.514, 0.162, 0.031)
            for h in (30.105, 30.267):
                for x in (-0.063, 0.063):
                    bolt(s, "seal", a, 4.578, h, 0.056, 0.011, x, 16)
        # Narrow lifting sockets, the two projections beside the bay and
        # the return of the tile field over each shoulder of the nose.
        a = pi + d * 1.39
        plate(s, "seal", a, 4.492, 34.019, 0.327, 0.439, 0.073, 0.026)
        bolt(s, "heat", a, 4.528, 34.044, 0.148, 0.197, n=28)
        bolt(s, "titanium", a, 4.691, 34.044, 0.068, 0.128, n=32)
        a = pi + d * 0.634
        r = ship_radius(44.071, 52.1)
        bolt(s, "steel", a, r - 0.04, 44.071, 0.194, 0.112, n=38)
        bolt(s, "seal", a, r + 0.023, 44.071, 0.147, 0.064, n=30)
        bolt(s, "carbon", a, r + 0.058, 44.071, 0.122, 0.043, n=30)
        for j in range(14):
            a = pi + d * (0.779 + j * 0.049)
            for h0 in (33.16, 35.618):
                for h in circle(h0, h0 + 0.67, 6):
                    bolt(s, "seam", a, 4.489, h, 0.013, 0.029, n=5)
    for mat, r, dep in (
        ("weld", 0.412, 4.47),
        ("steel", 0.378, 4.521),
        ("seal", 0.346, 4.568),
        ("steel-B", 0.284, 4.581),
    ):
        bolt(s, mat, pi - 0.618, dep, 33.398, r, 0.079, n=72)
    for j in range(110):
        a = pi + (j - 54.5) * 0.028
        plate(s, "weld", a, 4.499, 31.832, 0.018, 0.56, 0.015)
    finish(s, "access-panels-and-raceways", ship)


def tenth_flight(root):
    ship = node("ship", root)
    workshop["forebody"] = 14.25
    workshop["s37"] = True
    starship_hull(ship, 52.1, door=False)
    damaged_courses(ship)
    for d in (-1, 1):
        ship_flap(ship, True, d, 52.1, fold=0.084)
        ship_flap(ship, False, d, 52.1)
    ship_engines(ship)
    leeward_skin(ship)
    racetrack(ship)
    dispenser(ship)
    eight_articles(ship)
