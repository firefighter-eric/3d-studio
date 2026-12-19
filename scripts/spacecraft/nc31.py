"""NC31, the short structural cone in its March 2023 test configuration."""


def nc31_radius(h):
    return 4.5 - 3.136 * max(0, (h - 1.198) / 12.59) ** 2.225


def nc31_barrel(hull):
    s = skin()
    a = pi / 2
    z = 0.951

    # Elongated access hole. Straight sides and two semicircular ends,
    # with a thin rolled return through the thickness of the sheet.
    def path(r, w, square=False):
        pts = []
        for d in (1, -1):
            for u in circle(-1, 1, 31)[:-1]:
                pts.append(radial(a + d * w / 4.5, r, z + 0.232 * d * u))
            for t in circle(0, pi, 64)[:-1]:
                x = cos(t)
                y = sin(t)
                if square:
                    q = max(abs(x), y)
                    x /= q
                    y /= q
                h = (1.829 - z if d > 0 else z) if square else (0.232 + w)
                pts.append(radial(a + d * x * w / 4.5, r, z + d * (0.232 + y * (h - 0.232))))
        return pts

    for sign, r, key in ((1, 4.5, "tt14-cold"), (-1, 4.473, "nc31-inside")):
        start = len(s["v"])
        turn(s, key, [(r, 0), (r, 1.829)][::sign], 300, arc=(a + 0.132, a + tau - 0.132))
        outer = path(r, 0.594, True)
        rim = path(r, 0.216)
        rows = []
        for j in range(12):
            row = []
            for p, q in zip(outer, rim):
                x, y, h = Vector(p).lerp(Vector(q), j / 12)
                k = r / sqrt(x * x + y * y)
                row.append((x * k, y * k, h))
            rows.append(row)
        loft(s, key, (rows + [rim])[::sign])
        s.setdefault("cylinder", []).append((start, len(s["v"]), sign))
    loft(s, "tt14-hem", [path(4.497, 0.261), path(4.506, 0.253), path(4.509, 0.218), path(4.497, 0.213)])
    loft(s, "nc31-weld", [path(4.499, 0.213), path(4.47, 0.213), path(4.461, 0.227), path(4.474, 0.244)])
    for i, p in enumerate(path(4.501, 0.285)):
        if i % 3:
            continue
        x, y, h = p
        rod(s, "nc-tack", p, (x * 1.003, y * 1.003, h), 0.009, 7)
    turn(
        s,
        "tt14-hem",
        [
            (4.473, 0.189),
            (4.283, 0.074),
            (4.278, 0.015),
            (4.546, 0.015),
            (4.591, 0.039),
            (4.584, 0.073),
            (4.512, 0.13),
            (4.5, 0.16),
        ],
        211,
        smooth=False,
    )
    drum(s, "nc31-inside", 4.471, 0.044, 0.076, 173)
    obj = finish(s, "nc31-barrel", hull)
    smooth_course(obj, s)
    s = skin()
    for i in range(5):
        a = tau * i / 240
        for h in (1.759, 1.858):
            bolt(s, "nc31-weld", a, 4.49, h, 0.01, 0.016, n=8)
        drum(s, "nc-tack", 0.021, 0.062, 0.102, 7, radial(a, 4.543, 0))
    plate(s, "tt14-abraded", 0, 4.5, 1.799, 0.116, 0.179, 0.014, 0.009)
    for d in (-1, 1):
        bolt(s, "nc31-grey", 0, 4.509, 1.803, 0.016, 0.017, d * 0.038)
        plate(s, "nc-tack", 0, 4.496, 0.139, 0.143, 0.032, 0.018, 0.003, 0.109 * d)
    nc_set(s, hull, "nc31-sill", 48, tau / 96)


