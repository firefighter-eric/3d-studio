"""SN9, February 2021. Small test field with exposed retainers above it."""


def nine_pins(parent):
    # The angled photo shows short paired clips on a dark base, with steel
    # visible between them. Keep each clip raised above the curved surface.
    s = skin()
    count = 0
    for j in range(22):
        z = 21.348 + j * 0.148
        for i in range(-24, 25):
            a = (i + (0.5 if j % 2 else 0)) * 0.0473
            bolt(s, "titanium", a, 4.488, z, 0.023, 0.026, n=7)
            for d in (-1, 1):
                plate(
                    s,
                    "bell-alloy" if d > 0 else "engine-alloy",
                    a,
                    4.527,
                    z,
                    0.008,
                    0.022,
                    0.042,
                    0,
                    d * 0.009,
                )
            count += 1
    finish(s, "bare-retainers", parent, mountCount=count)


def sn_nine(parent):
    flapped_vehicle(parent, 50)
    short_legs(parent, skirt=0, stowed=True)
    trial_tiles(parent, "sn9-belt", 0, 17.515, [10, 11, 10, 11, 10, 11, 10], 0.239)
    nine_pins(parent)
    s = skin()
    # The paired weld belts and narrow dark line seen just above the coupon.
    for z, w in ((16.17, 0.082), (19.751, 0.115), (20.116, 0.056), (24.74, 0.067), (26.987, 0.123)):
        band(s, "weld", 4.52, z, w, 180)
        band(s, "brushed-steel", 4.524, z + w / 2, 0.019, 180)
    # Aft hatches and capped circular fittings on the pipe side.
    for a, z, r in (
        (pi + 0.711, 21.154, 0.608),
        (pi - 0.586, 8.24, 0.711),
        (pi + 0.328, 16.177, 0.433),
        (pi - 0.535, 25.988, 0.34),
    ):
        for rad, base, h, k in (
            (1, 4.42, 0.103, "scarf-steel"),
            (0.959, 4.51, 0.026, "steel"),
            (0.74, 4.533, 0.012, "weld"),
            (0.716, 4.542, 0.018, "panel-steel"),
        ):
            bolt(s, k, a, base, z, rad * r, h, n=80)
        for i in range(30):
            b = i * tau / 30
            bolt(s, "engine-alloy", a, 4.528, z + 0.855 * r * sin(b), 0.012, 0.022, 0.855 * r * cos(b))
    for d in (-1, 1):
        a = pi + 0.105 * d
        pipe(
            s,
            "copper" if d > 0 else "titanium",
            [radial(a, r, z) for z, r in ((2.52, 4.43), (3.081, 4.547), (25.633, 4.547), (26.272, 4.411))],
            0.039,
            12,
        )
        for i in range(24):
            plate(s, "bell-alloy", a, 4.545, 3.465 + 0.932 * i, 0.153, 0.059, 0.137, 0.017)
        a = pi + d * 0.652
        for z in (23.427, 16.889, 10.053):
            bolt(s, "weld", a, 4.46, z, 0.315, 0.083, n=48)
            bolt(s, "titanium", a, 4.534, z, 0.279, 0.018, n=48)
            for j in (-1, 0, 1):
                plate(s, "shadow", a, 4.55, z + j * 0.133, 0.32, 0.102, 0.024, 0.009)
                plate(s, "steel", a, 4.578, z + 0.028 + j * 0.133, 0.347, 0.048, 0.066, 0.022)
    finish(s, "sn9-service-panels", parent)
