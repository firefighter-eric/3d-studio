"""First Direct to Cell satellites, January 2024. The nadir view in the SpaceX
text-message update determines the mounting side and the surface pattern.
Only the face envelope is dimensioned. Rows, fasteners and reverse are estimates.
"""

finishes.update(
    {
        "cell-foil": ("d0cacc", 0.78, 0.184),
        "cell-recess": ("49454c", 0.69, 0.351),
        "patch-carrier": ("29292f", 0.344, 0.415),
        "cell-gasket": ("302628", 0.33, 0.472),
        "sheath": ("b3b3b4", 0.34, 0.332),
        "connector": ("c6a574", 0.728, 0.351),
    }
)


def patch_rows(plate):
    # A single editable pair of staggered rows. The glTF instances share mesh data.
    bank = node("cellular-pairs", plate)
    s = skin()
    for row, count in enumerate((42, 41)):
        for k in range(count):
            at = ((k - (count - 1) * 0.5) * 0.06355, row * 0.0561, 0)
            drum(s, "cell-gasket", 0.0294, -0.0131, -0.0102, 24, at)
            turn(
                s,
                "cell-recess",
                [
                    (0.003, -0.0165),
                    (0.0039, -0.0165),
                    (0.0048, -0.017),
                    (0.0048, -0.0131),
                    (0.003, -0.0131),
                    (0.003, -0.0165),
                ],
                18,
                at,
            )
            drum(s, "patch-carrier", 0.0031, -0.0148, -0.013, 12, at)
            # Rolled edge and a shallow central dimple, split from the polished planar lip.
            turn(
                s,
                "cell-foil",
                [
                    (0.00455, -0.0167),
                    (0.0052, -0.0178),
                    (0.0059, -0.0181),
                    (0.0069, -0.0181),
                    (0.0241, -0.0181),
                    (0.0249, -0.0181),
                    (0.0265, -0.0178),
                    (0.0274, -0.0168),
                    (0.0277, -0.0132),
                    (0.0274, -0.0126),
                ],
                32,
                at,
            )
    pair = finish(s, "patch-stripe", bank, patches=83)
    for j in range(20):
        group = linked(pair, bank, "patch-stripe-" + str(j + 1)) if j else pair
        group.location.y = (2 * j - 19.5) * 0.0561


