"""The second integrated launch, November 18, 2023."""


def second_flight(root):
    orbital_booster(root, 69.2)
    vented_adapter(root)
    ship = flight_ship(root, 71, 0.307)
    aft_marking(ship)
    flight_serial(ship, "25")
    s = skin()
    # The two small banks of dark recesses appear on the unshielded skirt.
    for i in range(15):
        a = pi + (i - 7) * 0.146
        z = 3.482 if i not in (2, 6, 7, 8, 12) else 4.454
        plate(s, "titanium", a, 4.52, z, 0.172, 0.292, 0.068, 0.028)
        plate(s, "shadow", a, 4.559, z, 0.11, 0.202, 0.021, 0.009)
        for h in (-0.112, 0.112):
            bolt(s, "bell-alloy", a, 4.55, z + h, 0.016, 0.019, n=6)
    for d in (-1, 1):
        a = pi + 0.982 * d
        for r, size, key in (
            (4.477, 0.462, "weld"),
            (4.532, 0.415, "rim"),
            (4.576, 0.326, "engine-alloy"),
            (4.612, 0.263, "carbon"),
        ):
            bolt(s, key, a, r, 22.028, size, 0.057, 0, 32)
        for j in range(12):
            t = tau * j / 12
            bolt(s, "steel", a, 4.575, 22.028 + 0.371 * cos(t), 0.022, 0.024, 0.371 * sin(t), 8)
        pipe(
            s,
            "steel-B",
            [
                radial(pi + d * 0.197, r, z)
                for z, r in ((0.532, 4.407), (1.037, 4.587), (10.85, 4.587), (11.429, 4.427))
            ],
            0.043,
            9,
        )
        plate(s, "steel-C", pi + d * 0.61, 4.49, 1.353, 0.327, 0.394, 0.181, 0.052)
        bolt(s, "carbon-satin", pi + d * 0.61, 4.559, 1.322, 0.1, 0.042, n=20)
        bolt(s, "navy", pi + d * 0.61, 4.599, 1.322, 0.073, 0.017, n=24)
    finish(s, "s25-skirt-panels", ship, recesses=15)
