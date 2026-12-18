"""Shared first-stage engine installation for the nine-engine Falcon cores."""


def octaweb(parent):
    s = skin()
    drum(s, "ceramic-black", 1.79, 1.78, 1.9, 96)
    for r in (1.67, 1.72, 1.76):
        ring(s, "titanium", r, 1.51, 0.022, 96, 6)
    for i in range(8):
        a = (i + 0.5) * tau / 8
        for z in (1.38, 1.73):
            rod(s, "titanium", radial(a, 0.54, z), radial(a, 1.8, z), 0.044, 8)
        plate(s, "engine-alloy", a, 1.15, 1.55, 0.06, 0.32, 1.22)
        rod(s, "steel", radial(a, 0.61, 1.38), radial(a, 1.62, 1.72), 0.032)
        rod(s, "engine-alloy", radial(a, 0.52, 1.48), radial(a + pi / 4, 0.52, 1.48), 0.063)
    layout = [(origin, 0)] + [(radial(a, 1.197, 0), a) for a in circle(0, tau, 8)[:-1]]
    for loc, a in layout:
        ring(s, "steel", 0.399, 1.713, 0.043, 40, 8, loc)
        for j in range(8):
            x, y, z = radial(j * pi / 4, 0.332, 1.71)
            drum(s, "brass", 0.022, 1.675, 1.74, 6, (loc[0] + x, loc[1] + y, 0))
    for i in range(48):
        a = i * tau / 48
        plate(s, "carbon-satin", a, 1.809, 2.5, 0.045, 1.83, 0.068, 0.01)
        for z in (1.6, 3.23):
            bolt(s, "titanium", a, 1.841, z, 0.021, 0.009)
    finish(s, "octaweb", parent)
    motors(parent, "merlin-1d", layout)
