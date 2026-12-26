"""Two lines of self-propelled bogies under the Flight 16 transport stands.

Metres, +Y is along the road. Axle pitch and outside beam use a public
six-line modular trailer drawing. Wheel stations follow a common turning
centre in the inspection pose, preserving both tyre tracks on the ground.
"""

from math import atan2

finishes.update(
    {
        "mt-tread": ("27262a", 0.025, 0.808),
        "mt-sidewall": ("363538", 0.009, 0.754),
        "mt-cut": ("19191e", 0.065, 0.847),
        "mt-bead": ("434347", 0.042, 0.672),
        "mt-rim": ("a7a5a0", 0.72, 0.41),
        "mt-alloy": ("818386", 0.761, 0.362),
        "mt-joint": ("494951", 0.612, 0.416),
        "mt-lip": ("dbdbd1", 0.528, 0.304),
        "mt-flat": ("404149", 0.142, 0.474),
        "mt-ink": ("212229", 0.318, 0.437),
        "mt-white": ("deddd6", 0.282, 0.354),
        "mt-frame": ("b8b9b6", 0.301, 0.377),
        "mt-smoke": ("7f878a", 0.272, 0.426),
        "mt-dust": ("92877b", 0.328, 0.5),
        "mt-bound": ("31323c", 0.323, 0.425),
        "mt-metal": ("5f626a", 0.731, 0.361),
        "mt-recess": ("141317", 0.335, 0.539),
        "mt-tape": ("cfa03c", 0.27, 0.34),
        "mt-camera": ("284651", 0.47, 0.174),
        "mt-plug": ("425e77", 0.32, 0.306),
        "mt-hose": ("282931", 0.032, 0.688),
        "mt-stop": ("bf3d27", 0.19, 0.266),
        "mt-amber": ("ef8228", 0.102, 0.231),
        "mt-day": ("efedde", 0.09, 0.228),
        "mt-mill": ("c3b8a1", 0.497, 0.454),
        "mt-wire": ("797876", 0.753, 0.476),
    }
)
MT_DECK = 1.518
MT_CENTRE = 0.386
MT_PITCH = 1.4
MT_TRACK = 0.725
MT_TURN = 17.85


def mt_lamps():
    for key, power in (("mt-amber", 2.9), ("mt-day", 2.35), ("mt-stop", 0.74)):
        m = material(key)
        bsdf = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        bsdf.inputs["Emission Color"].default_value = m.diffuse_color
        bsdf.inputs["Emission Strength"].default_value = power


