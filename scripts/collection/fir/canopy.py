"""Needle fans for the Nordmann fir. The small twigs fork to both sides,
with shorter raised needles on top and flatter, longer outer ranks.
"""


def leaf(s, base, ray, side, length, width, bend, hue, value):
    # A curved blade rolled about its own axis. The section of the master
    # includes two pale abaxial bands below a dark glossy upper surface.
    d = ray.normalized()
    w = side.normalized()
    n = d.cross(w).normalized()
    height = width * 0.218
    rows = []
    spans = (
        [
            (0, 0.39, 0.503),
            (0.176, 0.849, 0.812),
            (0.60, 1, 1),
            (0.91, 0.925, 1.085),
            (0.99, 0.527, 1.153),
            (1, 0.213, 1.19),
        ]
        if MASTER
        else [(0, 0.477, 0.608), (0.502, 1, 0.946), (0.928, 0.944, 1.077), (1, 0.377, 1.206)]
    )
    for u, k, b in spans:
        p = base + d * (length * u) + n * (bend * 4 * u * (1 - u))
        if MASTER:
            section = [
                (-1, 0, 1),
                (-0.847, -0.51, 1),
                (-0.693, -0.787, 2),
                (-0.326, -0.708, 2),
                (-0.161, -0.609, 1),
                (0.161, -0.609, 1),
                (0.326, -0.708, 2),
                (0.693, -0.787, 2),
                (0.847, -0.51, 1),
                (1, 0, 1),
                (0.644, 0.896, 0),
                (0, 0.429, 0),
                (-0.644, 0.896, 0),
            ]
            row = []
            for x, z, face_kind in section:
                row.append(tuple(p + k * (w * (x * width) + n * (z * height))))
                if face_kind == 2:
                    pigment(s, (0.354, 0.467, 0.294), value * b)
                elif face_kind == 1:
                    pigment(s, hue, value * b * 1.35)
                else:
                    pigment(s, hue, value * b * (0.712 if x == 0 else 1))
            rows.append(row)
        else:
            # Geometric bend remains visible from the side. Double-sided
            # material removes hidden edge faces at normal browser distances.
            rows.append([tuple(p + w * k * width), tuple(p - w * k * width)])
            pigment(s, hue, value * b)
            pigment(s, hue, value * b * 0.878)
    loft(s, "Needle", rows, closed=MASTER, caps=MASTER, smooth=True)


