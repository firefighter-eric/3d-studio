"""March 2021 SN10 flight configuration with four dark test patches."""


def sn_ten(parent):
    flapped_vehicle(parent, 50)
    short_legs(parent, skirt=0, stowed=True)
    trial_tiles(parent, "sn10-main-patch", 0, 20.143, [15, 14] * 7)
    trial_tiles(parent, "sn10-lower-coupon", -0.012, 16.671, [4, 3, 4, 3])
    trial_tiles(parent, "sn10-skirt-upper", -0.077, 4.676, [3, 4, 3, 4])
    trial_tiles(parent, "sn10-skirt-lower", -0.078, 2.556, [2, 3, 2])
    s = skin()
    band(s, "scarf-steel", 4.518, 7.346, 0.743, 180)
    band(s, "white-weld", 4.52, 7.58, 0.113, 180)
    band(s, "weld", 4.518, 13.132, 0.057, 180)
    for a in (-1.099, 1.176, 2.452, -2.493):
        for z in (12.014, 27.115):
            plate(s, "titanium", a, 4.493, z, 0.49, 0.393, 0.053, 0.014)
            plate(s, "mill-steel", a, 4.521, z, 0.457, 0.358, 0.041, 0.012)
            for d in (-1, 1):
                for k in (-1, 1):
                    bolt(s, "engine-alloy", a, 4.538, z + k * 0.116, 0.014, 0.024, d * 0.172)
        for z in (5.746, 6.082):
            bolt(s, "weld-gold", a, 4.43, z, 0.087, 0.126, n=32)
            bolt(s, "seal", a, 4.543, z, 0.048, 0.023, n=20)
    finish(s, "sn10-collar-and-hatches", parent)