def cell_deck(plate):
    s = skin()
    clipped_pad(s, "black-rail", 0, 0, 0.001, 2.7, 2.3, 0.026, 0.023)
    clipped_pad(s, "shield-edge", 0, 0, -0.003, 2.696, 2.296, 0.008, 0.022)
    clipped_pad(s, "patch-carrier", 0, 0, -0.0105, 2.691, 2.294, 0.008, 0.019)
    finish(s, "cellular-deck", plate)
    s = skin()
    for d in (-1, 1):
        box(s, "black-screw", (0, 1.146 * d, 0.007), (2.644, 0.009, 0.016), bevel=0.003)
        box(s, "low-glint", (1.346 * d, 0, 0.007), (0.009, 2.253, 0.017), bevel=0.003)
        # Side catches visible on the pallet. A recess and hex drive keep the edge legible.
        for j in range(17):
            rod(
                s,
                "titanium",
                (d * 1.348, (j - 8) * 0.137, 0.006),
                (d * 1.35, (j - 8) * 0.137, 0.006),
                0.005,
                14,
            )
            rod(
                s,
                "black-rail",
                (d * 1.35, (j - 8) * 0.137, 0.006),
                (d * 1.3504, (j - 8) * 0.137, 0.006),
                0.0027,
                6,
            )
        for j in range(23):
            bolt(s, "black-screw", 0, d * 1.148 - 0.001, 0.006, 0.005, 0.005, (j - 11) * 0.116, 12)
    finish(s, "perimeter-fasteners", plate)
    # Repeated shallow cassettes, joined by pairs of protected rails.
    s = skin()
    clipped_pad(s, "mirror-hemming", 0, 0, 0.026, 0.636, 0.414, 0.009, 0.017)
    clipped_pad(s, "nadir-damper", 0, 0, 0.034, 0.61, 0.396, 0.002, 0.019)
    for d in (-1, 1):
        for j in range(6):
            x = (j - 2.5) * 0.114
            drum(s, "steel", 0.006, 0.0341, 0.0382, 14, (x, d * 0.186, 0))
            drum(s, "black-rail", 0.003, 0.038, 0.0387, 6, (x, d * 0.186, 0))
        for k in range(5):
            x = d * (0.082 + k * 0.046)
            box(s, "black-screw", (x, 0, 0.038), (0.012, 0.319, 0.006), bevel=0.002)
        box(s, "black-rail", (0, d * 0.148, 0.039), (0.085, 0.038, 0.01), bevel=0.003)
        box(s, "connector", (0, d * 0.163, 0.04), (0.064, 0.013, 0.005), bevel=0.002)
    master = finish(s, "rear-cassette", plate)
    for j in range(20):
        part = linked(master, plate, "rear-cassette-" + str(j + 1)) if j else master
        part.location = ((j % 4 - 1.5) * 0.658, (j // 4 - 2) * 0.443, 0)
    s = skin()
    for i in range(4):
        x = (i - 1.5) * 0.658
        for j in range(4):
            y = (j - 1.5) * 0.443
            for k in (-1, 1):
                u = x + k * 0.016
                pipe(
                    s,
                    "graphite",
                    [
                        (u, y - 0.071, 0.041),
                        (u, y - 0.047, 0.045),
                        (u, y + 0.045, 0.045),
                        (u, y + 0.069, 0.041),
                    ],
                    0.006,
                    10,
                )
    for j in range(5):
        x = (j - 2) * 0.658
        box(s, "black-screw", (x, 0, 0.036), (0.017, 2.24, 0.021), bevel=0.004)
        for d in (-1, 1):
            drum(s, "black-rail", 0.014, 0.046, 0.054, 24, (x, d * 1.096, 0), 0.002)
            drum(s, "steel", 0.011, 0.054, 0.058, 24, (x, d * 1.096, 0))
            drum(s, "cell-gasket", 0.015, 0.057, 0.05999, 32, (x, d * 1.096, 0), 0.001)
    finish(s, "rear-rails", plate)


def cellular_fittings(plate):
    # Double lugs above the forward wheel pods. The cable and both halves of
    # each small clevis stay on the removable panel during the inspection.
    for d in (-1, 1):
        s = skin()
        clipped_pad(s, "brushed-aluminium", 0, 0, 0.025, 0.159, 0.14, 0.012, 0.023)
        # The tongue reaches the annular foot centred at y = -2.196 m.
        clipped_pad(s, "brushed-aluminium", 0, -0.081, 0.025, 0.115, 0.124, 0.013, 0.025)
        # Piloting foot meets the hollow boss at z = .009 on the wheel assembly.
        drum(s, "titanium", 0.056, 0.036, 0.051, 40, (0, -0.102, 0), 0.003)
        turn(
            s,
            "brushed-aluminium",
            [(0.032, 0.05), (0.048, 0.05), (0.051, 0.054), (0.051, 0.05899), (0.034, 0.05899), (0.032, 0.05)],
            48,
            (0, -0.102, 0),
        )
        box(s, "graphite", (0, 0.065, 0.016), (0.144, 0.075, 0.028), bevel=0.008)
        rod(s, "steel", (-0.082, 0, 0), (0.082, 0, 0), 0.018, 40)
        for side in (-1, 1):
            x = 0.045 * side
            rod(s, "brushed-aluminium", (x - 0.014, 0, 0), (x + 0.014, 0, 0), 0.041, 40)
            box(s, "brushed-aluminium", (x, 0.029, 0.001), (0.028, 0.059, 0.079), bevel=0.007)
            rod(s, "titanium", (0.059 * side, 0, 0), (0.065 * side, 0, 0), 0.028, 36)
            rod(s, "black-screw", (0.077 * side, 0, 0), (0.085 * side, 0, 0), 0.014, 6)
            drum(s, "graphite", 0.012, -0.002, 0.032, 32, (x, -0.05, 0))
            drum(s, "steel", 0.009, -0.005, 0.003, 24, (x, -0.05, 0), 0.001)
            drum(s, "black-rail", 0.004, -0.0054, -0.005, 6, (x, -0.05, 0))
        rod(s, "titanium", (-0.025, 0, 0), (0.025, 0, 0), 0.032, 36)
        for j in range(6):
            rod(s, "steel", (-0.021 + j * 0.008, 0, 0), (-0.018 + j * 0.008, 0, 0), 0.034, 32)
        wire = [
            (-d * 0.094, 0.061, 0.012),
            (-d * 0.112, 0.011, 0.018),
            (-d * 0.105, -0.027, 0.021),
            (-d * 0.079, -0.071, 0.026),
            (-d * 0.068, -0.101, 0.015),
            (-d * 0.081, -0.112, 0.012),
            (-d * 0.093, -0.107, 0.009),
            (-d * 0.099, -0.081, 0.003),
            (-d * 0.089, -0.023, 0),
            (-d * 0.079, 0, 0),
        ]
        pipe(s, "sheath", wire, 0.0048, 12)
        bolt(s, "titanium", 0, -0.052, 0.012, 0.014, 0.03, -d * 0.094, 18)
        bolt(s, "connector", 0, -0.036, 0.012, 0.009, 0.012, -d * 0.094, 12)
        finish(s, "forward-clevis-" + str(d), plate, (0.487 * d, -1.194, 0.01))
        s = skin()
        for y in (-0.997, -0.494, 0.226, 0.767, 1.036):
            box(s, "graphite", (d * 1.355, y, 0.012), (0.034, 0.095, 0.024), bevel=0.005)
            box(s, "black-rail", (d * 1.366, y, 0.001), (0.03, 0.056, 0.012), bevel=0.003)
            for u in (-0.035, 0.035):
                drum(s, "black-screw", 0.006, -0.004, 0.001, 16, (d * 1.36, y + u, 0))
        finish(s, "edge-clamps-" + str(d), plate)


def panel_bridge(bus):
    # Two short articulated supports join the outboard aperture to the end
    # without the Hall thruster. No deployment trajectory is assumed here.
    g = node("mobile-bridge", bus)
    for d in (-1, 1):
        s = skin()
        x = d * 0.487
        for k in (-1, 1):
            # The two seats face in opposite directions. Keep both ends on
            # their own side of the mating plane during exploded inspection.
            y = 2.196 if k == -1 else 2.688
            face = 0.009 + 0.00001 * k
            section = [
                (0.04, 0),
                (0.058, 0),
                (0.062, 0.005),
                (0.062, 0.023),
                (0.054, 0.032),
                (0.04, 0.032),
                (0.04, 0),
            ]
            if k < 0:
                section.reverse()
            turn(s, "graphite", [(r, face + t * k) for r, t in section], 64, (x, y, 0))
            ring(s, "black-screw", 0.061, face + k * 0.01, 0.0028, 64, 8, (x, y, 0))
            pin = face + k * 0.066
            for side in (-1, 1):
                xx = x + side * 0.044
                rod(s, "bell-alloy", (xx, y, face + k * 0.018), (xx, y, pin), 0.012, 18)
                rod(s, "brushed-aluminium", (xx - 0.012, y, pin), (xx + 0.012, y, pin), 0.032, 36)
                rod(s, "graphite", (xx - 0.016, y, pin), (xx + 0.016, y, pin), 0.013, 6)
            rod(s, "titanium", (x - 0.062, y, pin), (x + 0.062, y, pin), 0.01, 24)
            rod(s, "black-screw", (x - 0.029, y, pin), (x + 0.029, y, pin), 0.022, 32)
            u = (x, y, pin)
            v = (x + 0.049 * d, 2.442, -0.038)
            for j in (-1, 1):
                a = (u[0] + j * 0.017, u[1], u[2])
                b = (v[0] + j * 0.017, v[1], v[2])
                for h in (-1, 1):
                    offset = Vector((0, 0, 0.011 * h))
                    rod(s, "titanium", Vector(a) + offset, Vector(b) + offset, 0.006, 9)
                for i in range(8):
                    off = Vector((0, 0, 0.011 * (-1) ** i))
                    rod(
                        s,
                        "black-screw",
                        Vector(a).lerp(Vector(b), i / 8) + off,
                        Vector(a).lerp(Vector(b), (i + 1) / 8) - off,
                        0.003,
                        8,
                    )
        rod(s, "brushed-aluminium", (v[0] - 0.034, v[1], v[2]), (v[0] + 0.034, v[1], v[2]), 0.032, 40)
        rod(s, "graphite", (v[0] - 0.038, v[1], v[2]), (v[0] + 0.038, v[1], v[2]), 0.012, 6)
        for k in (-1, 1):
            xx = x + k * 0.012
            pipe(
                s,
                "sheath" if k > 0 else "graphite",
                [
                    (xx, 2.208, -0.057),
                    (xx - 0.021 * d, 2.259, -0.064),
                    (xx + 0.007 * d, 2.391, -0.063),
                    (xx + 0.044 * d, 2.448, -0.060),
                    (xx + 0.028 * d, 2.585, 0.011),
                    (xx, 2.67, 0.072),
                ],
                0.005,
            )
        finish(s, "antenna-support", g)


def cellular_link(root):
    bus = broadband_bus(root, 5.135)
    panel_bridge(bus)
    plate = node("cellular-face", bus, (0, 3.984, -0.06), inspectionLift=1.72, stowedY=-0.90)
    cell_deck(plate)
    patch_rows(plate)
    cellular_fittings(plate)
