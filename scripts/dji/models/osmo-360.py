"""First-generation Osmo 360, touch side towards -Y. Dimensions in mm.

DJI's 61 x 36.3 x 81 envelope includes the two lens vertices and side
controls. The bare shell, lens axis and controls follow the store elevations.
The two sides of the central band turn under the camera to form the doors.
"""


def corner(u, v, exponent):
    scale = (abs(u)**exponent + abs(v)**exponent)**(-1/exponent)
    return u * scale, v * scale


def hull_row(y, inset, count=40):
    # Rounded shoulders have a long tangent at the top, unlike a circular fillet.
    r = 18.4 - inset
    row = []
    for j, (sx, sz) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
        for k in range(count+1):
            a = (j + k/count) * pi/2
            x, z = corner(cos(a), sin(a), 4)
            row.append((sx*11.46 + r*x, y, sz*22.1 + r*z))
    return row


def band(name, limit, mat, bevel=.09):
    edge = [(limit - bevel + bevel*s, bevel*(1-c)) for s, c in easing(5)]
    rows = [hull_row(y, d) for y, d in reversed(edge)]
    rows.extend(hull_row(-y, d) for y, d in edge)
    return sections(name, rows, mat)


def housing():
    group('Three piece housing')
    shell = band('Equipment band', 9.035, m['body'])
    caps = []
    for side in (-1, 1):
        levels = [(9.17, .24), (9.19, .15), (9.24, .09), (9.33, .08)]
        for j in range(1, 29):
            a = j*pi/56
            u, v = corner(cos(a), sin(a), 2.55)
            levels.append((9.33 + 3.07*v, .08 + 5.05*(1-u)))
        cap = sections('LCD surround' if side < 0 else 'Uninterrupted rear cover',
                       [hull_row(side*y, d) for y, d in levels], m['body'], reverse=side > 0)
        caps.append(cap)
        # A recessed strip between solid parts, including round the bottom corners.
        mesh('Perimeter gasket', hull_row(side*8.99, .21) + hull_row(side*9.24, .21),
             strips(2, 164), m['rubber'], flip=side > 0)
    end()
    return shell, caps[0], caps[1]


def aperture(shell, pt, axis, radius=.62, depth=1.04):
    """Drilled sound port with a fine mesh at the back, not a black decal."""
    group('Microphone', pt, frame(axis))
    recess(shell, disc('Mic bore', (0, 0, -.43), radius, 1.5, m['gap'], T, .08, 56))
    disc('Mic membrane', (0, 0, -depth), radius*1.03, .14, m['gap'], T, .03, 48)
    for i in range(-3, 4):
        length = 2*sqrt(radius**2 - (i*.14)**2)
        panel('Mesh warp', (i*.14, 0, -depth+.079), .038, length, .018, .03,
              m['alloy'], .008, T, steps=3, bevel=1)
    end()


def top_audio(shell):
    group('Top vents')
    for side in (-1, 1):
        aperture(shell, (side*17.55, 0, 40.45), T, .68)
        y = side*5.55
        recess(shell, panel('Vent opening', (0, y, 40.27), 16.8, 1.75, .6,
                            1.58, m['gap'], .13, T))
        panel('Dark underlay', (0, y, 39.61), 16.78, 1.74, .6, .24, m['gap'], .06, T)
        panel('Centre rib', (0, y, 40.32), 16.93, .44, .18, .32, m['body'], .09, T)
        for j in range(-18, 19):
            panel('Vent screen', (j*.43, y, 39.78), .08, 1.67, .035, .13,
                  m['alloy'], .024, T, steps=3, bevel=2)
    end()


