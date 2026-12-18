"""External cargo carriers and photovoltaic wings on the Gateway logistics concept."""


def xl_pallets(parent):
    carrier = node("xl-pallets", parent)
    for i in (-1, 0, 1):
        s = skin()
        r = 1.137
        a = pi + 0.923 * i
        # Mount each payload on a raised rail, clear of the dished aft blanket.
        box(s, "engine-alloy", (0, -r, 1.807), (0.479, 0.629, 0.343), bevel=0.036)
        box(s, "xl-blanket", (0, -r, 1.682), (0.662, 0.899, 0.123), bevel=0.016)
        for x in (-0.274, 0.274):
            rod(s, "titanium", (x, -r - 0.324, 1.625), (x, -r + 0.324, 1.625), 0.02, 16)
        lo = 0.027 if not i else 0.204
        hi = 1.607
        w = 0.575 if not i else 0.647
        h = 0.835
        split_tray = i == -1
        if split_tray:
            lo = 0.762
        box(s, "xl-matte", (0, -r, (hi + lo) / 2), (w, h, hi - lo), bevel=0.013)
        for d in (-1, 1):
            for k in (-1, 1):
                box(
                    s,
                    "xl-tape",
                    (0.5 * w * d, -r + k * (h / 2 - 0.006), (hi + lo) / 2),
                    (0.019, 0.032, hi - lo),
                    bevel=0.006,
                )
        for z in (lo, hi):
            box(s, "xl-blanket", (0, -r, z), (w + 0.016, h + 0.022, 0.031), bevel=0.009)
        # The exposed end of two white packages has a fine stitched cuff.
        if not split_tray:
            sh = skin()
            foil_sheet(sh, "ceramic-white", w - 0.029, h - 0.033, 0.047, origin, 32, 0.0032)
            # Turn the outward face towards -Z, maintaining its winding.
            sh["v"] = [(x, -r - y, lo - 0.021 - z) for x, y, z in sh["v"]]
            start = len(s["v"])
            s["v"].extend(sh["v"])
            for face_ids in sh["f"]:
                face(s, "ceramic-white", [v + start for v in face_ids])
            for d in (-1, 1):
                box(s, "xl-tape", (0, -r + d * h / 2, lo + 0.058), (w, 0.009, 0.012))
                for x in circle(-0.25, 0.25, 8):
                    drum(s, "steel", 0.005, lo - 0.023, lo - 0.014, 8, (x, -r + d * (h / 2 - 0.009), 0))
        else:
            # A shallow split tray with two small rectangular boxes in the end view.
            for j in (-1, 1):
                x = j * 0.156
                if j == -1:
                    box(s, "xl-matte", (x, -r, 0.544), (0.296, 0.802, 0.44), bevel=0.012)
                    box(s, "xl-tape", (x, -r, 0.314), (0.314, 0.825, 0.025), bevel=0.006)
                    continue
                box(s, "seal", (x, -r, lo - 0.039), (0.292, 0.79, 0.056), bevel=0.011)
                box(s, "xl-tape", (x, -r, 0.546), (0.287, 0.763, 0.349), bevel=0.009)
                for d in (-1, 1):
                    y = -r + 0.185 * d
                    box(s, "xl-blanket", (x, y, 0.364), (0.28, 0.354, 0.037), bevel=0.006)
                    box(s, "ivory", (x, y, 0.342), (0.249, 0.323, 0.016), bevel=0.006)
        finish(s, "covered-payload-" + str(i + 2), carrier, az=a)


