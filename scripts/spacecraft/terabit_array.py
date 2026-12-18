"""V3 long continuous blankets. Four stitched 19 m lengths on each side.
The grid count follows the Starlink illustration. Conductors and fixings are illustrative.
"""

finishes.update(
    {
        "s3-crystal": ("23345a", 0.451, 0.205),
        "s3-back": ("475072", 0.437, 0.244),
        "s3-web": ("191d2c", 0.232, 0.36),
        "s3-border": ("8792a8", 0.747, 0.274),
        "s3-strap": ("444962", 0.442, 0.311),
    }
)


def solar_course(strip):
    s = skin()
    w = 19 / 32
    h = 0.625
    box(s, "s3-web", (0, 0, 0), (w - 0.0021, h - 0.003, 0.0041), bevel=0.0009)
    box(s, "s3-back", (0, 0, -0.0024), (w - 0.005, h - 0.006, 0.0011))
    # Chamfered silicon plates with three metallic traces, joined between cells.
    for k in range(4):
        x = (k - 1.5) * (w - 0.011) / 4
        for i in range(4):
            y = (i - 1.5) * 0.153
            a, b = (w - 0.011) / 8 - 0.0011, 0.0755
            key = ("s3-crystal", "cell-cobalt", "cell-indigo", "cell-glass")[(i + 3 * k + i * k) % 4]
            corners = [
                (-a + 0.009, -b),
                (a - 0.009, -b),
                (a, -b + 0.009),
                (a, b - 0.009),
                (a - 0.009, b),
                (-a + 0.009, b),
                (-a, b - 0.009),
                (-a, -b + 0.009),
            ]
            loft(
                s,
                key,
                [[(x + u, y + v, z) for u, v in corners] for z in (0.002, 0.00298)],
                smooth=False,
                caps=True,
            )
            for j in range(3):
                xx = x + (j - 1) * 0.0441
                box(s, "contact", (xx, y, 0.0031), (0.00064, 0.148, 0.00031))
                for d in (-1, 1):
                    box(s, "s3-border", (xx, y + d * 0.072, 0.00325), (0.0019, 0.006, 0.0003))
                if i:
                    box(s, "v3-billet", (xx, y - 0.0765, 0.0034), (0.0011, 0.007, 0.00032))
    for d in (-1, 1):
        y = (h / 2 - 0.004) * d
        box(s, "s3-strap", (0, y, 0), (w - 0.001, 0.007, 0.008), bevel=0.0012)
        box(s, "s3-border", (d * (w / 2 - 0.002), 0, 0), (0.004, 0.61, 0.007), bevel=0.001)
        for j in range(5):
            x = (j - 2) * 0.116
            box(s, "v3-rail", (x, y, 0.0036), (0.023, 0.007, 0.0018))
            for k in (-1, 1):
                drum(s, "s3-web", 0.00145, 0.0044, 0.0047, 10, (x + k * 0.007, y, 0))
    for k in range(3):
        box(s, "s3-strap", (0, (k - 1) * 0.153, -0.0032), (w - 0.006, 0.0014, 0.0009))
    master = finish(s, "blanket-block-01", strip, cells=16)
    for j in range(32):
        panel = linked(master, strip, "blanket-block-" + str(j + 1)) if j else master
        panel.location.x = (j + 0.5) * w


def banded_arrays(bus):
    for side in (-1, 1):
        array = node(
            "left-blanket" if side < 0 else "right-blanket",
            bus,
            (3.78 * side, 0, -0.24),
            pi if side < 0 else 0,
        )
        for j in range(4):
            if not j and side < 0:
                strip = node("solar-ribbon", array, nominalLength=19)
                solar_course(strip)
                template = strip
            else:
                strip = linked(template, array, "solar-ribbon-" + str(j + 1))
            strip.location.y = (j - 1.5) * 0.625
        # The four long strips share edge tape. The spanwise seams stay flexible.
        s = skin()
        for k in range(5):
            y = (k - 2) * 0.625
            box(s, "s3-border" if k in (0, 2, 4) else "s3-strap", (9.5, y, -0.001), (19, 0.007, 0.0045))
        for x in (0.008, 18.992):
            box(s, "v3-billet", (x, 0, -0.006), (0.016, 2.508, 0.013), bevel=0.004)
            for j in range(17):
                drum(s, "v3-coating", 0.005, -0.015, -0.011, 12, (x, (j - 8) * 0.151, 0))
        finish(s, "selvedges", bus, (3.78 * side, 0, -0.24), pi if side < 0 else 0)
        yoke = skin()
        for t in (-1, 1):
            a = (1.395, t * 0.017, -0.24)
            b = (2.92, t * 0.291, -0.243)
            c = (3.794, t * 0.177, -0.249)
            for i, (p, q) in enumerate(((a, b), (b, c))):
                for z in (-0.012, 0.012):
                    rod(
                        yoke,
                        "v3-rail",
                        Vector(p) + Vector((0, 0, z)),
                        Vector(q) + Vector((0, 0, z)),
                        0.008,
                        8,
                    )
                # Alternating webs between the two spar chords.
                n = 29 if i else 49
                for k in range(n):
                    v = 0.012 * (-1) ** k
                    rod(
                        yoke,
                        "v3-trim",
                        Vector(p).lerp(Vector(q), k / n) + Vector((0, 0, v)),
                        Vector(p).lerp(Vector(q), (k + 1) / n) - Vector((0, 0, v)),
                        0.0042,
                        6,
                    )
            for p in (a, b, c):
                drum(yoke, "v3-rail", 0.023, -0.024, 0.024, 36, p, 0.003)
                for d in (-1, 1):
                    drum(yoke, "v3-billet", 0.015, 0.024 * d - 0.004, 0.024 * d + 0.004, 24, p, 0.001)
                    drum(yoke, "v3-coating", 0.009, 0.028 * d - 0.003, 0.028 * d + 0.003, 6, p)
            box(yoke, "v3-carbon", (3.792, t * 0.177, -0.256), (0.045, 0.132, 0.029), bevel=0.006)
        for k, x0, x1, r in (
            ("v3-carbon", 1.261, 1.363, 0.096),
            ("v3-rail", 1.335, 1.352, 0.102),
            ("v3-trim", 1.35, 1.39, 0.061),
        ):
            rod(yoke, k, (x0, 0, -0.24), (x1, 0, -0.24), r, 48)
        for k in range(12):
            a = tau * k / 12
            p = 0.078 * cos(a)
            q = -0.24 + 0.078 * sin(a)
            rod(yoke, "v3-billet", (1.361, p, q), (1.372, p, q), 0.008, 6)
        finish(yoke, "array-yoke", bus, az=pi if side < 0 else 0)
