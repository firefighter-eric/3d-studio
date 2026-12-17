"""Ship 24 and Booster 7 as seen before the April 20, 2023 flight."""


def first_flight(parent):
    booster = orbital_booster(parent, 70, first=True)
    s = skin()
    # Low rectangular hydraulic-unit covers at the base.
    for a in (pi / 2, 3 * pi / 2):
        raceway(s, a, 1.497, 5.967, 1.862, 0.781, key="bell-alloy")
        for d in (-1, 1):
            for h in (3.711, 4.537):
                bolt(s, "weld", a, 5.2, h, 0.224, 0.082, d * 0.348, 28)
                bolt(s, "engine-alloy", a, 5.269, h, 0.192, 0.035, d * 0.348, 26)
        for h in (2.583, 3.194, 4.989):
            plate(s, "steel-C", a, 5.271, h, 1.288, 0.042, 0.052, 0.01)
    for a in (pi, 0):
        for d in (-1, 1):
            pipe(
                s,
                "steel-A",
                [
                    radial(a, r, h, d * 0.227)
                    for r, h in ((4.363, 55.943), (4.577, 56.05), (4.572, 64.519), (4.43, 64.832))
                ],
                0.042,
                9,
            )
    finish(s, "b7-low-housings", booster)
    ship = flight_ship(parent, 70, 0.549, first=True)
    aft_marking(ship)
    s = skin()
    two = [
        [
            (0, 0.826),
            (0.156, 1),
            (0.832, 1),
            (1, 0.83),
            (1, 0.564),
            (0.858, 0.414),
            (0.213, 0.217),
            (0.213, 0.182),
            (1, 0.182),
            (1, 0),
            (0, 0),
            (0, 0.352),
            (0.799, 0.59),
            (0.799, 0.816),
            (0.207, 0.816),
            (0.207, 0.693),
            (0, 0.693),
        ]
    ]
    four = [
        [(0.563, 1), (0.788, 1), (0.245, 0.371), (1, 0.371), (1, 0.2), (0, 0.2), (0, 0.364)],
        [(0.628, 0.709), (0.821, 0.709), (0.821, 0), (0.628, 0)],
    ]
    for direction in (-1, 1):
        a = pi + direction * 1.036
        for j, paths in enumerate((glyphs["S"], two, four)):
            for path in paths:
                decal(
                    s,
                    "carbon",
                    a,
                    4.518,
                    32.997,
                    [((y - 0.5) * 0.48, (1.5 - j * 1.173 - x) * 0.346) for x, y in path],
                )
    finish(s, "s24-serials", ship)
