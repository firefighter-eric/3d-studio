"""CRS-22. The first two iROSA wings stowed in a common carrier as seen from below."""

finishes.update(
    {
        "rolled-array": ("9a8990", 0.514, 0.472),
        "array-braid": ("ccbfc1", 0.368, 0.517),
        "restraint": ("dec080", 0.414, 0.393),
        "carrier-pad": ("49404a", 0.34, 0.498),
        "thermal-strap": ("f5ede3", 0.226, 0.48),
    }
)


def folded_half(parent):
    # Local Z follows the roll. A half-length metallic blanket sits between
    # a white hinge cover on one end and a scalloped clamp on the other.
    s = skin()
    drum(s, "rolled-array", 0.211, -0.843, 1.238, 92, bevel=0.016)
    for i in range(14):
        a = tau * i / 14
        band(s, "array-braid", 0.2117, 0.185, 2.04, 4, (a - 0.052, a + 0.052))
        if i % 2 == 0:
            band(s, "thermal-strap", 0.2126, 0.184, 2.038, 2, (a - 0.021, a + 0.021))
    for i in range(18):
        z = -0.793 + i * 0.1158
        band(s, "restraint", 0.22, z, 0.036, 72)
        for t in (-0.017, 0.017):
            ring(s, "brass", 0.219, z + t, 0.002, 64, 5)
        if i % 4 == 1:
            band(s, "carrier-pad", 0.217, z + 0.057, 0.044, 76)
            for n in range(5):
                a = n * tau / 5
                plate(s, "steel", a, 0.219, z + 0.056, 0.041, 0.052, 0.013, 0.003)
                bolt(s, "brass", a, 0.222, z + 0.056, 0.012, 0.014)
    for d in (-1, 1):
        z = 0.181 + d * 1.048
        drum(s, "titanium", 0.226, z - 0.032, z + 0.032, 80, bevel=0.007)
        drum(s, "steel", 0.11, z - 0.061, z + 0.061, 64, bevel=0.014)
        for i in range(24):
            a = tau * i / 24
            drum(s, "latch-alloy", 0.009, z - 0.042, z + 0.042, 8, radial(a, 0.187, 0))
            plate(s, "brushed-aluminium", a, 0.19, z, 0.042, 0.098, 0.053, 0.005)
    drum(s, "seal", 0.219, -1.378, -0.881, 80, bevel=0.016)
    for h in (-1.368, -0.941):
        ring(s, "latch-alloy", 0.207, h, 0.017, 72)
    for k in range(6):
        a = tau * k / 6
        band(s, "ceramic-white", 0.231, -1.16, 0.469, 22, (a - 0.513, a + 0.513))
        rod(s, "latch-alloy", radial(a, 0.234, -1.407), radial(a, 0.234, -1.031), 0.012)
        plate(s, "brass", a, 0.233, -1.092, 0.068, 0.101, 0.008)
        bolt(s, "titanium", a, 0.233, -1.092, 0.028, 0.014, n=14)
    drum(s, "ivory", 0.216, 1.255, 1.296, 80, bevel=0.012)
    for i in range(10):
        a = tau * i / 10
        rod(s, "engine-alloy", radial(a, 0.046, 1.298), radial(a, 0.178, 1.298), 0.011)
    return finish(s, "stowed-roll-1", parent, restraints=18)


