"""Lift spreader during the July 2024 transfer. The crane lines above the upper eyes are excluded."""

finishes.update(
    {
        "tt16-lift": ("30393d", 0.733, 0.415),
        "tt16-dull": ("484c4f", 0.65, 0.453),
        "tt16-lip": ("7b7b74", 0.71, 0.381),
        "tt16-rope": ("343538", 0.58, 0.458),
        "tt16-shackle": ("a3a096", 0.756, 0.288),
        "tt16-spot": ("706354", 0.738, 0.383),
        "tt16-flash": ("d1ccbf", 0.757, 0.426),
        "tt16-load": ("97948c", 0.803, 0.285),
        "tt16-marker": ("b23b25", 0.105, 0.364),
    }
)


def tt16_eye(s, r, h, w, key, x=0.0):
    # Slotted shackle eye, circular bore, and a flat toe welded onto the rim.
    def outline(u, style):
        pts = []
        for t in circle(0, tau, 64)[:-1]:
            y, z = cos(t), sin(t)
            if style > 0:
                if z < 0:
                    k = max(abs(y), abs(z))
                    y = y / k
                    z = z / k
                y, z = y * style, z * style
            else:
                y, z = 0.48 * y, 0.48 * z
            pts.append((x + u * w, -r + w * y, h + w * z))
        return pts

    loft(
        s,
        key,
        [
            outline(u, k)
            for u, k in (
                (-0.24, -1),
                (-0.24, 0.925),
                (-0.21, 1),
                (0.21, 1),
                (0.24, 0.925),
                (0.24, -1),
                (-0.24, -1),
            )
        ],
    )


def tt16_spreader(tank, rig):
    phase = -35 * pi / 180
    lugs = node("tt16-lugs", tank)
    arms = node("tt16-arms", rig)
    s = skin()
    box(s, "tt16-lip", (0, -4.411, 16.487), (0.472, 0.318, 0.068), bevel=0.012)
    tt16_eye(s, 4.411, 16.631, 0.121, "tt16-shackle")
    for d in (-1, 1):
        for x in (-0.164, 0.164):
            drum(s, "tt16-spot", 0.032, 16.507, 16.53, 16, (x, -4.411 + d * 0.107, 0))
            drum(s, "tt16-shackle", 0.022, 16.519, 16.553, 6, (x, -4.411 + d * 0.107, 0))
    lug = finish(s, "tt16-eye-1", lugs, az=phase)
    s = skin()
    # Deep I-section beams radiating out from a common boss.
    for z in (18.532, 19.031):
        box(s, "tt16-lift", (0, -2.204, z), (0.324, 4.451, 0.041), bevel=0.007)
    box(s, "tt16-dull", (0, -2.207, 18.781), (0.039, 4.42, 0.472), bevel=0.006)
    for r in (0.559, 1.7, 2.905, 3.761, 4.34):
        box(s, "tt16-lift", (0, -r, 18.784), (0.293, 0.034, 0.463), bevel=0.005)
        for d in (-1, 1):
            for z in (18.57, 18.988):
                rod(s, "tt16-lip", (d * 0.091, -r - 0.019, z), (d * 0.091, -r - 0.039, z), 0.014, 6)
    tt16_eye(s, 3.725, 19.3, 0.246, "tt16-lift")
    for d in (-1, 1):
        brace(s, "tt16-lift", (0.093 * d, -3.713, 19.253), (0.091 * d, -4.238, 19.041), 0.052, 0.057, b=0.008)
        box(s, "tt16-dull", (0.062 * d, -4.397, 18.752), (0.043, 0.143, 0.464), bevel=0.008)
    # Resting feet, diagonal gussets and shear pin at each short strop.
    box(s, "tt16-lift", (0, -3.234, 17.583), (0.119, 0.123, 1.84), bevel=0.009)
    box(s, "tt16-dull", (0, -3.234, 16.642), (0.241, 0.252, 0.04), bevel=0.008)
    brace(s, "tt16-lift", (0, -3.231, 17.587), (0, -2.324, 18.516), 0.096, 0.102, b=0.012)
    axle(s, 0, 4.409, 18.688, 0.367, 0.038, "tt16-shackle")
    axle(s, 0, 4.411, 16.631, 0.262, 0.05, "tt16-dull")
    for d in (-1, 1):
        pipe(
            s,
            "tt16-lift",
            [
                (d * 0.067, -4.411, 16.63),
                (d * 0.075, -4.411, 16.766),
                (0.041 * d, -4.411, 16.798),
                (0, -4.411, 16.798),
            ],
            0.023,
            16,
        )
    # Multiple strands remain visible when inspecting the hooks.
    for j in range(6):
        points = []
        for t in circle(0, 1, 96):
            a = tau * (j / 6 + t * 6)
            points.append((0.019 * cos(a), -4.409 + 0.019 * sin(a), 16.78 + t * 1.901))
        tube(s, "tt16-rope", points, 0.011, 8)
    for h in (16.784, 18.411):
        drum(s, "tt16-lip", 0.042, h, h + 0.157, 32, (0, -4.409, 0), 0.005)
        for j in range(4):
            ring(s, "tt16-shackle", 0.039, h + 0.022 + 0.036 * j, 0.006, 24, 6, (0, -4.409, 0))
    for d in (-1, 1):
        brace(
            s, "tt16-shackle", (d * 0.048, -3.812, 18.665), (d * 0.084, -3.812, 18.081), 0.03, 0.039, b=0.004
        )
    axle(s, 0, 3.812, 18.665, 0.146, 0.028, "tt16-lip")
    axle(s, 0, 3.812, 18.076, 0.211, 0.028, "tt16-lip")
    part = finish(s, "tt16-arm-1", arms, az=phase)
    for i in (1, 2):
        a = phase + i * tau / 3
        linked(lug, lugs, "tt16-eye-" + str(i + 1)).rotation_euler.z = a
        linked(part, arms, "tt16-arm-" + str(i + 1)).rotation_euler.z = a
    s = skin()
    drum(s, "tt16-lift", 0.48, 18.444, 19.113, 48, bevel=0.036)
    ring(s, "tt16-lip", 0.428, 19.112, 0.014, 48)
    for j in range(12):
        drum(s, "tt16-dull", 0.038, 19.098, 19.152, 6, radial(tau * j / 12, 0.361, 0))
    finish(s, "tt16-yoke-hub", rig)