def fisheye(front):
    group('Touch side optic' if front else 'Logo side optic', (0, 0, 21.14),
          Matrix.Rotation(0 if front else pi, 3, 'Z'))
    # The first-generation retaining ring is continuous. No scallops or mounted guard.
    panel('Index recess', (0, -12.39, -17.25), 3.42, 1.12, .22, .18, m['rubber'], .07)
    lathe('Lens foot', zero, [(16.32,11.68), (16.96,11.77), (17.16,12.18),
                              (17.17,12.45), (17.12,12.61), (16.98,12.73),
                              (16.48,12.78), (15.95,12.72), (15.95,11.68)],
          m['rubber'], count=256)
    lathe('Bright turned shoulder', zero, [(16.77,12.37), (17.01,12.51), (17.03,12.64),
                                          (16.96,12.72), (16.81,12.86), (16.66,12.91),
                                          (15.65,13.16), (15.56,13.14), (15.49,13.05),
                                          (15.51,12.53)], m['rim'], count=320)
    ring('Annular seam', (0,-12.88,0), 15.59, 14.99, .46, m['gap'], edge=.04, count=256)
    lathe('Fixed tapered bezel', zero, [(15.29,12.48), (15.33,13.02), (15.3,13.16),
                                       (15.21,13.26), (15.09,13.32), (14.44,13.48),
                                       (13.48,13.67), (13.04,13.72), (12.91,13.71),
                                       (12.81,13.65), (12.69,13.38), (12.72,12.18)],
          m['barrel'], count=320)
    ring('Glass seal', (0,-13.4,0), 12.93, 12.55, .56, m['iris'], edge=.06, count=256)
    optic('Fisheye dome', (0, -13.54, 0), 12.87, 4.61, m['ar'], count=384, steps=84)
    end()


def screen_edge(w, h, top_radius, bottom_radius, y, z, steps=22):
    # The two bottom corners of the membrane blend into the lower shoulder.
    top = outline(w, h, top_radius, steps)[:2*(steps+1)]
    bottom = outline(w, h, bottom_radius, steps)[2*(steps+1):]
    return [(x, y, v+z) for x, v in top+bottom]


def controls(front):
    group('Touch panel and two physical keys')
    def edge(d, t):
        return screen_edge(52.34-2*d, 39.68-2*d, 4.26-d, 6.91-d, -t, -18.12)

    recess(front, sections('Touch panel seat', [edge(0,10.39),edge(0,13.1)], m['gap']))
    sections('Recess seal', [edge(-.003,10.35),edge(-.003,12.17),edge(.04,12.28),
                             edge(.11,12.34),edge(.22,12.36)], m['gap'])
    membrane = sections('Dark key membrane', [edge(.15,11.21),edge(.15,12.28),
                        edge(.19,12.39),edge(.27,12.48),edge(.42,12.52)], m['keys'])
    glass = [(11.81,0), (12.4,0), (12.47,.03), (12.53,.09), (12.56,.16)]
    sections('Bonded black surround',
             [screen_edge(52.02-2*d,29.85-2*d,4.1-d,.29-d,-y,-13.38) for y,d in glass],
             m['display'])
    face('556 x 314 active area', (0,-12.58,-13.37), 44.22, 24.97, .47, m['picture'])
    z = -33.02
    ring('Shutter relief', (-12.17,-12.53,z), 2.55, 2.08, .12, m['rubber'], edge=.025)
    ring('Silver shutter annulus', (-12.17,-12.61,z), 2.49, 2.09, .084, m['print'], edge=.028)
    # Square outline with an open centre, not a solid button over the membrane.
    rows = [[(12.17+x,-d,z+v) for x,v in outline(w,w,r,10)] for w,r,d in
            [(4.29,.27,12.48),(4.29,.27,12.58),(4.24,.25,12.635),
             (4.17,.21,12.65),(3.57,.13,12.65),(3.46,.12,12.61),(3.46,.12,12.49)]]
    mesh('Function outline', sum(rows,[]), strips(len(rows),44,True), m['print'])
    recess(membrane, panel('Mic inlet', (0,-12.08,z), 1.28, 2.32, .635, 1.93, m['gap']))
    panel('Front mesh bed', (0,-11.31,z), 1.27, 2.3, .63, .19, m['gap'])
    for i in range(-3,4):
        panel('Audio mesh', (0,-11.46,z+i*.244), 1.17, .078, .038, .11, m['alloy'],
              .022, steps=4, bevel=2)
    end()


def rear_panel(back):
    group('One piece back and status light')
    # Two holes and a narrow pilot light on the flush back, no protector sockets.
    for z in (-.15,-33.61):
        aperture(back, (0,12.4,z), B)
    logo((0,12.422,-21.32), 12.05, m['print'], B)
    recess(back, panel('Pilot bore', (0,12.26,-28.72), 7.55, 1.16, .57, 1.28, m['gap'], .1, B))
    panel('Pilot gasket', (0,12.08,-28.72), 7.52, 1.14, .56, .59, m['gap'], .12, B)
    panel('Diffuser', (0,12.32,-28.72), 6.95, .72, .35, .19, m['pilot'], .08, B)
    end()


