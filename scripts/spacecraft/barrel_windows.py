"""Open access panels on curved sheet. Tangential dimensions are arc lengths in metres."""


def barrel_window(
    s, a, z, span, h, width, height, corner, outer=4.5, wall=0.043, key="mill-steel", lip=0.017
):
    """One repeat bounded at +/- span/2. Keep the rim, reveals and inside continuous."""

    def point(x, y, r):
        return radial(a + x / outer, r, z + y)

    def outline(pad, r, edge=False):
        row = []
        for j, (dx, dy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
            cx = dx * (width / 2 - corner)
            cy = dy * (height / 2 - corner)
            for k, t in enumerate(circle(j * pi / 2, (j + 1) * pi / 2, 6)):
                x = cx + (corner + pad) * cos(t)
                y = cy + (corner + pad) * sin(t)
                if edge:
                    u = k / 3 if j % 2 == 0 else 2 - k / 3
                    x = dx * (width + (span - width) * min(1, 2 - u)) / 2
                    y = dy * (height + (h - height) * min(1, u)) / 2
                row.append(point(x, y, r))
            for t in range(1, 7):
                d = 1 - t / 3.5
                if j % 2:
                    row.append(
                        point(
                            dx * (span / 2 if edge else width / 2 + pad),
                            d * cy if not edge else d * dy * height / 2,
                            r,
                        )
                    )
                else:
                    row.append(
                        point(
                            d * cx if not edge else d * dx * width / 2,
                            dy * (h / 2 if edge else height / 2 + pad),
                            r,
                        )
                    )
        return row

    inside = outer - wall
    loft(s, key, [outline(0, outer, True), outline(lip * 1.65, outer)])
    loft(
        s,
        "rim",
        [
            outline(lip * 1.65, outer),
            outline(lip, outer + lip / 2),
            outline(lip / 3, outer + lip / 2),
            outline(0, outer),
        ],
    )
    loft(s, "titanium", [outline(0, outer), outline(0, inside)])
    loft(s, "brushed-steel", [outline(0, inside), outline(0, inside, True)])
