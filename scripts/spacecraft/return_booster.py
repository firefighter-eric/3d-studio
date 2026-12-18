"""2011 animation. The black tail, leg fairings and struts are visual estimates."""

finishes.update(
    {
        "dark-cowl": ("434750", 0.347, 0.468),
        "taper-felt": ("1c1b20", 0.15, 0.676),
        "tan-tps": ("b39768", 0.325, 0.466),
        "return-skin": ("e6e7ec", 0.195, 0.317),
        "visor": ("112032", 0.527, 0.134),
        "pilot-jet": ("804b32", 0.684, 0.342),
    }
)


def return_barrel(first):
    s = skin()
    drum(s, "ceramic-white", 1.83, 4.112, 30.841, 184, bevel=0.017)
    for z in (4.27, 6.831, 10.659, 15.572, 23.644, 27.017, 30.583, 30.759):
        band(s, "ivory", 1.834, z, 0.039, 168)
        band(s, "seam", 1.836, z - 0.017, 0.012, 168)
    for i in range(44):
        a = i * tau / 44
        for z in (4.226, 6.824, 30.678):
            bolt(s, "steel", a, 1.832, z, 0.016, 0.013)
    for side in (-1, 1):
        a = side * pi / 2
        for z in (5.152, 6.247, 29.797):
            hatch(s, a - 0.27, z, 0.387, 0.455, 1.831, "ceramic-white")
        plate(s, "seam", a, 1.836, 17.421, 0.121, 25.119, 0.027, 0.007)
        plate(s, "ivory", a, 1.872, 17.422, 0.104, 25.119, 0.061, 0.018)
        for j in range(20):
            plate(s, "brushed-aluminium", a, 1.879, 5.389 + 1.248 * j, 0.146, 0.047, 0.077, 0.009)
    finish(s, "early-booster-skin", first)
    s = skin()
    for a in (0, pi):
        spacex(s, a, 1.849, 14.217, 2.172, True, "early-blue")
        flag(s, a, 1.843, 28.686, 1.746)
    finish(s, "early-booster-markings", first)
    s = skin()
    turn(
        s,
        "carbon-satin",
        [(1.69, 30.773), (1.842, 30.786), (1.844, 33.836), (1.831, 33.852), (1.742, 33.852)],
        184,
    )
    turn(s, "dark-cowl", [(1.742, 33.852), (1.704, 33.728), (1.705, 30.795), (1.69, 30.773)], 144)
    for z in (30.851, 30.991, 33.388, 33.77):
        band(s, "titanium", 1.847, z, 0.048, 160)
    for i in range(24):
        a = tau * i / 24
        plate(s, "engine-alloy", a, 1.695, 32.41, 0.033, 2.699, 0.023)
        for z in (30.931, 33.774):
            bolt(s, "steel", a, 1.847, z, 0.018, 0.014)
    finish(s, "dark-interstage", first)


def extensible(leg, tag, anchor, near, far, radius):
    # Model the two end poses, preserving tube diameters and pin locations.
    vec = Vector(near) - Vector(anchor)
    extended = Vector(far) - Vector(anchor)
    q = extended.to_track_quat("Z", "Y")
    hinge = node(tag, leg, anchor, landQuat=[q.x, q.z, -q.y, q.w])
    hinge.rotation_euler = vec.to_track_quat("Z", "Y").to_euler()
    reach = vec.length
    s = skin()
    drum(s, "engine-alloy", radius * 1.027, 0, reach * 0.19, 32, bevel=0.009)
    drum(s, "brushed-aluminium", radius, reach * 0.166, reach * 0.676, 32, bevel=0.011)
    for ratio in (0.084, 0.191, 0.604, 0.658):
        ring(s, "steel", radius, reach * ratio, radius * 0.13, 28, 7)
    finish(s, "leg-sleeve", hinge)
    s = skin()
    length = min(0.961 * reach, extended.length - 0.555 * reach)
    drum(s, "steel", radius * 0.623, -length, 0, 32, bevel=0.007)
    drum(s, "titanium", radius * 0.819, -0.146, -0.049, 28, bevel=0.005)
    ring(s, "rim", radius * 0.794, -0.109, radius * 0.104, 24, 6)
    finish(s, "moving-piston", hinge, (0, 0, reach), travel=extended.length - reach)