def mt_wheel():
    # Local Z is the spindle. The same outer dish faces away from the hub
    # on each side of the pendulum, so tread, valves and lug seats line up.
    s = skin()
    wall = [
        (0.219, 0.084),
        (0.235, 0.096),
        (0.249, 0.102),
        (0.267, 0.107),
        (0.295, 0.111),
        (0.334, 0.109),
        (0.352, 0.104),
        (0.368, 0.096),
        (0.38, 0.084),
    ]
    turn(s, "mt-sidewall", [(r, -z) for r, z in wall], 48)
    turn(s, "mt-sidewall", wall[::-1], 48)
    tread = [(0.38, -0.084), (0.384, -0.079), (0.386, -0.074)]
    for z in (-0.041, 0, 0.041):
        tread += [
            (0.386, z - 0.006),
            (0.381, z - 0.004),
            (0.374, z - 0.003),
            (0.374, z + 0.003),
            (0.381, z + 0.004),
            (0.386, z + 0.006),
        ]
    turn(s, "mt-tread", tread + [(0.386, 0.074), (0.384, 0.079), (0.38, 0.084)], 48)
    for z in (0.105, -0.105):
        ring(s, "mt-bead", 0.333, z, 0.0058, 48, 5)
    # Offset shoulder sipes and rubber mould lines.
    for i in range(32):
        a = tau * i / 32
        for side in (-1, 1):
            box(
                s,
                "mt-cut",
                radial(a + side * 0.033, 0.3844, 0.062 * side),
                (0.0045, 0.0035, 0.027),
                a + side * 0.033,
            )
    turn(
        s,
        "mt-rim",
        [
            (0.119, -0.136),
            (0.198, -0.134),
            (0.218, -0.109),
            (0.23, -0.092),
            (0.229, 0.091),
            (0.237, 0.099),
            (0.237, 0.108),
            (0.23, 0.114),
            (0.218, 0.111),
            (0.208, 0.085),
            (0.205, 0.062),
            (0.19, 0.038),
            (0.155, 0.033),
            (0.127, 0.044),
            (0.107, 0.043),
            (0.106, -0.019),
            (0.119, -0.136),
        ],
        48,
    )
    ring(s, "mt-lip", 0.23, 0.11, 0.0048, 48, 6)
    drum(s, "mt-joint", 0.119, -0.084, 0.052, 36, bevel=0.006)
    drum(s, "mt-metal", 0.082, 0.051, 0.089, 32, bevel=0.006)
    drum(s, "mt-alloy", 0.064, 0.087, 0.1, 32, bevel=0.005)
    drum(s, "mt-joint", 0.039, 0.099, 0.112, 8, bevel=0.003)
    for i in range(10):
        a = i * tau / 10
        drum(s, "mt-recess", 0.023, 0.019, 0.039, 14, radial(a, 0.166, 0))
        drum(s, "mt-metal", 0.017, 0.039, 0.054, 10, radial(a + 0.314, 0.104, 0))
        drum(s, "mt-lip", 0.013, 0.054, 0.071, 6, radial(a + 0.314, 0.104, 0))
    rod(s, "mt-joint", (0.195, 0, 0.044), (0.177, 0, 0.096), 0.006)
    return s


def mt_bogie(fenders=False):
    s = skin()
    # Slew ring, kingpin barrel, two cheeks and an inclined jack.
    for key, r, low, high in (
        ("mt-joint", 0.329, 0.973, 1.012),
        ("mt-metal", 0.285, 0.908, 0.976),
        ("mt-white", 0.32, 0.869, 0.914),
        ("mt-frame", 0.224, 0.731, 0.873),
    ):
        drum(s, key, r, low, high, 28, bevel=0.008)
    for j in range(16):
        drum(s, "mt-alloy", 0.015, 0.848, 0.873, 6, radial(j * pi / 8, 0.289, 0))
    for side in (-1, 1):
        x = side * 0.087
        sb_line(s, "mt-white", (x, -0.266, 0.8), (x, 0.071, 0.431), 0.058, 0.164)
        sb_line(s, "mt-frame", (x, 0.287, 0.754), (x, -0.185, 0.797), 0.067, 0.136)
        rod(s, "mt-metal", (x, 0.033, 0.472), (x, 0.257, 0.789), 0.068, 14)
        rod(s, "mt-lip", (x, 0.004, 0.426), (x, 0.119, 0.578), 0.046, 14)
    for y, z in ((-0.232, 0.772), (0.259, 0.764), (0, MT_CENTRE)):
        rod(s, "mt-joint", (-0.141, y, z), (0.141, y, z), 0.073, 16)
        rod(s, "mt-alloy", (-0.15, y, z), (0.15, y, z), 0.053, 8)
    rod(s, "mt-metal", (-0.229, 0, MT_CENTRE), (0.229, 0, MT_CENTRE), 0.132, 24)
    for i in (-1, 1):
        pipe(
            s,
            "mt-hose",
            [
                (i * 0.013, 0.117, 0.483),
                (i * 0.046, 0.351, 0.578),
                (i * 0.054, 0.379, 0.786),
                (i * 0.051, 0.26, 0.861),
            ],
            0.012,
            8,
        )
    if fenders:
        # A curved, double-lipped mudguard follows each steering yoke.
        for k in (-1, 1):
            for dy, dz in ((-0.227, 0.731), (0.227, 0.731)):
                sb_line(
                    s, "mt-frame", (0.093 * k, dy * 0.71, 0.922), (0.312 * k, dy, dz + 0.026), 0.047, 0.051
                )
            rows = []
            for a in circle(-1.36, 1.36, 24):
                section = [
                    (0.126, 0.418),
                    (0.126, 0.435),
                    (0.371, 0.435),
                    (0.39, 0.423),
                    (0.39, 0.397),
                    (0.376, 0.397),
                    (0.369, 0.418),
                ]
                row = [(k * x, r * sin(a), MT_CENTRE + r * cos(a)) for x, r in section]
                rows.append(row if k > 0 else row[::-1])
            loft(s, "mt-white", rows, smooth=True, caps=True)
    return s