def shoot(s, p, vec, side, base_r, shade):
    axis = vec.normalized()
    length = vec.length
    left = UP.cross(axis).normalized()
    normal = axis.cross(left)
    rise = jitter(-0.019, 0.008)
    spread = jitter(-0.009, 0.009)

    def path(t):
        return p + vec * t + (rise * normal + spread * left) * 4 * t * (1 - t)

    tube(
        s,
        "Needle",
        [path(i / 6) for i in range(7)],
        [base_r * (1 - 0.68 * j / 6) for j in range(7)],
        7 if MASTER else 5,
    )
    for j in range(49 if MASTER else 35):
        pigment(s, (0.108, 0.06, 0.021), shade)
    # Small copper-coloured terminal buds, each on its own shoot.
    for j in range(3):
        tip = path(1)
        v = axis * 0.0062 if not j else axis * 0.0046 + left * ((2 * j - 3) * 0.0027)
        tube(
            s,
            "Needle",
            [tip - 0.003 * axis, tip + v * 0.27, tip + v * 0.841, tip + v],
            [0.0013, 0.0025, 0.00129, 0.00049],
            7 if MASTER else 4,
        )
        for q in range(28 if MASTER else 16):
            pigment(s, (0.211, 0.069, 0.024), shade * (0.66 + q * 0.019))
    count = max(31, round(length * jitter(744, 881)))
    green = jitter(0.86, 1.13) * shade
    old = vec.length > 0.16
    for j in range(count):
        t = 0.057 + 0.931 * (j + jitter(0, 0.75)) / count
        center = path(t)
        tangent = (path(t + 0.003) - path(t - 0.003)).normalized()
        left = UP.cross(tangent).normalized()
        normal = tangent.cross(left)
        # Three irregular files on each side, all pointing forward.
        sign = (-1) ** j
        rank = (j // 2) % 4
        angle = (-0.28, 0.593, 0.094, 1.175)[rank] + jitter(-0.211, 0.211) + side * sign * 0.097
        az = jitter(0.673, 1.387) * (1.0 - 0.573 * max(0, (t - 0.823) / 0.18))
        if rank == 3:
            az *= 0.807
        out = left * (sign * cos(angle)) + normal * sin(angle)
        ray = (tangent * cos(az) + out * sin(az)).normalized()
        roll = jitter(-0.249, 0.223) - sign * max(0, angle) * 0.53
        lateral = Quaternion(ray, roll) @ UP.cross(ray).normalized()
        l = jitter(0.0202, 0.0304) * (0.812 if rank == 3 else 1) * (1 - 0.28 * max(0, 0.32 - t) / 0.32)
        tint = jitter(0, 1)
        hue = (0.014 + tint * 0.019, 0.079 + tint * 0.059, 0.035 + tint * 0.009)
        value = jitter(0.651, 1.113) * green * (0.77 + 0.31 * t)
        if old:
            value *= 0.79
        leaf(
            s,
            center + out * base_r * (0.693 - 0.267 * t),
            ray,
            lateral,
            l,
            jitter(0.00104, 0.00136),
            jitter(-0.00241, 0.00155),
            hue,
            value,
        )
    return count, path


def fir_spray(variant):
    reset_seed(50217 + variant * 959)
    s = fir_skin()
    reach = (0.251, 0.203, 0.231, 0.205, 0.144, 0.117, 0.223, 0.195)[variant]
    count = (6, 5, 4, 6, 3, 2, 6, 5)[variant]
    axis = Vector((reach, jitter(-0.027, 0.024), jitter(0.003, 0.049)))
    n, path = shoot(s, ZERO, axis, 0, 0.00334, 0.91)
    for i in range(count):
        side = (-1) ** (i + variant)
        t = 0.132 + (0.538 * i) / count + jitter(-0.036, 0.036)
        angle = jitter(0.416, 0.974) * (1.17 - t * 0.398)
        growth = jitter(0.502, 0.838) * (1.28 - t)
        end = Vector((cos(angle), side * sin(angle), jitter(-0.161, 0.323)))
        # Connect to the curved woody centreline, before extending laterally.
        origin = path(t)
        n += shoot(s, origin, end * (reach * growth), side, 0.002553, jitter(0.843, 1.169))[0]
    key = "spray-" + str(variant + 1)
    prototype = fir_finish(s, key, None)
    prototype["leafCount"] = n
    prototype["end"] = list(axis)
    return prototype


# Crown and boughs. The radii follow the silhouette of a sheared mature
# fir, but with whorls, secondary growth and open spaces between branches.
#
def fir_radius(z):
    q = min(1, max(0, (z - 0.49) / 4.13))
    return 1.448 * (1 - q) ** 0.864


def fir_twigs(parent, s, a, tier, n, z, reach, primary):
    h = (z - 0.481) / 4.1
    base = fir_axis(z / 4.613)
    forward = heading(a)
    side = heading(a + pi / 2)
    downward = reach * jitter(0.052, 0.116) * (1.27 if not primary else 1)
    side_sweep = reach * jitter(-0.134, 0.132)
    end = 0.036 + 0.094 * h + jitter(-0.146, 0.062) * reach
    if tier == 0:
        downward *= 0.726
        end = max(-0.024, end)
    end = min(end, 4.423 - z)
    radius = min(0.032, reach * 0.018 + 0.0043)
    sprays = tree_state["sprays"]

    def spine(q):
        return (
            base
            + forward * reach * q
            + side * (side_sweep * q * q + 0.016 * sin(q * 6.3 + n))
            + UP * (end * q**1.618 - 4 * downward * q * (1 - q) + 0.018 * q * sin(q * 5.5 + n))
        )

    def cluster(p, axis, k, idx, twist):
        ob = place(
            sprays[idx],
            parent,
            p,
            align(axis, twist),
            (k, k * jitter(0.888, 1.197), k * jitter(0.863, 1.223)),
        )
        tree_state["needles"] += sprays[idx]["leafCount"]
        return ob

    # A curving, tapered woody spine with upward terminal shoots.
    pts = [spine(j / 10) for j in range(11)]
    tube(s, "Bark", pts, [radius * (1 - j * 0.087) for j in range(11)], 10 if MASTER else 7)
    if reach > 0.471:
        rod(s, "Cork", spine(0.067), spine(0.078), (radius * 1.096, radius * 1.011), 9)
    size = min(1.02, max(0.524, reach * 5.79))
    axis = (spine(1) - spine(0.909)).normalized() + UP * jitter(0.005, 0.266)
    idx = (4 + int(jitter(0, 2))) if reach < 0.304 else int(jitter(0, 4))
    tip_shoot = cluster(spine(1), axis, size * jitter(0.874, 1.134), idx, jitter(-0.55, 0.53))
    # Ornaments attach to the underside of a real woody fork.
    if reach > 0.14:
        at = tip_shoot.location + tip_shoot.rotation_quaternion @ (
            Vector(sprays[idx]["end"]) * tip_shoot.scale.x * jitter(0.814, 0.969)
        )
        tree_state["tips"].append((at, a, primary, tier, axis))
    pairs = max(0, round(reach / (0.162 if primary else 0.188)))
    for j in range(pairs):
        for d in (-1, 1):
            q = (j + jitter(0.359, 0.739)) / pairs
            t = 0.089 + 0.899 * q
            root = spine(t)
            branch = reach * jitter(0.085, 0.242) * (1 - q) ** 0.416
            turn = jitter(0.558, 1.26) - 0.168 * q
            direction = (
                forward * cos(turn) + side * (d * sin(turn)) + UP * jitter(-0.15, 0.256)
            ).normalized()
            tip = root + direction * branch + UP * jitter(-0.043, 0.027)
            k = size * jitter(0.885, 1.182)
            variants = (0, 1, 2, 3, 6, 7) if reach > 0.34 else (4, 5, 4, 7)
            idx = variants[int(jitter(0, len(variants)))]
            if branch > 0.028:
                tube(
                    s,
                    "Bark",
                    [root, root.lerp(tip, 0.49) - 0.177 * branch * UP, tip],
                    [radius * 0.456, 0.0049, 0.0023],
                    7 if MASTER else 5,
                )
            else:
                tip = root
            axis = direction + UP * jitter(0.014, 0.349)
            twig = cluster(tip, axis, k, idx, jitter(-0.636, 0.674))
            if q > 0.52 and reach > 0.347:
                at = tip + twig.rotation_quaternion @ (Vector(sprays[idx]["end"]) * k * 0.876)
                tree_state["tips"].append((at, a + d * turn * 0.227, False, tier, axis))
            if branch > 0.154:
                # A short upright fill shoot at the first fork.
                cluster(
                    root.lerp(tip, 0.49) - 0.177 * branch * UP,
                    direction + side * d * 0.39 + UP * 0.89,
                    k,
                    4 + (j % 2),
                    jitter(-1.4, 1.4),
                )
    if reach > 0.292:
        # A fresh terminal fan covers each exposed central spline.
        branch_tip = spine(0.811)
        cluster(
            branch_tip,
            forward + UP * jitter(0.139, 0.618),
            size,
            5 if reach < 0.411 else 4,
            jitter(-0.76, 0.74),
        )


def fir_crown(root):
    tree_state["sprays"] = [fir_spray(i) for i in range(8)]
    reset_seed(14647)
    count = 0
    for j in range(20):
        q = j / 19
        z = 0.672 + 3.67 * q + jitter(-0.032, 0.028)
        parent = node("whorl-%02d" % (j + 1), root)
        length = fir_radius(z)
        m = round(11.84 - 6.81 * q + jitter(-1, 1.074))
        a0 = j * 2.399963 + jitter(-0.31, 0.31)
        s = skin()
        for i in range(2 * m):
            primary = i % 2 == 0
            a = a0 + (i + jitter(-0.261, 0.261)) * pi / m
            h = z + jitter(-0.061, 0.059) + (0.0 if primary else 0.104)
            if h > 4.404:
                continue
            reach = length * (jitter(0.901, 1.014) if primary else jitter(0.703, 0.964))
            reach -= min(0.204, reach * 0.464)
            fir_twigs(parent, s, a, j, i, h, reach, primary)
            count += 1
        finish(s, "boughs-%02d" % (j + 1), parent)
    # Short fans at the base of the star sleeve obscure the cut leader.
    crown = node("leader-collar", root)
    for j in range(20):
        z = 4.207 + 0.014 * j
        direction = heading(2.399 * j) * 0.576 + UP * jitter(0.217, 0.684)
        size = 1.05 - j * 0.021
        idx = 5 if j % 3 else 4
        proto = tree_state["sprays"][idx]
        place(proto, crown, fir_axis(z / 4.613), align(direction, jitter(-1.147, 1.609)), (size, size, size))
        tree_state["needles"] += proto["leafCount"]
    root["whorls"] = 20
    root["limbs"] = count
    root["sprays"] = tree_state["nodes"]
    root["needles"] = tree_state["needles"]
    print("CROWN", count, tree_state["nodes"], tree_state["needles"], "needles")
