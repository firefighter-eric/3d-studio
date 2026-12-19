"""2023 structural article, without the external press or transport stand."""


def hsr_barrel(parent):
    s = skin()
    ports = [(i * pi / 180, 4.425, 0.564, 0.564, False) for i in (30, 90, 210, 270)]
    for i in range(3):
        pierced_course(
            s,
            ("hsr-polish", "hsr-web", "test-rolled")[i],
            1.829 * i,
            1.829 * (i + 1) - 0.003,
            ports if i == 2 else (),
        )
    skinning = finish(s, "hsr-welded-sheets", parent)
    smooth_course(skinning, s)
    s = skin()
    for z in (1.829, 3.658):
        ring(s, "test-weld", 4.498, z, 0.013, 224)
        band(s, "tt14-abraded", 4.503, z + 0.034, 0.033, 224)
    for z, w in ((0, 0.05), (5.429, 0.058)):
        turn(
            s,
            "hsr-rim",
            [
                (4.237, z),
                (4.525, z),
                (4.533, z + 0.012),
                (4.533, z + w - 0.007),
                (4.526, z + w),
                (4.237, z + w),
                (4.237, z),
            ],
            256,
            smooth=False,
        )
        band(s, "hsr-mount", 4.534, z + w / 2, 0.019, 256)
    for j in range(4):
        a = (j + 0.5) * pi / 2 - pi / 6
        for r, size, l, mat in (
            (4.473, 0.122, 0.162, "hsr-mount"),
            (4.63, 0.131, 0.028, "hsr-grind"),
            (4.65, 0.105, 0.02, "hsr-web"),
        ):
            bolt(s, mat, a, r, 0.945, size, l, n=48)
    for a, z, h in ((-49, 4.274, 0.489), (-27.4, 3.959, 0.161), (10.43, 5.066, 0.158), (130.7, 4.38, 0.27)):
        t = a * pi / 180
        plate(s, "test-weld", t, 4.518, z, 0.137, h, 0.062, 0.025)
        plate(s, "hsr-grind" if a > 100 else "carbon-satin", t, 4.555, z, 0.118, h - 0.029, 0.023, 0.01)
    finish(s, "hsr-course-seams", parent)
    s = skin()
    for a in (0, tau / 3, 2 * tau / 3):
        for d in (-1, 1):
            plate(s, "hsr-spot", a, 4.387, 5.362, 0.032, 0.194, 0.213, 0.006, 0.158 * d)
            plate(s, "hsr-mount", a, 4.277, 5.342, 0.073, 0.163, 0.084, 0.009, 0.153 * d)
            brace(
                s,
                "hsr-web",
                radial(a, 4.222, 5.445, d * 0.138),
                radial(a, 4.464, 4.939, d * 0.138),
                0.067,
                0.061,
                b=0.004,
            )
        plate(s, "hsr-mount", a, 4.299, 5.29, 0.268, 0.241, 0.163, 0.013)
        axle(s, a, 4.209, 5.359, 0.41, 0.073)
    finish(s, "hsr-clamp-bases", parent)
    s = skin()
    for j in range(2):
        a = pi / 3 + j * pi
        plate(s, "bell-alloy", a, 4.566, 3.609, 0.289, 0.536, 0.174, 0.013)
        for d in (-1, 1):
            x = d * 0.086
            brace(
                s, "hsr-mount", radial(a, 4.569, 3.512, x), radial(a, 5.117, 3.512, x), 0.046, 0.099, b=0.007
            )
            brace(
                s, "hsr-mount", radial(a, 4.569, 3.815, x), radial(a, 5.117, 3.569, x), 0.057, 0.144, b=0.006
            )
            for h in (3.466, 3.74):
                bolt(s, "hsr-line", a, 4.642, h, 0.019, 0.046, x)
        drum(s, "titanium", 0.065, 3.331, 3.513, 36, radial(a, 5.036, 0))
        drum(s, "hsr-web", 0.083, 3.31, 3.404, 32, radial(a, 5.036, 0), 0.009)
    finish(s, "hsr-alignment", parent)


def hsr_reinforced(parent):
    s = skin()
    pierced_course(s, "tt14-bright", 7.37, 8.857)
    skinning = finish(s, "hsr-skirt-skin", parent)
    smooth_course(skinning, s)
    s = skin()
    for z in (7.37, 8.859):
        turn(
            s,
            "hsr-mount",
            [
                (4.242, z),
                (4.618, z),
                (4.631, z + 0.011),
                (4.631, z + 0.047),
                (4.626, z + 0.054),
                (4.232, z + 0.054),
                (4.242, z),
            ],
            288,
            smooth=False,
        )
        ring(s, "hsr-rim", 4.599, z + 0.045, 0.009, 256)
    finish(s, "hsr-skirt-rings", parent)
    ribs = node("hsr-outer", parent)
    s = skin()
    for key, r, w, d in (
        ("hsr-web", 4.51, 0.073, 0.036),
        ("hsr-mount", 4.566, 0.027, 0.117),
        ("hsr-polish", 4.613, 0.067, 0.024),
    ):
        plate(s, key, 0, r, 8.239, w, 1.245, d, 0.004)
    brace(s, "hsr-mount", (0, -4.503, 7.483), (0, -4.601, 7.64), 0.028, 0.044, b=0.005)
    for j in range(17):
        z = 7.484 + j * 0.082
        bolt(s, "test-tack", 0, 4.498, z, 0.012, 0.02, 0.053)
        bolt(s, "hsr-spot", 0, 4.498, z, 0.009, 0.02, -0.053)
    for h in (7.496, 7.541):
        for x in (0.093, 0.18):
            bolt(s, "hsr-spot", 0, 4.486, h, 0.018, 0.03, x, n=8)
    plate(s, "tt14-inner", 0, 4.413, 8.056, 0.028, 1.271, 0.131, 0.004)
    plate(s, "hsr-web", 0, 4.332, 8.069, 0.071, 1.281, 0.035, 0.004)
    for k in range(4):
        drum(s, "hsr-spot", 0.016, 8.903, 8.913, 12, radial(k * tau / 384, 4.391, 0))
    part = finish(s, "hsr-stringer-1", ribs)
    for j in range(1, 96):
        linked(part, ribs, "hsr-stringer-" + str(j + 1)).rotation_euler.z = j * tau / 96


def hot_stage_test(root):
    dome = node("hsr-dome", root)
    ring_part = node("hsr-ring", root, spreadX=0.0, spreadZ=2.87)
    skirt = node("hsr-skirt", root, spreadX=0.0, spreadZ=5.74)
    hsr_barrel(dome)
    hsr_fin_loads(dome)
    hsr_lower_ribs(dome)
    hsr_closed_top(dome)
    hsr_vents(ring_part)
    hsr_reinforced(skirt)