def irosa(trunk):
    bay = node("irosa-carrier", trunk, arrays=2)
    for i in range(2):
        folded = node("array-" + str(i + 1), bay, (0, -0.246, 0.789 + 1.024 * i), i * pi, halves=2)
        for j in range(2):
            if not (i or j):
                master = folded_half(folded)
                part = master
            else:
                part = linked(master, folded, "stowed-roll-" + str(1 + i * 2 + j))
            part.location = (0, (j - 0.5) * 0.509, 0)
            part.rotation_euler.y = pi / 2
    s = skin()
    box(s, "brushed-aluminium", (0, 0, 2.247), (2.058, 1.968, 0.156), bevel=0.046)
    box(s, "thermal-strap", (0, 0, 2.153), (1.948, 1.914, 0.045), bevel=0.017)
    for t in (-1, 1):
        for y in (-0.754, 0.27):
            x = t * 0.743
            box(s, "steel", (x, y, 1.582), (0.072, 0.104, 1.169), bevel=0.013)
            box(s, "latch-alloy", (x, y, 1.033), (0.163, 0.135, 0.145), bevel=0.033)
            rod(s, "titanium", (x, y, 1.112), (t * 0.933, y, 2.142), 0.023)
            for z in (1.033, 2.056):
                box(s, "steel", (x, y, z), (0.17, 0.171, 0.071), bevel=0.017)
                for j in (-1, 1):
                    drum(s, "seal", 0.014, z - 0.049, z - 0.016, 8, (x + 0.063 * j, y, 0))
        for z in (1.068, 2.083):
            box(s, "ivory", (t * 0.722, -0.252, z), (0.979, 1.093, 0.044), bevel=0.009)
            box(s, "latch-alloy", (t * 0.722, -0.252, z + 0.035), (0.152, 1.116, 0.064), bevel=0.012)
            rod(s, "brushed-aluminium", (t * 0.763, 0.274, z), (t * 0.923, 0.797, 2.164), 0.023)
        for z in (1.068, 2.083):
            for y in (-0.5, 0.009):
                # Folded rolls make contact with paired elastomer carriers.
                box(s, "carrier-pad", (t * 0.722, y, z - 0.049), (0.177, 0.156, 0.078), bevel=0.021)
        for d in (-1, 1):
            rod(s, "titanium", (t * 0.904, d * 0.886, 2.247), (t * 1.176, d * 1.176, 2.454), 0.054, 14)
            a = t * (pi / 2 + d * pi / 4)
            plate(s, "brushed-aluminium", a, 1.606, 2.449, 0.221, 0.218, 0.109, 0.019)
    for y in (-0.876, 0.875):
        for x in circle(-0.918, 0.918, 13):
            box(s, "titanium", (x, y, 2.103), (0.085, 0.089, 0.134), bevel=0.013)
            drum(s, "brass", 0.022, 2.024, 2.068, 8, (x, y, 0))
    finish(s, "pair-cradle", bay)
    grapple = skin()
    y = 0.719
    drum(grapple, "ceramic-white", 0.132, 0.233, 2.141, 88, (0, y, 0), 0.018)
    for z in (0.331, 0.936, 1.915, 2.091):
        ring(grapple, "titanium", 0.134, z, 0.011, 72, 8, (0, y, 0))
    drum(grapple, "trunk-frame", 0.302, 0.203, 0.242, 96, (0, y, 0), 0.008)
    drum(grapple, "seal", 0.089, 0.156, 0.204, 68, (0, y, 0), 0.008)
    drum(grapple, "titanium", 0.019, 0.069, 0.172, 42, (0, y, 0))
    drum(grapple, "rim", 0.03, 0.047, 0.079, 36, (0, y, 0), 0.012)
    for i in range(3):
        a = tau * i / 3
        x, q, _ = radial(a, 0.203, 0)
        tube(
            grapple,
            "latch-alloy",
            [(x, y + q, 0.195), (x * 0.817, y + q * 0.817, 0.162), (x * 0.481, y + q * 0.481, 0.127)],
            [0.038, 0.046, 0.019],
            20,
        )
    for i in range(10):
        x, q, _ = radial(i * tau / 10, 0.224, 0)
        drum(grapple, "steel", 0.011, 0.194, 0.218, 10, (x, y + q, 0))
    box(grapple, "carbon", (-0.285, y, 0.187), (0.061, 0.442, 0.026), bevel=0.009)
    box(grapple, "ivory", (-0.285, y, 0.172), (0.009, 0.404, 0.012))
    ring(grapple, "ivory", 0.043, 0.164, 0.004, 48, 6, (-0.285, y, 0))
    finish(grapple, "flight-grapple", bay)