def mt_station(dark=False):
    paint = "mt-ink" if dark else "mt-white"
    s = skin()
    box(s, "mt-joint", (0, 0, 1.201), (1.14, 1.399, 0.364))
    box(s, "mt-frame", (0, 0, 1.086), (2.276, 1.374, 0.146), bevel=0.023)
    box(s, paint, (0, 0, 1.459), (2.427, 1.396, 0.118), bevel=0.012)
    for q in (-1, 1):
        a = q * pi / 2
        plate(s, "mt-smoke", a, 0.795, 1.271, 1.332, 0.266, 0.507)
        plate(s, "mt-white", a, 1.149, 1.279, 0.866, 0.322, 0.12, 0.01)
        plate(s, "mt-bound", a, 1.214, 1.291, 0.514, 0.167, 0.014, 0.005)
        plate(s, "mt-frame", a, 1.224, 1.297, 0.44, 0.142, 0.012)
        plate(s, "mt-recess", a, 1.234, 1.318, 0.147, 0.044, 0.011, 0.004)
        for j in (-1, 1):
            plate(s, "mt-frame", a, 1.119, 1.262, 0.088, 0.301, 0.176, 0.008, 0.596 * j)
            plate(s, "mt-hose", a, 1.153, 1.262, 0.081, 0.331, 0.067, 0.008, 0.481 * j)
            plate(s, "mt-flat", a, 1.163, 1.477, 0.23, 0.083, 0.086, 0.012, 0.514 * j)
            plate(s, "mt-tape", a, 1.216, 1.476, 0.184, 0.057, 0.009, 0, 0.523 * j)
            bolt(s, "mt-metal", a, 1.191, 1.342, 0.046, 0.032, 0.33 * j, 14)
            bolt(s, "mt-amber", a, 1.218, 1.342, 0.037, 0.01, 0.33 * j, 16)
        for i in range(4):
            bolt(s, "mt-metal", a, 1.179, 1.074, 0.016, 0.024, -0.45 + i * 0.3)
        for j in range(6):
            p = radial(a, 0.78, 1.517, j * 0.164 - 0.41)
            box(s, "mt-rim", p, (0.091, 0.022, 0.002), a + 0.652)
    return s


