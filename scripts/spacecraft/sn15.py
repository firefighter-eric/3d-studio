"""SN15 in its May 2021 landing stance, model metres from the ground."""


def flap_tiles(flap, forward):
    # These small coupons sit on the back of two flaps. Using the local hinge
    # frame here keeps them on the skin at both deflections in the gallery.
    s = skin()
    x, height, offset = (2.292, 2.16, 0.205) if forward else (2.165, 3.54, 0.262)
    box(s, "seal", (x, offset - 0.024, height), (0.932, 0.069, 0.875), 0, 0.013)
    pitch = 0.24
    rad = pitch / sqrt(3)
    for j in range(4):
        for i in range(3):
            u = x + (i - 1 + (-0.25 if j % 2 else 0.25)) * pitch
            v = height + (j - 1.5) * rad * 1.5
            rows = []
            for k, y in ((0.978, 0), (0.978, 0.043), (0.935, 0.054)):
                rows.append(
                    [
                        (u + rad * k * cos(t), offset + y, v - rad * k * sin(t))
                        for t in [(p + 0.5) * tau / 6 for p in range(6)]
                    ]
                )
            loft(s, "test-ceramic", rows, smooth=False)
            face(s, "test-carbon", list(range(len(s["v"]) - 6, len(s["v"]))))
    finish(s, ("fore" if forward else "aft") + "-tile-sample", flap, tileCount=12)


def terminal(parent):
    s = skin()
    a, z = pi - 0.665, 27.81
    plate(s, "titanium", a, 4.496, z, 0.732, 1.086, 0.072, 0.027)
    plate(s, "mill-steel", a, 4.527, z, 0.695, 1.036, 0.036, 0.015)
    for d in (-1, 1):
        for i in range(6):
            bolt(s, "bell-alloy", a, 4.539, z - 0.467 + 0.187 * i, 0.011, 0.018, d * 0.318, 8)
    # Pressed oval surround transitions to a circular radome.
    rows = []
    for w, h, r in (
        (0.326, 0.488, 4.532),
        (0.32, 0.481, 4.557),
        (0.318, 0.425, 4.589),
        (0.305, 0.336, 4.607),
        (0.301, 0.301, 4.612),
        (0.289, 0.289, 4.611),
        (0.288, 0.288, 4.597),
    ):
        rows.append([radial(a, r, z + h * sin(t), w * cos(t)) for t in [i * tau / 96 for i in range(96)]])
    loft(s, "white-weld", rows)
    bolt(s, "seal", a, 4.55, z, 0.289, 0.052, n=96)
    bolt(s, "thermal-pad", a, 4.6, z, 0.282, 0.014, n=96)
    band(s, "white-weld", 4.522, 7.483, 0.311, 196)
    for z1 in (24.91, 27.93):
        for k in range(114):
            b = k * tau / 114
            if abs(b - a) > 0.103 or z1 < 27:
                plate(s, "scarf-steel", b, 4.507, z1, 0.011, 0.58, 0.018)
        for d in (-1, 1):
            band(s, "weld", 4.52, z1 + 0.313 * d, 0.033, 192)
    finish(s, "starlink-antenna-and-stiffeners", parent)


def sn_fifteen(parent):
    skirt = 0.68
    ship = node("sn15-shell", parent, (0, 0, skirt))
    flapped_vehicle(ship, 50 - skirt, True)
    short_legs(parent, skirt)
    terminal(parent)
    for obj in list(ship.children):
        if obj["part"] in ("forward-flap-right", "rear-flap-right"):
            flap_tiles(obj, obj["part"] == "forward-flap-right")
    # The long row at the bottom and the shortened upper section follow
    # the April rollout photo. Counts are observer estimates, not flight data.
    pitch = 0.25
    step = 1.5 * pitch / sqrt(3)
    trial_tiles(parent, "sn15-lower-field", 0, 20.053 - 5 * step, [46, 47] * 5, pitch)
    trial_tiles(
        parent,
        "sn15-upper-field",
        -8 * pitch / 4.5,
        20.053 + 5.5 * step,
        [30, 31] * 4 + [30, 29, 30],
        pitch,
        continuous=True,
    )
    for tag, z in (("nose", 34.99), ("tank", 9.03), ("lip", 1.588)):
        trial_tiles(parent, "sn15-" + tag, 0, z, [3, 4, 3], lined=False)
    trial_tiles(parent, "sn15-single", 0, 4.395, [1])
