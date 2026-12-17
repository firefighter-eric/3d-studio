"""SN8 during the December high-altitude test, before its landing attempt."""


def sn_eight(parent):
    flapped_vehicle(parent, 50)
    short_legs(parent, skirt=0, stowed=True)
    # Compact coupon visible just above the first group of skirt fittings.
    trial_tiles(parent, "sn8-test-coupon", 0, 5.677, [4, 3, 4], lined=False)
    s = skin()
    # Brightened skin at the frost line in the launch imagery.
    band(s, "white-weld", 4.518, 17.816, 1.663, 180)
    for a, lo, hi in ((-0.847, 7.122, 12.96), (0.873, 8.796, 12.295), (2.502, 12.532, 15.092)):
        band(s, "brushed-steel", 4.523, (lo + hi) / 2, hi - lo, 19, (a - 0.091, a + 0.091))
        for d in (-1, 1):
            tube(s, "weld", [radial(a + d * 0.091, 4.524, z) for z in (lo, hi)], 0.011, 7)
    for a in (-1.141, 1.161, 2.801):
        for j in range(3):
            z = 1.427 + j * 0.382
            bolt(s, "weld", a, 4.435, z, 0.151, 0.111, n=32)
            bolt(s, "seal", a, 4.528, z, 0.112, 0.026, n=32)
    finish(s, "sn8-trial-bands", parent)
