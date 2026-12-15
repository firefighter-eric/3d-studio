"""Osmo Action 6. Front elevation registration and overview drawing v1.0 p6.
The datum is the front shell surface. The removable glass reaches -6.1 mm.
"""


def lens():
    # One continuous machined collar, including the flutes on its circumference.
    center = (19.37, 0, 6.52)
    group('01 | Variable aperture and protector', center)
    disc('Barrel shoulder', (0, -.6, 0), 16.79, 1.48, m['black'], edge=.24, count=224)
    ring('Thread relief', (0, -1.45, 0), 17.36, 16.4, .48, m['rubber'])
    profile = [(16.6, 1.48), (17.6, 1.48), (17.69, 1.66), (17.78, 1.85),
               (17.78, 2.01), (17.78, 2.17), (17.78, 5.38), (17.78, 5.53),
               (17.78, 5.76), (17.75, 5.9), (17.57, 6.08), (16.64, 6.085),
               (16.47, 5.96), (16.42, 5.77), (16.42, 4.6), (16.52, 4.45)]
    def flutes(a, i):
        t = max(0, min(1, .5 + 1.3*cos(a*56)))
        return (.26 if i in (5, 6) else .1 if i in (4, 7) else 0) * t
    lathe('56 scallops', zero, profile, m['alloy'], count=56*14, mod=[[flutes(j*tau/784,i) for j in range(784)] for i in range(len(profile))])
    ring('Bright cut', (0, -6.052, 0), 17.55, 17.27, .09, m['edge'], count=240)
    ring('Black seal', (0, -5.76, 0), 16.53, 15.51, .4, m['gap'], count=224)
    ring('Warm edge', (0, -5.939, 0), 15.68, 15.53, .08,
           paint('Bronze filter edge', '988266', .23, .7), count=224)
    face = paint('Filter lettering bed', '383935', .26, .15, coat=.16)
    ring('Flat glass mask', (0, -5.69, 0), 15.58, 8.7, .46, face, count=224)
    ring('Light baffle', (0, -4.61, 0), 8.79, 8.46, 2.55, m['black'], count=176)
    for i in range(5):
        ring('Internal baffle', (0, -3.22-i*.29, 0), 8.55-i*.47, 8-i*.47, .33, m['iris'])
    # Convex AR meniscus and central pupil at a different depth create real parallax.
    ar = paint('Violet green coating', '1f3028', .165, .26, coat=.36)
    cap = [(8.6, 2.4), (8.6, 4.72)] + [(r, 5.46 - .009*r*r) for r in [8.55-i*.2 for i in range(33)]]
    cap += [(2.1, 5.4), (1.95, 5.16), (1.95, 4.14)]
    lathe('Aspheric front element', zero, cap, ar, count=224)
    disc('Entrance pupil', (0, -4.95, 0), 2.03, .48, m['iris'])
    ring('Aperture', (0, -5.225, 0), 1.87, 1.43, .11, m['alloy'])
    ring('Iris collar', (0, -5.26, 0), 1.29, 1.2, .08, m['edge'])
    disc('Inner element', (0, -5.14, 0), 1.15, 1.01, m['lens'], edge=.48)
    ring('Pupil AR rim', (0, -5.581, 0), .91, .83, .041, m['edge'], count=88)
    for txt, angle in [('F2.0 - 4.0', 90), ('FOV 155°', 208), ('1/1.1"', 330)]:
        arc_print(txt, (0, -5.943, 0), 13.84, angle, 3.35, 1.25, m['white'])
    end()