def power_and_speaker(shell):
    group('Quick switch and speaker')
    z = 6.5
    recess(shell, panel('Key pocket', (29.73,0,z), 12.3,12.44,2.94,2.09,m['gap'],.17,R))
    panel('Key surround', (29.27,0,z), 12.27,12.4,2.91,.94,m['gap'],.22,R)
    panel('Power membrane', (29.9,0,z), 11.83,11.93,2.64,1.12,m['keytop'],.52,R,
          steps=20,bevel=9)
    # Print the broken ring as a swept stroke. Keep the gap visible in close-up.
    rows = []
    for i in range(109):
        a = radians(123 + 294*i/108)
        rows.append([(30.477+.04*sin(t), (1.99+.224*cos(t))*cos(a),
                      z+(1.99+.224*cos(t))*sin(a)) for t in (tau*j/12 for j in range(12))])
    sections('Power icon', rows, m['rubber'], reverse=True)
    panel('Power stroke', (30.486,0,z+1.07), .48, 2.48, .23, .055, m['rubber'], .025,R)
    for i in (-1,0,1):
        slot = -8.59 + 2.72*i
        recess(shell, panel('Acoustic slot', (29,0,slot),3.71,1.19,.592,2.58,m['gap'],.1,R))
        panel('Black speaker mesh', (27.85,0,slot),3.69,1.17,.58,.24,m['gap'],.064,R)
        for j in range(-6,7):
            panel('Grille thread', (28.04,j*.24,slot), .061, 1.06,.029,.086,
                  m['alloy'], .023,R,steps=2,bevel=1)
    end()


def hatch(shell, side):
    battery = side < 0
    axis = (side,0,0)
    group('Battery door' if battery else 'USB-C door')
    top = .86 if battery else -17.22
    cast = band('Wraparound hatch', 8.99, m['body'])
    # The cut and the lid share the exact same radius as the main band.
    # Continue down onto the sole. Leave the recess open around each lid.
    def blank(tolerance):
        return panel('Hatch envelope', (side*(28.12+tolerance),0,(top-45-tolerance)*.5),
                     16.91-2*tolerance, top+45-tolerance, 1.54-tolerance,
                     9.32, m['gap'], .27, axis, steps=15)
    recess(shell, blank(0))
    recess(cast, blank(.158))
    cast.modifiers[-1].operation = 'INTERSECT'
    panel('Door return', (side*24.45,0,(top-38.8)/2),16.85,top+38.8,1.51,
          2.46,m['rubber'],.22,axis)
    z = -8.97 if battery else -27.54
    recess(cast, panel('Release inset', (side*29.61,0,z),10.91,7.74,1.86,2.92,m['gap'],.32,axis))
    panel('Latch pad', (side*28.71,0,z),10.86,7.71,1.82,1.33,m['keys'],.34,axis)
    panel('Latch runner', (side*29.38,-1.85,z),5.53,5.94,1.12,.47,m['gap'],.121,axis)
    # Each key has a positive diamond knurl which remains visible at grazing angles.
    c = (side*(29.97 if battery else 29.68),-2.42,z)
    panel('Thumb release', c, 3.64,5.28,.87,.81,m['rubber'],.28,axis,steps=16)
    group('Grip', c, frame(axis))
    diamonds=[]
    surfaces=[]
    for j in range(-6,7):
        for i in range(-3,4):
            u = (i+.5*(j%2))*.706
            v = j*.339
            if abs(u)>1.48 or abs(v)>2.12 or (abs(v)>1.89 and abs(u)>1.16):
                continue
            k = len(diamonds)
            for d, p in [(.366,.38),(.307,.423),(.131,.491),(.081,.522)]:
                diamonds.extend([(u+d,v,p),(u,v+d*.96,p),(u-d,v,p),(u,v-d*.96,p)])
            surfaces += [tuple(k+v for v in poly) for poly in strips(4,4)]
            surfaces.append(tuple(range(k+12,k+16)))
    mesh('Raised lozenges', diamonds, surfaces, m['keytop'], smooth=False)
    end()
    group('Release direction', (side*29.394,2.87,z), frame(axis))
    sign = 1 if not battery else -1
    mesh('Release triangle', [(-.63*sign,-.8,0),(.78*sign,0,0),(-.63*sign,.8,0)],
         [(0,1,2)], m['rubber'], False, flip=battery)
    end()
    # The USB-side ledge is on the curved shoulder. Follow its local normal.
    t = max(0, abs(z-5.21)-22.1)/18.4
    x = (1-t**4)**.25
    panel('Thumb stop', (side*(11.46+18.4*x),0,z-5.21),7.12,.82,.36,.52,
          m['keytop'],.19,(side*x**3,0,-t**3))
    end()