def footpad(leg, near, far, r):
    s = skin()
    drum(s, "carbon-satin", r, -0.14, -0.098, 44, bevel=0.011)
    drum(s, "titanium", r * 0.936, -0.102, -0.061, 44, bevel=0.009)
    drum(s, "engine-alloy", r * 0.536, -0.065, 0.018, 28, bevel=0.011)
    rod(s, "steel", (-r * 0.713, 0, 0), (r * 0.713, 0, 0), r * 0.228, 24)
    for i in range(8):
        a = i * pi / 4
        drum(s, "steel", 0.014, -0.071, -0.051, 6, radial(a, r * 0.783, 0))
    finish(s, "shoe", leg, near, landPos=[far[0], far[2], -far[1]])


def lower_gear(first):
    leg = node("booster-leg-1", first)
    near = (0, -2.297, 0.202)
    far = (0, -3.755, -0.36)
    footpad(leg, near, far, 0.314)
    s = skin()
    for sign in (-1, 1):
        x = 0.498 * sign
        plate(s, "engine-alloy", 0, 1.891, 2.26, 0.173, 0.401, 0.332, 0.026, x)
        rod(s, "steel", (x - 0.116, -2.044, 2.268), (x + 0.116, -2.044, 2.268), 0.087, 24)
        extensible(leg, "booster-fork", (x, -2.044, 2.268), near, far, 0.093)
    plate(s, "dark-cowl", 0, 1.981, 4.745, 0.342, 0.376, 0.324, 0.06)
    plate(s, "engine-alloy", 0, 2.154, 4.743, 0.246, 0.29, 0.119, 0.035)
    rod(s, "titanium", (-0.211, -2.149, 4.739), (0.211, -2.149, 4.739), 0.116, 24)
    finish(s, "booster-pivots", leg)
    extensible(leg, "booster-damper", (0, -2.166, 4.739), near, far, 0.101)
    for j in range(1, 4):
        linked(leg, first, "booster-leg-" + str(j + 1)).rotation_euler.z = j * pi / 2


def return_booster(root):
    first = node("return-booster", root, landPos=[-10.32, 0.5, 0.0])
    return_barrel(first)
    pitch = 1.041
    motors(
        first,
        "merlin-1c",
        [((i * pitch, j * pitch, 0), pi if j > 0 else 0) for i in (-1, 0, 1) for j in (-1, 0, 1)],
    )
    s = skin()

    # Rounded corners of the skirt are prominent as the grey flared base lands.
    def rim(z, flare, dr=0):
        row = []
        for j in range(152):
            a = j * tau / 152
            r = 1.837 + flare * (0.335 * sin(2 * a) ** 2 + 0.024) + dr
            row.append(radial(a, r, z))
        return row

    levels = [(0.891, 1), (0.995, 1), (2.387, 1), (2.602, 0.913), (3.577, 0.18), (3.766, 0.026), (4.146, 0)]
    loft(s, "dark-cowl", [rim(z, f) for z, f in levels])
    loft(s, "taper-felt", [rim(1.818, 1, -0.055), rim(0.891, 1, -0.055), rim(0.891, 1)], caps=False)
    loft(s, "engine-alloy", [rim(1.811, 1, -0.053), rim(1.89, 1, -0.053)], caps=True)
    for i in range(4):
        a = pi * i / 2 + pi / 4
        tube(s, "engine-alloy", [radial(a, 1.846 + 0.359 * f, z) for z, f in levels], 0.028)
        for sign in (-1, 1):
            tube(s, "titanium", [radial(a + 0.264 * sign, 1.846 + 0.274 * f, z) for z, f in levels], 0.014, 7)
    for z in (3.943, 4.063, 4.144):
        band(s, "brushed-aluminium", 1.842, z, 0.03, 176)
    for a in circle(0, tau, 36)[:-1]:
        bolt(s, "titanium", a, 1.842, 4.019, 0.019, 0.017)
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            p = (pitch * i, pitch * j, 0)
            ring(s, "steel", 0.431, 1.8, 0.026, 40, 8, p)
            drum(s, "titanium", 0.154, 1.70001, 1.82, 24, p)
    finish(s, "flared-base", first)
    lower_gear(first)
