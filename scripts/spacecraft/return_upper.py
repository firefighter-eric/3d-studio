"""Gold wrap and short dark bell from the 2011 second-stage return sequence."""


def shield_head(upper):
    # The gold edge stays high on one side and runs down the opposite flank.
    n = 176
    s = skin()

    def hem(dr, dz):
        return [
            radial(i * tau / n, 1.846 + dr, 6.321 - 3.116 * max(0, sin(i * tau / n)) ** 3.21 + dz)
            for i in range(n)
        ]

    shoulders = [
        (1.846, 6.376),
        (1.845, 6.741),
        (1.827, 6.865),
        (1.781, 6.965),
        (1.7, 7.058),
        (1.636, 7.103),
        (1.62, 7.122),
        (1.54, 7.219),
        (1.437, 7.315),
        (1.304, 7.435),
        (1.128, 7.582),
        (0.918, 7.721),
        (0.656, 7.841),
        (0.35, 7.927),
        (0.128, 7.947),
        (0, 7.95),
    ]
    loft(s, "taper-felt", [hem(-0.027, 0), hem(0, 0), hem(0, 0.022)])
    loft(s, "tan-tps", [hem(0, 0.022), [radial(i * tau / n, 1.846, 6.376) for i in range(n)]])
    turn(s, "tan-tps", shoulders, n)
    edge = hem(0.001, 0.026)
    tube(s, "tan-tps", edge + [edge[0]], 0.007, 7)
    for r, z in ((1.636, 7.103), (1.304, 7.435), (0.656, 7.841)):
        ring(s, "tan-tps", r, z, 0.006, 128, 6)
    for j in range(12):
        a = j * tau / 12
        tube(s, "tan-tps", [radial(a, r + 0.002, z) for r, z in shoulders[5:-1]], 0.0041, 6)
    finish(s, "swept-gold-shield", upper)


def upper_lander(upper):
    leg = node("upper-leg-1", upper, az=pi / 4)
    s = skin()
    plate(s, "engine-alloy", 0, 1.39, -0.105, 0.453, 0.429, 0.354, 0.067)
    rod(s, "steel", (-0.271, -1.396, -0.211), (0.271, -1.396, -0.211), 0.124, 32)
    for d in (-1, 1):
        rod(s, "titanium", (d * 0.273, -1.396, -0.211), (d * 0.3, -1.396, -0.211), 0.096, 10)
        bolt(s, "steel", 0, 1.561, -0.086, 0.027, 0.04, 0.151 * d, 8)
    finish(s, "upper-pivot", leg)
    near = (0, -1.433, -2.334)
    far = (0, -2.575, -3.193)
    footpad(leg, near, far, 0.216)
    extensible(leg, "upper-strut", (0, -1.396, -0.211), near, far, 0.181)
    for j in range(1, 4):
        linked(leg, upper, "upper-leg-" + str(j + 1)).rotation_euler.z = pi / 4 + j * pi / 2


def return_stage(root):
    upper = node("return-upper", root, (0, 0, 33.871), landPos=[2.7, 3.333, 0.0])
    s = skin()
    drum(s, "return-skin", 1.832, 0, 6.371, 176, bevel=0.031)
    for z in (0.061, 0.239, 1.762, 4.405, 5.906):
        band(s, "ivory", 1.834, z, 0.027, 176)
    for i in range(44):
        a = tau * i / 44
        bolt(s, "steel", a, 1.833, 0.124, 0.013, 0.009)
    for z in (0.721, 4.221):
        hatch(s, -pi / 2, z, 0.462, 0.537, 1.833, "ceramic-white")
    for z in (0.951, 2.313, 5.1):
        hatch(s, pi - 0.842, z, 0.331, 0.388, 1.834, "ivory")
    finish(s, "upper-white-body", upper)
    ink = skin()
    for a in (0, pi):
        falcon_crest(ink, a, 1.839, 3.413, "return-skin", "falcon-red", round_nine=True, show_flag=False)
    finish(ink, "red-wing-nine", upper)
    s = skin()
    drum(s, "taper-felt", 1.623, -0.103, 0.009, 128, bevel=0.022)
    turn(s, "dark-cowl", [(1.588, -0.119), (1.622, -0.033), (1.756, -0.011), (1.762, 0.005)], 128)
    for i in range(24):
        a = tau * i / 24
        bolt(s, "steel", a, 1.626, -0.035, 0.016, 0.013)
        if i % 6 != 3:
            rod(s, "titanium", radial(a, 0.747, -0.126), radial(a, 1.374, -0.107), 0.024)
    finish(s, "upper-recovery-deck", upper)
    # The public film shows a short, wide bell relative to the telescoping legs.
    s = skin()
    outline = [
        (1.031, -1.073),
        (1.013, -0.896),
        (0.972, -0.705),
        (0.908, -0.541),
        (0.817, -0.356),
        (0.61, -0.144),
        (0.534, -0.094),
    ]
    turn(s, "carbon-satin", outline, 128)
    turn(s, "heat", [(r - 0.036, z) for r, z in reversed(outline)], 128)
    turn(s, "engine-alloy", [(0.995, -1.073), (1.031, -1.073), (1.031, -1.056)], 128)
    drum(s, "shadow", 0.634, -0.175, -0.146, 64)
    for r, z in outline[:-1]:
        ring(s, "engine-alloy", r, z + 0.005, 0.017, 96, 6)
    for j in range(12):
        a = j * tau / 12
        tube(s, "titanium", [radial(a, r + 0.006, z) for r, z in outline[1:]], 0.008, 8)
    finish(s, "return-nozzle", upper)
    shield_head(upper)
    upper_lander(upper)