def quick_release(shell):
    group('Twin catches • 1/4-20 socket • four contacts')
    recess(shell, disc('Socket bore', (0,0,-38.24), 3.61, 7.6, m['gap'], D, .06, 96))
    jack((0,0,-40.44), D, 5.78, 3.98)
    for side in (-1,1):
        x = 18.34*side
        # The wedge is confined to the inboard half. The outboard part of
        # the opening stays clear all the way down to the latch floor.
        recess(shell, panel('Spring pocket', (x,0,-39.95), 7.73,11.44,.62,
                            3.55,m['gap'],.18,D,steps=10))
        panel('Pocket floor', (x,0,-38.45), 7.71,11.41,.6,.47,m['gap'],.15,D)
        panel('Inboard foot', (16.22*side,0,-39.11), 3.56,11.26,.49,1.53,m['alloy'],.12,D)
        rows = []
        for level,offset,w,h in [(-40.37,16.28,1.55,4.37),(-40.32,16.34,1.9,4.55),
                                  (-40.21,16.37,2.02,4.63),(-40.09,16.37,2.02,4.63),
                                  (-39.88,16.55,2.41,4.61),(-39.57,16.87,2.91,4.6),
                                  (-39.29,17.02,3.37,4.61),(-39.06,17.03,3.44,4.61)]:
            rows.append([(offset*side+u, v*(1-.106*u*side),level) for u,v in outline(w,h,.26,9)])
        sections('Sloped keeper', rows, m['rim'])
        for y in (-4.05,4.05):
            xx = 6*side
            recess(shell, disc('Contact socket', (xx,y,-40.4),1.04,1.63,m['gap'],D,.047,72))
            disc('Ceramic insulator', (xx,y,-40),1.03,.91,m['rubber'],D,.046,72)
            ring('Contact rim', (xx,y,-40.4),1.02,.768,.16,m['alloy'],D,.04,80)
            disc('Charging contact', (xx,y,-40.28),.751,.434,m['steel'],D,.074,96)
    end()


def model(variant):
    m.update(
        body=paint('Osmo 360 graphite','606063',.45,.22,.57),
        rim=paint('Fixed lens rim','615e5b',.32,.66,.19),
        barrel=paint('Smooth graphite collar','403c3b',.42,.41,.17),
        ar=paint('Main objective','ffffff',.265,.09,display='osmo-360-ar',coat=.038),
        keys=paint('Shutter mat','443f3d',.57,.068,.145),
        keytop=paint('Side control rubber','49494c',.56,.08,.31),
        display=paint('Flush cover glass','08090a',.23,.21,coat=.11),
        picture=paint('Paddle panorama','ffffff',.36,.05,display='osmo-360-view',glow=.33,coat=.06),
        print=paint('Silver key print','b0b0b3',.44,.37),
        pilot=paint('Flush green indicator','29d947',.26,.11,glow=.46),
    )
    shell,front,back = housing()
    fisheye(True)
    fisheye(False)
    controls(front)
    rear_panel(back)
    top_audio(shell)
    power_and_speaker(shell)
    hatch(shell,1)
    hatch(shell,-1)
    quick_release(shell)
    # Split the cut walls only after the live boolean stack is evaluated.
    # Otherwise normals along the holes bleed into the large curved panels.
    for obj in bench['scene'].objects:
        if obj.modifiers:
            # Use the cutter's dark material on internal walls. The web viewer
            # lights these small cavities from outside without contact shadows.
            obj.data.materials.append(m['gap'])
            for cut in obj.modifiers:
                if cut.type == 'BOOLEAN':
                    cut.material_mode = 'TRANSFER'
            edge = obj.modifiers.new(name='Isolate machined edges', type='EDGE_SPLIT')
            edge.split_angle = radians(31)
