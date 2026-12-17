"""Bevelled rectangular braces and external hardware for fixed test stands."""


def brace(s, key, p, q, width, depth, angle=0, b=0.018):
    # Project a transverse direction onto the member. This keeps the broad
    # face of a raked beam parallel to the other members in the same frame.
    start, end = Vector(p), Vector(q)
    axis = (end - start).normalized()
    hint = Vector((cos(angle), sin(angle), 0))
    u = hint - axis * axis.dot(hint)
    u = u.normalized() if u.length > 0.005 else axis.orthogonal().normalized()
    v = axis.cross(u)
    b = min(b, width * 0.32, depth * 0.32)
    shape = []
    for i in range(4):
        for a in circle(i * pi / 2, (i + 1) * pi / 2, 3):
            x = (1 if i in (0, 3) else -1) * (width / 2 - b) + b * cos(a)
            y = (1 if i in (0, 1) else -1) * (depth / 2 - b) + b * sin(a)
            shape.append(x * u + y * v)
    loft(
        s,
        key,
        [
            [tuple(c + delta * k) for delta in shape]
            for c, k in [(start, 0.943), (start + axis * b, 0.999), (end - axis * b, 0.999), (end, 0.943)]
        ],
        smooth=False,
        caps=True,
    )


def axle(s, a, r, z, w, size, key="steel", x=0):
    def span(key, t0, t1, rad, N=32):
        rod(s, key, radial(a, r, z, x + t0), radial(a, r, z, x + t1), rad, N)

    span(key, -w / 2, w / 2, size)
    for side in (-1, 1):
        edge = side * w / 2
        span("titanium", edge - side * 0.022, edge + side * 0.018, size * 1.134)
        span("rim", edge + side * 0.012, edge + side * 0.032, size * 0.806)
        span("steel", edge + side * 0.026, edge + side * 0.049, size * 0.461, 6)
        span("engine-alloy", edge + side * 0.046, edge + side * 0.053, size * 0.21, 12)


def sleeved(s, p, q, r, profile):
    start, end = Vector(p), Vector(q)
    for mat, u, v, k in profile:
        rod(s, mat, start.lerp(end, u), start.lerp(end, v), r * k, 32)