def xl_panel(wing):
    s = skin()
    box(s, "ivory", origin, (1.536, 0.028, 2.342), bevel=0.008)
    box(s, "xl-bus", (0, -0.014, 0), (1.501, 0.008, 2.316), bevel=0.003)
    box(s, "xl-graphite", (0, 0.014, 0), (1.507, 0.01, 2.311), bevel=0.003)
    for i in range(16):
        x = (i - 7.5) * 0.09141
        for j in range(24):
            z = (j - 11.5) * 0.0951
            paint = ("xl-cell", "xl-indigo", "xl-glass", "xl-cell")[(i * i + 7 * j + i * j) % 4]
            dragon_cell(s, paint, x, z, 0.04466, 0.0468)
            box(s, "xl-bus", (x, -0.0208, z), (0.00174, 0.00065, 0.0912))
            if j and i:
                box(s, "steel", (x - 0.045705, -0.0205, z - 0.04755), (0.009, 0.002, 0.009))
    # The two bus runs, face / back hinge straps and frame are separate from the cells.
    for z in (-0.57, 0.57):
        box(s, "xl-bus", (0, -0.019, z), (1.475, 0.002, 0.0025))
        box(s, "titanium", (0, 0.021, z), (1.471, 0.004, 0.012))
    for d in (-1, 1):
        x = d * 0.736
        for z in (-0.992, 0.992):
            box(s, "xl-bus", (x, 0.026, z), (0.056, 0.022, 0.096), bevel=0.004)
            bolt(s, "titanium", pi, 0.032, z, 0.012, 0.011, -x, 10)
        box(s, "xl-tape", (0, 0.022, 1.141 * d), (1.488, 0.009, 0.013), bevel=0.003)
        box(s, "xl-lip", (x, 0.021, 0), (0.039, 0.008, 2.217), bevel=0.003)
    return finish(s, "xl-panel-1", wing, (0.768, 0, 0), cells=384)


def xl_arrays(root):
    axis = 2.113
    hinge = XL_AXIS
    group = node("xl-power", root)
    yoke = skin()
    for lo, hi, r, k in (
        (1.624, 1.83, 0.141, "titanium"),
        (1.785, 1.881, 0.157, "steel"),
        (1.869, 2.024, 0.098, "xl-graphite"),
        (1.906, 1.997, 0.121, "xl-blanket"),
    ):
        rod(yoke, k, (lo, 0, hinge), (hi, 0, hinge), r, 52)
    # Braces terminate at the aft fairing, with a lug at each end of the crossbeam.
    for j in (-1, 1):
        lug = (1.961, 0.654 * j, hinge - 0.357)
        for d in (-1, 1):
            foot = (1.324, 0.369 * j, hinge - 0.275 + 0.054 * d)
            rod(yoke, "brushed-aluminium", foot, (1.962, 0.654 * j, hinge - 0.357 + 0.064 * d), 0.016, 16)
        box(yoke, "steel", lug, (0.059, 0.065, 0.167), bevel=0.009)
        rod(yoke, "steel", lug, (1.969, 0, hinge - 0.312), 0.023, 16)
    rod(yoke, "titanium", (1.966, 0, hinge - 0.313), (1.966, 0, hinge), 0.023, 16)
    # Two fixed triangles carry the bearing, the wide backing bar turns with the wing.
    support = finish(yoke, "xl-bearing-starboard", group)
    linked(support, group, "xl-bearing-port").rotation_euler.z = pi
    star = node("solar-pivot-starboard", group, (axis, 0, hinge), articulation="solar-array")
    wing = node("xl-wing-starboard", star)
    master = xl_panel(wing)
    s = skin()
    pitch = (8.4 - axis - 1.536) / 3
    for i in range(1, 4):
        linked(master, wing, "xl-panel-" + str(i + 1)).location.x += i * pitch
        x = 0.768 + (i - 0.5) * pitch
        dragon_hinge(s, x)
    rod(s, "brushed-aluminium", (-0.107, 0, 0), (0.022, 0, 0), 0.126, 56)
    rod(s, "titanium", (-0.085, 0, 0), (-0.067, 0, 0), 0.137, 64)
    box(s, "ivory", (-0.047, 0, 0), (0.038, 0.063, 1.967), bevel=0.008)
    for d in (-1, 1):
        box(s, "steel", (-0.009, 0, 0.816 * d), (0.117, 0.052, 0.059), bevel=0.007)
        bolt(s, "engine-alloy", 0, 0.024, 0.816 * d, 0.011, 0.016, 0.029, 8)
        pipe(
            s,
            "xl-graphite",
            [
                (-0.169, 0.085, 0.06 * d),
                (-0.041, 0.185, 0.32 * d),
                (-0.009, 0.054, 0.54 * d),
                (0.143, 0.018, 0.54 * d),
            ],
            0.014,
            10,
        )
    finish(s, "xl-array-hinges", wing)
    port = node("solar-pivot-port", group, (-axis, 0, hinge), articulation="solar-array")
    linked(wing, port, "xl-wing-port").rotation_euler.y = pi


def near_moon(root):
    ship = node("xl-logistics", root)
    xl_hull(ship)
    xl_dock(ship)
    xl_grapple(ship)
    xl_pods(ship)
    xl_aft(ship)
    xl_pallets(ship)
    xl_arrays(ship)
