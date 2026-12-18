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
    flight_serial(ship, "24")
    # Dark paint carries the edges of the tiled skin further around the bare side.
    trim = skin()
    for d in (-1, 1):
        for stations in (
            [(12.64, 0.294), (14.294, 0.294), (16.482, 0.049), (17.166, 0.013)],
            [(29.69, 0.036), (31.547, 0.058), (33.666, 0.695), (37.146, 0.772), (38.324, 0.728)],
        ):
            rows = []
            for h, k in stations:
                half = pi / 2
                rows.append(
                    [radial(a, ship_radius(h, 50) + 0.028, h) for a in circle(half, half + k, 22)]
                    if d > 0
                    else [radial(a, ship_radius(h, 50) + 0.028, h) for a in circle(-half - k, -half, 22)]
                )
            loft(trim, "tile-underlay", rows, closed=False)
    finish(trim, "s24-painted-shield-edges", ship)
