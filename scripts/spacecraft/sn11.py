"""March 2021 SN11 exterior. Skin and dark fittings precede the foggy test flight."""


def sn_eleven(parent):
    flapped_vehicle(parent, 50)
    short_legs(parent, skirt=0, stowed=True)
    trial_tiles(parent, "sn11-tall-field", 0, 19.668, [15, 16] * 11, 0.232)
    for tag, z in (("shoulder", 34.346), ("tank", 15.964), ("aft", 4.911)):
        trial_tiles(parent, "sn11-" + tag, 0, z, [3, 3, 3, 3], lined=False)
    trial_tiles(parent, "sn11-lip", 0, 3.541, [2, 3, 2])
    s = skin()
    # Small dark projecting fittings and bright surrounds in the high-bay photograph.
    for j in range(4):
        a = (j + 0.121) * tau / 4
        z = 46.865
        r = rocket_curve(z, 50)
        for x in (-0.174, 0.174):
            plate(s, "mill-steel", a, r - 0.091, z, 0.174, 0.429, 0.331, 0.024, x)
        pipe(
            s,
            "bell-alloy",
            [
                radial(a, r - 0.145, z - 0.36),
                radial(a, r + 0.112, z - 0.153),
                radial(a, r + 0.19, z + 0.065),
                radial(a, r - 0.467, z + 0.515),
            ],
            0.089,
            18,
        )
        bolt(s, "steel", a, r - 0.244, z, 0.266, 0.386, n=36)
        bolt(s, "seal", a, r + 0.126, z, 0.216, 0.149, n=42)
        bolt(s, "titanium", a, r + 0.271, z, 0.168, 0.028, n=42)
        bolt(s, "carbon", a, r + 0.292, z, 0.124, 0.018, n=40)
        for k in range(12):
            b = k * tau / 12
            bolt(s, "engine-alloy", a, r + 0.129, z + 0.241 * sin(b), 0.014, 0.028, 0.241 * cos(b))
    for z in (7.259, 8.294, 8.743, 16.892, 24.981, 26.38, 31.698):
        ring(s, "weld-gold", 4.499, z, 0.016, 192)
    for d in (-1, 1):
        for z in (26.38, 31.698):
            a = d * 0.585
            plate(s, "titanium", a, 4.496, z, 0.465, 0.594, 0.053, 0.024)
            plate(s, "steel", a, 4.534, z, 0.421, 0.533, 0.031, 0.012)
            for x in (-0.128, 0.128):
                for h in (-0.181, 0.181):
                    bolt(s, "bell-alloy", a, 4.54, z + h, 0.019, 0.032, x, 8)
        a = pi + d * 0.37
        joint_cover(s, a, 5.093, 29.655, 0.146, 0.081)
        for z in circle(5.26, 29.43, 21):
            plate(s, "titanium", a, 4.527, z, 0.341, 0.058, 0.155, 0.013)
    finish(s, "sn11-crown-and-access-covers", parent)
