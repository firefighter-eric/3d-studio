"""Small test installations on early Starship prototypes. All dimensions in metres."""


def trial_tiles(parent, label, bearing, elevation, rows, pitch=0.254, lined=True, continuous=False):
    # Keep the rows on the cylinder: a planar decal would intersect the centre
    # and stand proud of the tank by several decimetres at the patch edges.
    s = skin()
    rad = pitch / sqrt(3)
    height = rad * (2 + 1.5 * (len(rows) - 1))
    width = pitch * (max(rows) + (0.5 if min(rows) == max(rows) else 0))
    arc = (bearing - (width / 2 + 0.04) / 4.5, bearing + (width / 2 + 0.04) / 4.5)
    if lined and (len(rows) > 3 or max(rows) > 3):
        # A field adjoining another one uses the lower field's backing up
        # to the horizontal join. Avoid coplanar layers underneath the seam.
        for key, radius, border in (("weld", 4.519, 0.063), ("seal", 4.524, 0.025)):
            inset = rad / 2 + border if continuous else 0
            band(s, key, radius, elevation + inset / 2, height + border - inset, max(32, max(rows) * 4), arc)
        for a in arc:
            for z in circle(elevation - height * 0.489, elevation + height * 0.489, len(rows)):
                bolt(s, "titanium", a, 4.478, z, 0.018, 0.064, n=8)
    for j, n in enumerate(rows):
        z = elevation + (j - (len(rows) - 1) / 2) * rad * 1.5
        for i in range(n):
            offset = 0 if min(rows) != max(rows) else (0.25 if j % 2 else -0.25)
            a = bearing + (i - (n - 1) / 2 + offset) * pitch / 4.5
            seed = (i * 173 + j * 83 + i * j * 41 + i**2 * 11) % 29
            top = 4.592 + (seed % 5) * 0.00074
            strips = []
            for k, r in ((0.994, 4.49), (0.994, 4.54), (0.979, 4.545), (0.971, top - 0.006), (0.933, top)):
                strips.append(
                    [
                        radial(a + rad * k * cos(t) / 4.5, r, z + rad * k * sin(t))
                        for t in [(m + 0.5) * tau / 6 for m in range(6)]
                    ]
                )
            loft(s, "thermal-pad", strips[:2], smooth=False)
            loft(s, "seal", strips[1:3], smooth=False)
            loft(s, "test-ceramic", strips[2:], smooth=False)
            face(s, "test-carbon" if seed < 26 else "test-ceramic", list(range(len(s["v"]) - 6, len(s["v"]))))
    finish(s, label, parent, tileCount=sum(rows))