def mt_power():
    # End pod with hinged doors, radiator fins, filler caps, tow pin,
    # hydraulic service loops, corner markers and exhaust shield.
    s = skin()
    box(s, "mt-flat", (0, -1.541, 1.249), (2.303, 3.052, 1.011), bevel=0.072)
    for d in (-1, 1):
        x = 1.126 * d
        box(s, "mt-ink", (x, -1.689, 0.866), (0.146, 2.822, 0.205), bevel=0.021)
        box(s, "mt-frame", (x, -1.629, 0.947), (0.153, 2.849, 0.041))
        for i in range(3):
            y = -0.646 - i * 0.894
            box(s, "mt-ink", (x, y, 1.343), (0.075, 0.879, 0.733), bevel=0.025)
            box(s, "mt-bound", (x * 1.022, y, 1.343), (0.061, 0.828, 0.679), bevel=0.017)
            for j in (-1, 1):
                box(
                    s,
                    "mt-alloy",
                    (x * 1.052, y - 0.361, 1.317 + 0.21 * j),
                    (0.022, 0.039, 0.113),
                    bevel=0.007,
                )
            if i == 1:
                box(s, "mt-joint", (x * 1.055, y + 0.254, 1.457), (0.018, 0.161, 0.091))
                box(s, "mt-recess", (x * 1.064, y + 0.254, 1.465), (0.011, 0.133, 0.045))
            else:
                for k in range(9):
                    box(s, "mt-ink", (x * 1.055, y, 1.113 + k * 0.056), (0.021, 0.643, 0.036))
        for j in range(3):
            box(
                s,
                "mt-tape" if j != 1 else "mt-white",
                (x * 1.071, -2.978 + 0.224 * j, 0.845),
                (0.012, 0.21, 0.068),
            )
        for j in (-1, 1):
            y = -1.546 + 1.349 * j
            drum(s, "mt-joint", 0.101, 1.649, 1.828, 12, (0.938 * d, y, 0))
            drum(s, "mt-amber", 0.075, 1.823, 1.957, 16, (0.938 * d, y, 0), bevel=0.021)
        rod(s, "mt-metal", (0.651 * d, -0.231, 1.024), (0.651 * d, 0.145, 1.187), 0.097, 12)
        for k in range(4):
            x0 = (0.308 + 0.119 * k) * d
            line = [(x0, -0.27, 1.72), (x0, -0.234, 1.926), (x0, 0.186, 1.813), (x0, 0.279, 1.496)]
            pipe(s, "mt-hose", line, 0.032, 10)
            drum(s, "mt-metal", 0.056, 1.518, 1.587, 8, (x0, 0.278, 0))
        drum(s, "mt-metal", 0.144, 1.733, 1.814, 24, (0.707 * d, -1.829, 0), bevel=0.016)
        drum(s, "mt-smoke", 0.08, 1.805, 1.846, 12, (0.707 * d, -1.829, 0))
        rod(s, "mt-joint", (0.966 * d, -3.022, 1.237), (0.966 * d, -3.157, 1.237), 0.119, 24)
        rod(s, "mt-day", (0.966 * d, -3.159, 1.237), (0.966 * d, -3.177, 1.237), 0.092, 24)
        box(s, "mt-stop", (0.954 * d, -3.067, 1.478), (0.203, 0.071, 0.094), bevel=0.016)
    box(s, "mt-recess", (0, -3.068, 1.289), (1.587, 0.092, 0.713), bevel=0.03)
    for j in range(31):
        box(s, "mt-joint", ((j - 15) * 0.05, -3.119, 1.289), (0.018, 0.053, 0.664))
    for j in range(5):
        box(s, "mt-metal", (0, -3.15, 1.029 + j * 0.13), (1.582, 0.037, 0.023))
    box(s, "mt-ink", (0, -3.118, 0.87), (2.395, 0.266, 0.163), bevel=0.029)
    for j in (-1, 1):
        box(s, "mt-metal", (j * 0.089, -3.226, 0.862), (0.057, 0.261, 0.195), bevel=0.019)
    rod(s, "mt-dust", (-0.164, -3.285, 0.862), (0.164, -3.285, 0.862), 0.042, 12)
    box(s, "mt-ink", (0, -1.357, 1.768), (1.035, 1.855, 0.072), bevel=0.021)
    for y in (-0.961, -1.849):
        for r in (0.133, 0.234, 0.299, 0.353, 0.41):
            ring(s, "mt-metal", r, 1.817, 0.009, 36, 6, (0, y, 0))
        for j in range(9):
            a = j * tau / 9
            x1, y1, z1 = radial(a, 0.213, 1.799)
            box(s, "mt-joint", (x1, y + y1, z1), (0.115, 0.318, 0.029), a + 0.397)
            rod(s, "mt-alloy", (0, y, 1.82), (0.423 * sin(a), y - 0.423 * cos(a), 1.82), 0.008, 6)
        drum(s, "mt-joint", 0.099, 1.784, 1.836, 24, (0, y, 0))
    return s