def nc31_skin(hull):
    s = skin()
    levels = (1.829, 3.05, 4.677, 5.776, 6.882, 8.069, 13.788)
    for i in range(len(levels) - 1):
        L, H = levels[i : i + 2]
        n = max(12, round((H - L) * 7))
        for k, sign in (("tt14-bright" if i in (0, 3, 4, 5) else "tt14-finish", 1), ("nc31-inside", -1)):
            rows = []
            for z in circle(L, H, n if sign > 0 else max(5, n // 2)):
                row = []
                r = nc31_radius(z)
                for a in circle(0, tau, 264 if sign > 0 else 142)[:-1]:
                    # Slight crowning at the vertical gore joints on an
                    # otherwise much smoother shell than the NC12 article.
                    envelope = min(1, (z - L) * 2, (H - z) * 2)
                    swell = 0.006 * sin(12 * a + 0.314 * z) * sin(0.77 * z) + 0.0024 * cos(32 * a + 0.146 * z)
                    row.append(radial(a, r + swell * envelope - (0.028 if sign < 0 else 0), z))
                rows.append(row)
            loft(s, k, rows[::sign])
        ring(s, "nc31-weld", nc31_radius(L) - 0.003, L, 0.01, 253, 7)
        ring(s, "nc31-inside", nc31_radius(L) - 0.077, L, 0.059, 158)
    finish(s, "nc31-ogive", hull)
    s = skin()
    for h in (1.917, 2.985, 4.631, 5.759, 6.769, 8.014, 8.101):
        r = nc31_radius(h)
        for j in range(16):
            a = j * tau / 384
            bolt(s, "nc-tack" if j % 4 else "nc31-grey", a, r - 0.009, h, 0.009, 0.015, n=7)
        for dx in (-0.022, 0.022):
            plate(s, "tt14-witness", 0, r + 0.001, h + 0.014, 0.014, 0.047, 0.011, 0.002, dx)
    nc_set(s, hull, "nc31-ring-prints", 24)
    s = skin()
    for h in circle(1.902, 13.662, 133):
        for dx in (-0.043, 0.043):
            bolt(s, "nc-tack", 0, nc31_radius(h) - 0.009, h, 0.008, 0.014, dx, n=7)
    tube(
        s,
        "tt14-witness",
        [radial(0, nc31_radius(h) - 0.004, h) for h in circle(1.829, 13.788, 107)],
        0.009,
        9,
    )
    nc_set(s, hull, "nc31-long-prints", 16, 0.198)


def nc31_tabs(hull):
    s = skin()
    # Six small tangs on the cone. Form the eye from an annular mesh
    # normal to the tangent, leaving room through the cheeks for the pin.
    h = 12.224
    r = nc31_radius(h)
    for dx in (-0.074, 0.074):
        plate(s, "nc31-weld", 0, r, h, 0.092, 0.39, 0.224, 0.022, dx)
        brace(
            s,
            "nc31-eye",
            radial(0, r + 0.116, h + 0.179, dx),
            radial(0, r + 0.224, h - 0.442, dx),
            0.044,
            0.174,
            b=0.009,
        )
        for i in range(3):
            z = h + 0.104 - 0.191 * i
            bolt(s, "nc31-lip", 0, nc31_radius(z) + 0.037, z, 0.019, 0.046, dx)
    tangent = []
    for R, x in (
        (0.063, -0.067),
        (0.121, -0.067),
        (0.13, -0.054),
        (0.13, 0.054),
        (0.121, 0.067),
        (0.063, 0.067),
        (0.054, 0.058),
        (0.054, -0.058),
        (0.063, -0.067),
    ):
        tangent.append(
            [(x, -r - 0.164 + R * cos(t), h + 0.198 + R * sin(t)) for t in circle(0, tau, 42)[:-1]]
        )
    loft(s, "nc31-eye", tangent)
    plate(s, "nc31-lip", 0, r + 0.17, h, 0.112, 0.266, 0.167, 0.014)
    for d in (-1, 1):
        for j in range(9):
            z = h - 0.387 + 0.071 * j
            bolt(s, "nc31-weld", 0, nc31_radius(z) - 0.009, z, 0.014, 0.022, d * 0.168)
    nc_set(s, hull, "nc31-lifting-eyes", 6)
    s = skin()
    for z in (3.396, 5.837, 8.781):
        r = nc31_radius(z)
        plate(s, "tt14-inner", 0, r, z, 0.459, 0.302, 0.107, 0.023)
        plate(s, "nc31-weld", 0, r + 0.042, z, 0.386, 0.184, 0.111, 0.016)
        for i in (-1, 1):
            brace(
                s,
                "nc31-grey",
                radial(0, r + 0.046, z - 0.089, 0.149 * i),
                radial(0, r + 0.663, z + 0.048, 0.106 * i),
                0.051,
                0.092,
            )
            rod(
                s,
                "tt14-hem",
                radial(0, r + 0.05, z + 0.12, i * 0.077),
                radial(0, r + 0.61, z + 0.042, i * 0.094),
                0.017,
                16,
            )
            for j in (-1, 1):
                bolt(s, "nc31-lip", 0, r + 0.063, z + 0.108 * j, 0.016, 0.052, i * 0.173)
        axle(s, 0, r + 0.637, z + 0.041, 0.423, 0.051)
        for j in range(3):
            u = z + 0.351 - 0.32 * j
            for k in (-1, 1):
                for i in range(12):
                    bolt(
                        s,
                        "nc31-weld",
                        k * (0.099 + 0.019 * j),
                        nc31_radius(u + i * 0.031) - 0.004,
                        u + i * 0.031,
                        0.011,
                        0.019,
                    )
    nc_set(s, hull, "nc31-side-lugs", 2)
