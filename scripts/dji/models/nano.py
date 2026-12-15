"""Osmo Nano in monitor-facing configuration. Millimetres from the dock sole.
The crown and catch tongues are partially inside the camera's magnetic shoe.
"""


def camera():
    shell = paint('Smoked Nano PC', '535255', .4, .19, .18, coat=.16)
    window = paint('Translucent insert', '474549', .38, .17, .11, coat=.16)
    mark = paint('Under glass', '48474a', .37, .16)
    group('Camera | smoked sleeve', (0, 0, 54.18))
    panel('Rear tub', (0, 3.98, 0), 57.30, 28.37, 7.25, 13.34, m['body'], 5.1,
          steps=26, bevel=14, back_edge=5.5)
    panel('Shell parting', (0, 1.87, 0), 57.31, 28.39, 7.24, .19, m['black'], .071, steps=24)
    panel('Translucent lens side', (0, -4.49, 0), 57.3, 28.4, 7.28, 12.54, shell, 4.21,
          steps=28, bevel=14, back_edge=.09)
    panel('Vertical branding window', (-10.3, -10.752, 0), 20.4, 10.07, 2.38, .055, window, .024)
    logo((-10.2, -10.816, 0), 12.48, m['white'], roll=-90)
    disc('Forward microphone', (-15.44, -10.8, 0), .61, .068, m['gap'], count=56)
    for x in (-22.93, -.23):
        for z in (-8.71, 8.71):
            ring('Visible boss', (x, -10.77, z), 1.22, .89, .06, mark, count=48)
            disc('Fastener', (x, -10.791, z), .59, .039, window, count=42)
    panel('Light pipe bevel', (-23.26, -10.71, 0), 4.91, 7.26, 2.43, .29, window, .12)
    panel('Tint around LED', (-23.26, -10.866, 0), 3.71, 5.96, 1.8, .06, m['body'], .027)
    panel('Ready LED', (-23.26, -10.92, 0), 1.16, 3.52, .56, .088, paint('Green signal', '04be54', .37, glow=.36), .04)
    disc('Camera key socket', (-10.84, -.81, 14.18), 5.19, .19, m['gap'], T, .065, 96)
    disc('Camera key shoulder', (-10.84, -.81, 14.35), 5.06, .29, m['alloy'], T, .13, 112)
    disc('Camera key', (-10.84, -.81, 14.62), 4.21, .41, m['rubber'], T, .19, 112)
    ring('Record mark', (-10.84, -.81, 14.829), 2.43, 2.16, .043, m['red'], T, count=96)
    for j in range(-2, 3):
        panel('Buzzer aperture', (28.642, -.65, j*1.44), 4.7-.3*abs(j), .73, .35, .063,
              m['gap'], .026, R, steps=8)
    disc('Ambient microphone', (28.646, 3.65, 0), .49, .072, m['gap'], R)
    panel('Camera rear magnet', (-.1, 10.56, 0), 43.53, 16.28, 4.07, .22, window, .1, B, steps=16)
    lettering('OSMO', (4.59, 10.697, 0), 9.81, 2.4, m['grey'], B)
    lettering('NANO', (-5.25, 10.697, 0), 8.42, 2.4, m['grey'], B)
    end()


def optic():
    group('Camera | lens and knurled cover', (14.7, -10.71, 54.47))
    disc('Lens mount', (0, -.68, 0), 13.8, 2.15, m['black'], edge=.19, count=192)
    ring('Water seal', (0, -1.62, 0), 14.13, 13.11, .38, m['rubber'], count=192)
    profile = [(13.18, 1.67), (13.96, 1.67), (14.2, 1.86), (14.22, 2.12), (14.22, 2.33),
               (14.22, 5.88), (14.22, 6.08), (14.17, 6.23), (13.89, 6.5), (13.69, 6.57),
               (13.04, 6.57), (12.81, 6.4), (12.78, 6.09), (12.78, 2.03)]
    teeth = [.17 * (.5+.5*cos(tau*j/10))**1.5 for j in range(540)]
    lathe('Grip grooves', zero, profile, m['alloy'], count=540,
          mod=[teeth if i in (4,5) else [0]*540 for i in range(len(profile))])
    ring('Shaved rim', (0, -6.57, 0), 13.66, 13.42, .14, m['edge'], count=208)
    ring('Protective gasket', (0, -6.17, 0), 13.02, 11.66, .48, m['gap'], count=208)
    ring('Damped glass surround', (0, -6.04, 0), 11.91, 8.03, .57,
         paint('Nano front glass', '222224', .25, .13, coat=.28), count=208)
    ring('Edge boss', (0, -5.44, 0), 8.11, 7.61, 1.66, m['black'], count=180)
    ar = paint('Balsam coating', '202a20', .152, .24, coat=.3)
    prof = [(7.66, 2.1), (7.66, 4.55)]
    prof += [(r, 5.91-r*r*.0194) for r in [7.61 - i*.156 for i in range(36)]]
    prof += [(2.09, 5.81), (1.94, 5.65), (1.94, 2.4)]
    lathe('First optical group', zero, prof, ar, count=228)
    disc('Pupil', (0, -5.05, 0), 2.08, .9, m['iris'], count=96)
    for j in range(3):
        ring('Field stop', (0, -5.49-j*.05, 0), 1.85-j*.22, 1.67-j*.22, .12, m['alloy'], count=96)
    disc('Inner lens', (0, -5.26, 0), 1.27, 1.45, m['lens'], edge=.67, count=104)
    ring('Pupil rim', (0, -5.97, 0), .71, .64, .036, m['edge'], count=80)
    ring('Lens retainer', (0, -5.645, 0), 1.955, 1.17, .46, m['iris'], count=104)
    for i in range(3):
        ring('Annular reflection', (0, -5.879, 0), 1.91-i*.17, 1.86-i*.17, .039, m['edge'], count=80)
    end()