def mt_end():
    s = skin()
    box(s, "mt-white", (0, -0.038, 1.274), (2.398, 0.103, 0.451), bevel=0.017)
    box(s, "mt-metal", (0, -0.107, 1.219), (0.681, 0.073, 0.294))
    for d in (-1, 1):
        box(s, "mt-frame", (0.224 * d, -0.181, 1.237), (0.078, 0.225, 0.248), bevel=0.019)
        for j in range(3):
            x = (0.652 + j * 0.156) * d
            rod(s, "mt-flat", (x, -0.037, 1.316), (x, -0.128, 1.316), 0.068, 16)
            rod(s, ("mt-stop", "mt-amber", "mt-day")[j], (x, -0.128, 1.316), (x, -0.141, 1.316), 0.053, 20)
            box(s, "mt-stop" if j != 1 else "mt-white", (x, -0.098, 1.128), (0.151, 0.027, 0.074))
        pipe(
            s,
            "mt-flat",
            [
                (0.381 * d, -0.076, 1.141),
                (0.43 * d, -0.224, 0.934),
                (0.617 * d, -0.236, 0.83),
                (0.803 * d, -0.134, 1.117),
            ],
            0.019,
        )
    rod(s, "mt-joint", (-0.32, -0.212, 1.237), (0.32, -0.212, 1.237), 0.045, 18)
    return s


def mt_carrier(root, half_track, axles=12, rear_power=False):
    mt_lamps()
    chassis = node(
        "mt-spmt",
        root,
        modules=6 if axles == 16 else 4,
        axlesPerLane=axles,
        halfTrack=half_track,
        deck=MT_DECK,
        turnRadius=MT_TURN,
    )
    # Link only leaves to shared mesh data. Steering and spinning remain
    # independent at every station, including the inner tyres.
    shared = {}
    masters = {
        "deck": mt_station(dark=rear_power),
        "power": mt_power(),
        "tail": mt_end(),
        "bogie": mt_bogie(fenders=rear_power),
        "wheel": mt_wheel(),
    }

    def mount(piece, title, p, at=origin, az=0, **opts):
        if piece in shared:
            return node(title, p, at, az, data=shared[piece], **opts)
        first = finish(masters[piece], title, p, at, az, **opts)
        shared[piece] = first.data
        return first

    for k in (-1, 1):
        tag = "L" if k < 0 else "R"
        rail = node("mt-line-" + tag, chassis, (k * half_track, 0, 0))
        length = MT_PITCH * axles
        end = length / 2 if rear_power else -length / 2
        mount("power", "mt-ppu-" + tag, rail, (0, end, 0), pi if rear_power else 0)
        mount("tail", "mt-tail-" + tag, rail, (0, -end, 0), 0 if rear_power else pi)
        for j in range(axles):
            y = (j - (axles - 1) / 2) * MT_PITCH
            label = tag + f"-{j + 1:02d}"
            mount("deck", "mt-deck-" + label, rail, (0, y, 0))
            for track in (-1, 1):
                x = MT_TRACK * track
                pivot = label + ("-A" if track < 0 else "-B")
                yaw = -atan2(y, MT_TURN - k * half_track - x)
                bogie = node("mt-steer-" + pivot, rail, (x, y, 0), inspectionTurn=[0, yaw, 0])
                mount("bogie", "mt-yoke-" + pivot, bogie)
                for side in (-1, 1):
                    tyre = mount(
                        "wheel",
                        "mt-wheel-" + pivot + ("-l" if side < 0 else "-r"),
                        bogie,
                        (0.251 * side, 0, MT_CENTRE),
                    )
                    tyre.rotation_euler.y = pi / 2 * side
    return chassis