def blankets(trunk):
    s = skin()
    # White thermal blankets line the payload cavity. Retainers sit between
    # alternate bays and leave the dark service chases visible.
    for i in range(16):
        a = tau * (i + 0.5) / 16
        if i in (1, 7, 11):
            for j in range(6):
                q = a + (j - 2.5) * 0.036
                pipe(
                    s,
                    "latch-alloy",
                    [
                        radial(q, 1.696, 0.156),
                        radial(q, 1.704, 1.244),
                        radial(a + 0.154, 1.681, 1.723),
                        radial(a + 0.172, 1.689, 2.915),
                    ],
                    0.009,
                    8,
                )
            continue
        if i:
            part = linked(master, trunk, "liner-" + str(i + 1))
            part.rotation_euler.z = a
            continue
        liner = skin()
        for h in range(3):
            rows = []
            for k in range(25):
                z = 0.092 + h * 1.091 + 0.044 * k
                row = []
                for j in range(18):
                    u = (j - 8.5) / 8.5
                    r = (
                        1.665
                        + 0.004 * sin(j * 4.71 + k * 0.864)
                        + 0.008 * cos(j * 1.31 + k * 0.292)
                        + 0.022 * u**8
                    )
                    row.append(radial(u * 0.184, r, z))
                rows.append(row)
            loft(liner, "thermal-strap", rows[::-1], False)
            for d in (-1, 1):
                plate(liner, "ivory", d * 0.139, 1.666, 0.589 + 1.091 * h, 0.019, 1.023, 0.018)
        for k in range(6):
            bolt(liner, "brass", (k - 2.5) * 0.054, 1.689, 0.067, 0.021, 0.021, n=16)
        master = finish(liner, "liner-1", trunk, az=a)
    for i in range(20):
        a = pi / 2 + pi * i / 20
        band(s, "latch-alloy", 1.832, 1.807, 3.4, 2, (a - 0.0014, a + 0.0014))
    for z in (0.928, 1.784, 2.644):
        band(s, "steel", 1.832, z, 0.017 if z < 1.2 or z > 2 else 0.026, 140, (pi / 2, 3 * pi / 2))
    ring(s, "rust-seal", 1.788, 0.012, 0.012, 176, 10)
    finish(s, "crs-22-trunk-blankets", trunk)


def cargo_panels(capsule):
    s = skin()
    for a in (-pi / 2, pi / 2):
        for d in (-1, 1):
            for n in range(15):
                z = 3.966 + n * 0.05
                bolt(s, "ivory", a + d * 0.028, radius_at(D2_PROFILE, z) - 0.006, z, 0.012, 0.013, n=10)
        for z, w, h in [(4.056, 0.298, 0.173), (5.219, 0.163, 0.162), (6.207, 0.426, 0.273)]:
            capsule_lid(s, D2_PROFILE, a, z, w, h, min(0.135, h * 0.461), "ivory", "ceramic-white")
        for d in (-1, 1):
            for z in (5.438, 6.204):
                capsule_lid(s, D2_PROFILE, a + d * 0.571, z, 0.242, 0.117, 0.039, "ivory", "ceramic-white")
            for z in (4.494, 4.917):
                panel_line(
                    s,
                    "ivory",
                    a + d * 0.842,
                    [(x / 1.892, z + y) for x, y in round_loop(0.154, 0.392, 0.019)],
                    0.0029,
                    0.0037,
                )
    finish_capsule(s, "cargo-thermal-panels", capsule)


def crs_22(root):
    trunk = d2_trunk(root, False)
    blankets(trunk)
    irosa(trunk)
    capsule = node("dragon-capsule", root, resupply=True)
    d2_hull(capsule, False)
    d2_doors(capsule, False)
    cargo_panels(capsule)
    d2_markings(capsule, False)
    d2_docking(capsule)