def dock():
    group('Vision Dock | shoulder and contact shoe')
    housing = paint('Dock graphite', '424145', .46, .13, .27)
    tub = panel('Lower tub', (0, 1.95, 18.76), 57.13, 37.52, 6.29, 18.12, housing, 3.56,
          steps=23, bevel=12, back_edge=3.42)
    panel('Front and rear split', (0, -5.98, 18.76), 57.02, 37.39, 6.25, .34, m['gap'], .11, steps=22)
    panel('Screen enclosure', (0, -8.37, 18.76), 57.1, 37.48, 6.25, 4.97, housing, 2.38,
          steps=23, bevel=13, back_edge=.11)
    # The raised top flows continuously from the corners to the two hooks.
    crown = [(32.1,57.12,20.59,4.7),(33.12,56.8,20.24,4.52),(34.75,55.77,19.9,4.13),
             (35.64,54.26,19.57,4.02),(36.51,52.12,18.99,3.88),(37.48,49.6,18.81,3.71),
             (38.27,48.74,18.48,3.56),(39.11,48.2,18.3,3.3),(39.63,47.91,18.17,3.27)]
    sections('Raised dock shoulder', [[(x,y,z) for x,y in outline(w,d,r,19)] for z,w,d,r in crown],housing)
    panel('Isolation strip', (0, 0, 39.81), 47.58, 18.13, 3.06, .45, m['black'], .18, T)
    panel('Spring contacts', (0, 0, 40.06), 14.42, 8.72, 2.8, .52, m['rubber'], .18, T)
    for i in range(6):
        for j in (-1,1):
            disc('Spring pin', (i*1.89-4.725, j*1.14, 40.28), .53, .58, m['gold'], T, .17, 34)
    for sign in (-1,1):
        panel('Locking tongue', (sign*18.9, 0, 40.93), 3.1, 8.8, .82, 2.54, m['alloy'], .26, T)
        panel('Release housing', (sign*27.92, .12, 33.14), 11.45, 5.1, 1.74, 1.56, m['gap'], .18, (sign,0,0))
        panel('Spring release', (sign*28.96, .12, 33.14), 9.72, 4.05, 1.57, 1.13, m['alloy'], .48, (sign,0,0))
        for j in range(7):
            panel('Knurl', (sign*29.515, 0, 32.01+.37*j), 6.83, .17, .08, .05, m['body'], .023, (sign,0,0), steps=4)
    end()
    group('Vision Dock | OLED and hardware')
    panel('Glass reveal', (0,-10.825,19.16), 52.91,34.18,4.38,.25,m['gap'],.12,steps=24)
    panel('Vision Dock cover glass', (0,-11.04,19.16),52.33,33.64,4.08,.47,m['glass'],.225,steps=24)
    oled = paint('Vision Dock OLED', 'ffffff', .225, .07, display='landscape', glow=.51)
    face('Touchscreen', (0,-11.29,19.16),43.87,24.69,.59,oled)
    disc('Dock key reveal', (-28.45, -.01, 15.19), 6.24,.44,m['gap'],L,.18,120)
    disc('Dock key bezel', (-28.73, -.01, 15.19), 5.97,.47,m['alloy'],L,.22,120)
    disc('Dock key', (-28.98, -.01, 15.19), 4.76,.61,m['rubber'],L,.28,120)
    ring('Dock shutter mark', (-29.29, -.01, 15.19), 2.61,2.29,.049,m['red'],L,count=96)
    panel('I/O seal', (28.52, 0, 16.01), 14.93,24.04,2.31,.22,m['gap'],.09,R)
    panel('Port door', (28.61, 0, 16.01), 14.56,23.66,2.13,.29,housing,.135,R)
    panel('Hinge', (28.69, .1, 26.88), 11.28,1.79,.71,.49,m['body'],.2,R)
    panel('Lift lip', (28.75, .1, 5.73), 7.61,.94,.45,.17,m['black'],.075,R)
    panel('Rear pad', (0,10.97,18.76), 49.7,30.06,3.31,.26,m['rubber'],.12,B,steps=18)
    disc('Pressure balance hole', (-20.34,11.11,7.46), .87,.074,m['gap'],B)
    ring('Barometer lip', (-20.34,11.14,7.46), .91,.72,.07,m['alloy'],B,count=60)
    # The underside is one planar mould face. Keep its normal independent
    # of the outer radius when the slot booleans triangulate the n-gon.
    for poly in tub.data.polygons:
        if poly.normal.z < -.99999:
            poly.use_smooth = False
    for i in range(-2, 3):
        x = i * 1.84
        length = 6.62 - abs(i)*.66
        recess(tub, panel('Grille tool', (x, .06, .32), .88, length, .43, 1.31,
                          m['gap'], .08, D, steps=6, bevel=2))
        panel('Speaker backing', (x, .06, .91), .87, length, .43, .21, m['gap'], .056, D)
        for j in range(-5, 6):
            disc('Speaker mesh', (x, j*.395, .802), .105, .03, m['body'], D, 0, 12)
    end()


def model(variant):
    camera()
    optic()
    dock()
