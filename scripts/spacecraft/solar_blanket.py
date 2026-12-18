"""Articulated photovoltaic strips. X along each hinge, Z along the deployed wing."""

finishes.update(
    {
        "cell-indigo": ("172754", 0.34, 0.236),
        "cell-cobalt": ("152755", 0.28, 0.27),
        "cell-glass": ("172956", 0.35, 0.201),
        "contact": ("899ab7", 0.85, 0.4),
        "backsheet": ("dbddd9", 0.085, 0.5),
        "coverlay": ("896237", 0.44, 0.43),
        "wing-web": ("21293b", 0.35, 0.421),
    }
)


def segment_strip(width, pitch, columns, rows, intercell="wing-web"):
    s = skin()
    # Nonconducting backing, edge stiffeners and a dark bed visible around each wafer.
    half = pitch / 2
    box(s, "backsheet", (0, 0.0011, 0), (width - 0.021, 0.003, pitch - 0.021), bevel=0.0006)
    box(s, intercell, (0, -0.0014, 0), (width - 0.014, 0.0029, pitch - 0.019))
    for d in (-1, 1):
        box(s, "wing-web", (d * (width / 2 - 0.006), 0, 0), (0.012, 0.0078, pitch - 0.021), bevel=0.0016)
        box(s, "titanium", (d * (width / 2 - 0.002), 0.0001, 0), (0.004, 0.009, pitch - 0.038), bevel=0.001)
        box(s, "seal", (0, 0, d * (half - 0.013)), (width - 0.013, 0.009, 0.009), bevel=0.0014)
        for k in range(5):
            xx = d * (width / 2 - 0.0075)
            zz = (k - 2) * (pitch - 0.067) / 4
            rod(s, "steel", (xx, -0.0047, zz), (xx, 0.0043, zz), 0.00252, 12)
    px, pz = (width - 0.045) / columns, (pitch - 0.044) / rows
    w, h = (px - 0.0027) / 2, (pz - 0.0023) / 2
    cut = min(w, h) * 0.096
    for i in range(columns):
        x = px * (i - (columns - 1) / 2)
        for j in range(rows):
            z = pz * (j - (rows - 1) / 2)
            c = ("cell-indigo", "cell-cobalt", "cell-glass")[(i * 7 + j + i * j) % 3]
            # Start from the back. X cross Z faces the incident light (-Y).
            outline = [
                (-w + cut, -h),
                (w - cut, -h),
                (w, -h + cut),
                (w, h - cut),
                (w - cut, h),
                (-w + cut, h),
                (-w, h - cut),
                (-w, -h + cut),
            ]
            loft(
                s,
                c,
                [[(x + a, y, z + b) for a, b in outline] for y in (-0.0027, -0.00359)],
                smooth=False,
                caps=True,
            )
            for d in (-1, 0, 1):
                xx = x + d * w * 0.634
                box(s, "contact", (xx, -0.00373, z), (0.00064, 0.00033, 2 * h - 0.002))
                if j:
                    box(s, "steel", (xx, -0.00387, z - h - 0.001), (0.00194, 0.00065, 0.009))
            for d in (-1, 1):
                box(s, "seam", (x, 0.00287, z + h * d * 0.588), (w * 1.94, 0.00061, 0.00093))
        for d in (-1, 1):
            box(s, "coverlay", (x, 0.00324, d * (half - 0.028)), (0.042, 0.00143, 0.019))
            for p in (-1, 1):
                xx = x + p * 0.014
                rod(
                    s,
                    "brass",
                    (xx, 0.0035, d * (half - 0.028)),
                    (xx, 0.0044, d * (half - 0.028)),
                    0.00261,
                    10,
                )
    for j in range(5):
        x = (j - 2) * (width - 0.175) / 4
        box(s, "ivory", (x, 0.00345, 0), (0.009, 0.0016, pitch - 0.039))
        for d in (-1, 1):
            z = half * d
            # Interleaved knuckles leave clearance on the inside of the fold.
            for k in (-1, 1) if d > 0 else (0,):
                u = x + k * 0.026
                box(s, "titanium", (u, 0, z - 0.012 * d), (0.022, 0.0057, 0.023), bevel=0.001)
                rod(s, "steel", (u - 0.0118, 0, z), (u + 0.0118, 0, z), 0.0047, 16)
            if d > 0:
                rod(s, "seal", (x - 0.041, 0, z), (x + 0.041, 0, z), 0.00254, 16)
                for a in (-1, 1):
                    rod(s, "brass", (x + a * 0.0375, 0, z), (x + a * 0.0421, 0, z), 0.0052, 16)
    return s


def accordion(parent, name, at, width, length, folds, columns, rows, angle=60, az=0):
    wing = node(name, parent, at, az, sections=folds, span=length)
    pitch = length / folds
    template = segment_strip(width, pitch, columns, rows)
    roll = pi * angle / 180
    for i in range(folds):
        part = name + "-leaf-" + str(i + 1)
        strip = linked(first, wing, part) if i else finish(template, part, wing, cells=columns * rows)
        if i == 0:
            first = strip
        strip.location = (0, 0, (i + 0.5) * pitch)
        strip["halfY"] = -sin(roll) * pitch / 2
        strip["halfZ"] = cos(roll) * pitch * (i + 0.5)
        strip["halfRoll"] = roll if i % 2 == 0 else -roll
    return wing