def model(variant):
    graphite = paint('Graphite weather seal', '494a4e', .55, .14, .64)
    group('02 | Chassis and perimeter seam')
    panel('Front housing', (0, 2.33, 0), 69.4, 44.65, 4.62, 4.66,
                    graphite, 2.18, steps=24, bevel=12, back_edge=.17)
    panel('IP gasket', (0, 4.64, 0), 69.15, 44.38, 4.51, .52, m['gap'], .09)
    core = panel('Midframe', (0, 14.82, 0), 69.39, 44.65, 4.61, 20.05,
                   m['body'], .26, steps=24, bevel=7)
    panel('Back gasket', (0, 24.93, 0), 69.19, 44.38, 4.55, .25, m['gap'], .04)
    panel('Rear radius', (0, 25.79, 0), 69.28, 44.52, 4.57, 1.58, m['body'], .72, steps=22)
    end()
    lens()
    group('03 | Dual OLED and colour temperature sensor')
    front = paint('1.46 inch viewfinder', 'ffffff', .24, .03, display='action-front', glow=.38)
    rear = paint('2.5 inch viewfinder', 'ffffff', .24, .03, display='action-back', glow=.38)
    panel('Front surround', (-15.45, -.01, 3.13), 30.82, 32.81, 2.51, .14, m['gap'], .05)
    panel('Front cover glass', (-15.45, -.09, 3.13), 30.45, 32.51, 2.35, .22, m['glass'], .1)
    face('342 x 342', (-15.45, -.226, 3.59), 26.22, 26.22, .95, front)
    panel('Rear reveal', (0, 26.56, 0), 65.42, 40.87, 3.21, .28, m['gap'], .07, B)
    panel('Rear cover glass', (0, 26.76, 0), 65.02, 40.49, 3.02, .46, m['glass'], .19, B)
    face('712 x 400', (0, 27.015, 0), 55.36, 31.1, 1.27, rear, B)
    lettering('ACTION', (-20.65, -.035, -17.13), 18.25, 3.74, m['black'], relief=.055)
    lettering('6', (27.16, -.038, -15.96), 5.05, 7.52, m['black'], bold=True, relief=.065)
    disc('Front mic', (-9.88, -.014, -16.96), .75, .06, m['gap'])
    ring('Mic lip', (-9.88, -.035, -16.96), .95, .73, .08, m['alloy'], count=56)
    panel('CCT window', (-4.35, -.046, -16.9), 8.41, 5.69, 1.77, .2, m['glass'], .095)
    panel('Diffuser', (-3.57, -.165, -16.9), 4.52, 3.05, .69, .079, m['white'], .03)
    end()
    group('04 | Shutter, pressure vent and microphone')
    s = (-18.87, 13.26, 22.32)
    disc('Shutter well', s, 7.84, .16, m['gap'], T, .05, 128)
    disc('Two stage shutter', (-18.87, 13.26, 22.54), 7.59, .52, m['rubber'], T, .21, 128)
    ring('Record inlay', (-18.87, 13.26, 22.803), 4.57, 3.96, .084, m['red'], T)
    for x, y in [(-8.78, 9.4), (13.03, 13.77)]:
        disc('Acoustic opening', (x, y, 22.326), .76, .056, m['gap'], T)
        ring('Water barrier', (x, y, 22.35), .95, .74, .07, m['alloy'], T, count=48)
    panel('Windscreen', (17.07, 14.06, 22.335), 8.88, 2.03, .94, .055, m['rubber'], .02, T)
    for i in range(16):
        disc('Mesh pore', (13.6+i*.46, 14.04, 22.375), .116, .035, m['gap'], T, 0, 12)
    end()
    group('05 | USB and quick switch')
    for z, h, n in [(9.6, 12.35, 'QS'), (-9.46, 15.89, 'USB-C')]:
        panel(n+' relief', (34.65, 14, z), 13.92, h+.45, 2.4, .26, m['gap'], .08, R)
        panel(n+' lid', (34.82, 14, z), 13.48, h, 2.22, .445, m['rubber'], .21, R)
    ring('Standby', (35.05, 14, 11.4), 1.99, 1.56, .04, m['gap'], R)
    panel('Icon notch', (35.08, 14, 13.03), 1.65, 1.75, .3, .035, m['rubber'], .01, R)
    panel('Icon bar', (35.1, 14, 12.72), .41, 2.63, .19, .032, m['gap'], .01, R)
    lettering('QS', (35.08, 14, 7.09), 5.4, 2.54, m['gap'], R, bold=True)
    panel('Port lock well', (35.05, 14, -8.67), 7.1, 7.49, 1.61, .19, m['gap'], .08, R)
    panel('Port release', (35.22, 14, -9.05), 6.38, 6.06, 1.32, .37, m['alloy'], .17, R)
    for i in range(4):
        panel('Grip flute', (35.41, 14, -10.1+i*.67), 4.72, .32, .15, .123, m['body'], .06, R, steps=5)
    end()
    group('06 | Battery hatch')
    panel('Battery seal', (-34.66, 14.66, 0), 18.96, 36.61, 2.96, .25, m['gap'], .09, L)
    panel('Battery door', (-34.77, 14.66, 0), 18.56, 36.31, 2.72, .35, graphite, .16, L)
    logo((-34.968, 14.66, 7.33), 8.33, m['white'], L)
    panel('Latch socket', (-34.95, 14.66, -7.15), 7.12, 8.17, 1.73, .23, m['gap'], .09, L)
    panel('Latch', (-35.11, 14.21, -7.15), 5.08, 7.07, 1.33, .44, m['alloy'], .2, L)
    for i in range(4):
        panel('Thumb grip', (-35.32, 13.22+i*.69, -7.15), .36, 5.54, .17, .147, m['body'], .07, L, steps=5)
    end()
    group('07 | Recessed quick release and speaker')
    panel('Dock seal', (0, 14.63, -22.34), 34.02, 17.99, 1.5, .22, m['gap'], .07, D)
    panel('Magnetic saddle', (0, 14.63, -22.394), 33.61, 17.61, 1.34, .32, m['alloy'], .13, D)
    panel('Isolation pad', (0, 14.63, -22.56), 26.3, 17.6, 1.09, .16, m['rubber'], .075, D)
    for sign in (-1, 1):
        x = sign * 18.97
        recess(core, panel('Dock cutter', (x, 14.63, -21.9), 4.13, 10.11, .66, 4.65,
                               m['gap'], .09, D, steps=6, bevel=2))
        panel('Dock cavity', (x, 14.63, -19.74), 4.12, 10.1, .61, .35, m['gap'], .08, D)
        panel('Dock lip', (sign*17.26, 14.63, -21.8), 1.16, 6.29, .3, .87, m['alloy'], .14, D)
    for j in range(4):
        y = 10.26 + j*2.67
        panel('Speaker slot', (25.14, y, -22.33), 3.32, 1.36, .67, .12, m['gap'], .05, D)
        for i in range(7):
            disc('Speaker gauze', (24.06+.36*i, y, -22.396), .106, .021, m['alloy'], D, 0, 12)
    panel('Bottom microphone seal', (-24.24, 14.63, -22.33), 6.27, 17.63, 1.26, .14, m['rubber'], .05, D)
    for y in (12.22, 17.37):
        disc('Microphone', (-24.24, y, -22.39), 1.64, .16, m['gap'], D)
    end()
