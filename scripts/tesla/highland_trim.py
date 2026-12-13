"""Photon covers, stepped lamp optics, charge flap and blade returns."""
from math import sin, cos, pi
from functools import lru_cache
from mathutils import Vector
from trim import Trim
from surface import curve, fade, mix, steps


def spokes(st, point, rim, w, sign):
    out = (sign,0,0)
    wheel_point = point
    def point(r,d,a):
        # The cover overlaps the underlying 18 inch rim but not the tyre bead.
        return wheel_point(r*(1+.122*fade((r-43)/170)*(1-fade((r-225)/32))),d,a)
    samples = st.spec.get('surfaceSamples',1)
    for i in range(7):
        theta = (i+.306)*2*pi/7
        # Broad moulded faces with bevels on both edges and a deep vent wall.
        rings = [(42,.12,-4),(58,.67,-2),(90,.97,0),(156,1,2),(201,1,1),(216,1,-1),(224,.98,-5)]
        for mat,path in [('Satin',[(-.294,-5),(-.285,0),(-.252,.2),(.01,-1.5),(.223,-2),(.25,0),(.27,-6)]),
                         ('Graphite',[(-.33,-29),(-.32,-10),(-.294,-5)]),
                         ('Obsidian',[(.27,-6),(.29,-12),(.305,-34)])]:
            st.patch(mat,[[point(r,w+h+d,theta+a*f) for a,d in path] for r,f,h in rings],out)
        st.patch('Graphite',[[point(r,w+d,theta+a) for a in steps(.235,.62,6)]
                             for r,d in [(222,-6),(210,-11),(201,-21),(191,-39)]],out)
        st.patch('Steel',[[point(r,w+d,theta+a*f) for a in [-.301,-.287]]
                          for r,f,d in rings],out)
        st.patch('Obsidian',[[point(r,w+d,theta+a) for a in steps(-.39,.51,6)]
                              for r,d in [(42,-7),(48,-9),(68,-30)]],out)
        # Rounded inner corners of the inset vent, then a return into the barrel.
        vent = [(53,.016,-4),(72,.067,-1),(112,.115,1),(186,.14,2),
                (203,.135,1),(211,.103,0),(214,.068,-2),(215,.003,-3)]
        # Light-catching inner rim on the trailing wall of each vent.
        st.patch('Steel',[[point(r,w+d-5,theta+.437-width+a)
                           for a in (.016,.045)] for r,width,d in vent],out)
        for edge in (-1,1):
            st.patch('Obsidian', [[point(r,w+d+depth,theta+.437+edge*(width+lip))
                                   for lip,depth in [(-.01,-24),(0,0),(.013,1),(.028,-1),(.06,-5)]]
                                   for r,width,d in vent],out)
            st.stroke('Graphite',[point(r,w+d,theta+.437+edge*width)
                                  for r,width,d in vent],1.8,5)
    # Circular perimeter trim, centred T and the recess around the hub cap.
    for mat,profile in [('Graphite',[(222,-4),(224,-1),(226,-2),(227,-7)]),
                        ('Obsidian',[(25,2),(30,1),(34,0),(43,-6)]),
                        ('Steel',[(1,5),(21,5),(26,4),(28,2)])]:
        st.patch(mat,[[point(r,w+d,a) for a in steps(0,2*pi,112)] for r,d in profile],out)
    def badge(u,v):
        x,y,z=point(0,w+6,0)
        return (x,y+u*sign,z+v)
    for k in (-1,1):
        st.stroke('Obsidian',[badge(k*u,v) for u,v in [(0,10),(7,10),(14,8)]],1,5)
        st.patch('Obsidian',[[badge(k*u,v) for v in (lo,hi)]
                        for u,lo,hi in [(0,-15,4),(2,-4,7),(4,4,7),(13,3,5)]],out)
    # Machined rings on the rotor, vent drillings and a fixed brake caliper.
    for r in (108,130,148):
        st.stroke('Steel',[point(r,w-40,a) for a in steps(0,2*pi,72*samples)],1.15,5)
    for a in steps(0,2*pi,36)[:-1]:
        for r in [118,139]:
            st.patch('Obsidian',[[point(r+dr,w-39,a+da) for da in (-.014,.014)]
                                  for dr in (-1.8,1.8)],out)
    st.patch('Graphite',[[point(r,w+d,a) for r,d in [(84,-38),(95,-33),(155,-32),(166,-36)]]
                          for a in steps(-.41,.38,12)],out)
    # Raised sidewall size, built from short curved relief strokes.
    glyphs = {
        '2': [[(0,8),(1,10),(5,10),(6,8),(6,7),(0,1),(0,0),(6,0)]],
        '3': [[(0,10),(5,10),(6,8),(6,6),(4,5),(2,5)],[(4,5),(6,4),(6,1),(5,0),(0,0)]],
        '4': [[(5,0),(5,10),(0,4),(0,3),(6,3)]],
        '5': [[(6,10),(0,10),(0,6),(5,6),(6,5),(6,1),(5,0),(0,0)]],
        'R': [[(0,0),(0,10),(5,10),(6,9),(6,6),(5,5),(0,5)],[(3,5),(6,0)]],
        '1': [[(1,8),(3,10),(3,0)],[(0,0),(6,0)]],
        '8': [[(1,5),(0,6),(0,9),(1,10),(5,10),(6,9),(6,6),(5,5),(1,5),(0,4),
               (0,1),(1,0),(5,0),(6,1),(6,4),(5,5)]],
        '/': [[(1,0),(5,10)]],
    }
    for i,c in enumerate('235/45 R18'):
        for path in glyphs.get(c,[]):
            st.stroke('Rubber',[point(278+1.28*y,w+.15,1.02+sign*((4-i)*.046-x*.0046))
                                for x,y in path],.79,6)
    # Radial serrations and signed grooves over the outer shoulder.
    for i in range(92):
        theta = 2*pi*i/92
        # Slanted lateral tread cuts meet the outermost circumferential channel.
        for side in (-1,1):
            st.patch('Rubber',[[point(r,side*(w+d),theta+a+shift) for a,r in
                       [(-.012,333.2),(-.008,334.15),(.008,334.15),(.012,333.2)]]
                       for d,shift in [(-25,0),(-33,-.006),(-42,-.023),(-46,-.026)]],(0,cos(theta),sin(theta)),False)
        st.patch('Obsidian',[[point(r,w+d,theta+a+shift) for a in [-.004,.004]]
                  for r,d,shift in [(299,.9,0),(305,.65,.001),(314,-.5,.004),(324,-4.4,.013),
                                    (331,-13.4,.032),(334,-24,.045)]],out,False)
        st.patch('Rubber',[[point(r,w+d,theta+a) for a,d in [(-.004,-1),(.001,.65),(.005,-1)]]
                            for r in [271,291]],out)
    for i in range(14):
        a = 2*pi*i/14
        # Thin moulded witness blocks on the sidewall.
        st.patch('Rubber',[[point(r,w+offset,a+t) for t in steps(-.028,.028,3)]
                            for r,offset in [(263,-1),(266,.25),(267,.45),(269,-.5)]],out)


class HighlandTrim(Trim):
    def side_hardware(self):
        super().side_hardware(repeater_lift=71, mirror_shift=145, mirror_lift=9, mirror_height=1.04)
        st = self.st
        st.group = 'badges'
        door = self.body.d.canopy[6]
        z = self.body.section(door)[-2]+16
        for r,mat,d in [(16,'Graphite',7),(10,'Obsidian',9),(5,'Steel',11)]:
            st.patch(mat,[[self.reflect(self.body.side(door-168+k*cos(a),z-19+k*sin(a),d))
                           for a in steps(0,2*pi,20)] for k in [r,.2]],(self.sign,0,0))

    def lettering(self):
        # Local strokes on the rear stamping, in millimetres. No font dependency.
        glyphs = {
            '特': [[(1,2),(0,5)],[(1,3),(4,3)],[(2.5,0),(2.5,10)],[(0,7),(4,5)],
                  [(5,2),(9,2)],[(7,0),(7,4)],[(4,4),(10,4)],[(4,6),(10,6)],
                  [(8.5,4),(8.5,10),(7,10)],[(5,7),(6,8)]],
            '斯': [[(0,2),(5,2)],[(1,0),(1,7)],[(4,0),(4,7)],[(1,4),(4,4)],
                  [(1,5.5),(4,5.5)],[(0,7),(5,7)],[(1.5,8),(0,10)],[(3.5,8),(4.5,9)],
                  [(9,0),(6,1),(6,7),(5,10)],[(6,4),(10,4)],[(8.5,4),(8.5,10)]],
            '拉': [[(0,3),(4,3)],[(2,0),(2,10),(1,10)],[(0,7),(4,5)],[(6,0),(7,1)],
                  [(4,2),(10,2)],[(5,4),(6,8)],[(9,4),(7,9)],[(3,9),(10,9)]],
            'M': [[(0,10),(0,0),(5,6),(10,0),(10,10)]],
            'O': [[(2,0),(8,0),(10,2),(10,8),(8,10),(2,10),(0,8),(0,2),(2,0)]],
            'D': [[(0,0),(7,0),(10,3),(10,7),(7,10),(0,10),(0,0)]],
            'E': [[(0,0),(10,0)],[(0,5),(9,5)],[(0,10),(10,10)]],
            'L': [[(0,0),(0,10),(10,10)]],
            '3': [[(0,0),(9,0),(10,2),(9,5),(3,5)],[(9,5),(10,8),(9,10),(0,10)]],
        }
        for i,c in enumerate('MODEL 3'):
            for path in glyphs.get(c,[]):
                self.st.stroke('Rocker',[self.reflect(Vector((142-i*41-x*3.1,4642-.16*(35-y*6),774-y*6)))
                                          for x,y in path],2.6,6)
        for word,x0,z0,size,pitch in [('特斯拉',537,744,2.38,30),('MODEL 3',540,705,1.65,22)]:
            for i,c in enumerate(word):
                for path in glyphs.get(c,[]):
                    self.st.stroke('Steel',[self.end(True,(x0-i*pitch-x*size)/860,z0-y*size,5)
                                              for x,y in path],1.26,5)

    def band(self, rear, mat, path, offset=4, n=34):
        rows = []
        for q in sorted(set(steps(path[0][0],path[-1][0],n)+[p[0] for p in path])):
            low,high = curve(path,q)
            rows.append([self.end(rear,q,z,offset) for z in steps(low,high,5)])
        self.st.patch(mat,rows,(0,1 if rear else -1,0))

    def front(self):
        st = self.st
        st.group = 'fascia'
        self.band(False,'Obsidian',[(0,217,293),(.57,217,293),(.63,217,282),(.722,215,233),(.756,215,217)],7)
        for z in (241,256,271,286):
            self.band(False,'Graphite',[(0,z,z+5),(.64-(z-248)*.0013,z,z+4)],15)
        # Individual upright webs sit behind the upper lip.
        for j in range(1,22):
            q = j*.029
            st.stroke('Graphite',[self.end(False,q,z,11) for z in steps(241,287 if j<19 else 270,6)],1.7)
        self.band(False,'Graphite',[(0,184,196),(.68,184,196),(.94,184,191),(1,184,185)],3)
        if self.sign>0:
            st.stroke('Shutline',[self.end(False,.604+.034*cos(t),432+29*sin(t),.3)
                                   for t in steps(0,2*pi,32)],.85)
        st.group = 'headlights'
        # Optics follow elevation contours, compensating for changing curvature
        # over the wing rather than drawing a stripe at a fixed patch parameter.
        outline = [(.771,590,592),(.82,590,626),(.92,596,649),(1,603,675),
                   (1.29,608,690),(1.80,618,713),(2.07,627,718),
                   (2.24,657,725),(2.39,695,725),(2.43,724,726)]
        @lru_cache(None)
        def station(v,z):
            lo,hi = 0,490
            for _ in range(13):
                mid = (lo+hi)*.5
                if self.body.upper(mid,v).z<z:
                    lo = mid
                else:
                    hi = mid
            return (lo+hi)*.5

        def lens(v,f,d):
            low,high = curve(outline,v)
            return self.crown(station(v,mix(low,high,f)),v,d)
        end_station = station(2.43,725)
        seam = [self.crown(mix(end_station,end_station+108,t),mix(2.43,3,t),1.1)
                for t in steps(0,1,24)]
        y0,z0 = seam[-1].y,seam[-1].z
        axle = self.body.axles[0]
        y1 = min(axle,y0+80)
        z1 = self.body.radii[0]+(self.body.wells[0]**2-(y1-axle)**2)**.5
        seam += [self.reflect(self.body.side(mix(y0,y1,t),mix(z0,z1,t),1))
                 for t in steps(.01,1,12)]
        st.stroke('Obsidian',seam,1.22,6)
        for mat,lo,hi,h,start,end in [
                ('Obsidian',0,1,4,.771,2.43),('Steel',.14,.92,6,.80,2.39),
                ('Graphite',.19,.90,8,.81,2.36),('Obsidian',.43,.87,10,.84,2.29)]:
            st.patch(mat,[[lens(v,t,h) for t in steps(lo,hi,7)]
                            for v in steps(start,end,66*self.body.density)],(0,-1,1))
        for v in (.875,.925,.985,1.16,1.54,1.87,2.02):
            st.stroke('Steel',[lens(v,t,12) for t in steps(.48,.85,6)],1.45)
        for v in (.952,1.36,1.705):
            delta = .021 if v<1 else .116
            st.patch('Steel',[[lens(v+u*delta,t,11.5) for u in steps(-1,1,5)]
                               for t in (.48,.64,.82)],(0,-1,1))
            st.patch('Graphite',[[lens(v+u*delta*.86,t,13) for u in steps(-1,1,5)]
                                  for t in (.53,.65,.8)],(0,-1,1))
        # White light pipe with an upturned outboard end.
        for mat,h,w in [('Steel',11,.105),('Ice',14,.065)]:
            def guide(v):
                return .265+.42*fade((v-1.93)/.347)
            st.patch(mat,[[lens(v,guide(v)+u,h) for u in steps(-w,w,3)]
                           for v in steps(.804,2.28,81)],(0,-1,1))

    def valance(self):
        st = self.st
        st.group = 'fascia'
        # The lower moulding has its own rolled perimeter and a stepped
        # central tray. Interpolate in physical millimetres across the car.
        def point(x,z,d):
            width = self.body.flank_width(self.body.length,z,177)
            q = x/width
            for _ in range(3):
                q += (x-abs(self.end(True,q,z,0).x))/width
            return self.end(True,q,z,d)

        def surface(mat,path,d):
            xs = sorted(set(steps(path[0][0],path[-1][0],54)+[v[0] for v in path]))
            rows = []
            for x in xs:
                lo,hi = curve(path,x)
                rows.append([point(x,mix(lo,hi,u),d+3*sin(pi*u)) for u in steps(0,1,6)])
            st.patch(mat,rows,(0,1,0))

        top = [(0,177,396),(360,177,395),(489,177,392),(545,177,384),(592,177,365),
               (630,177,331),(661,177,283),(698,177,196),(705,177,178)]
        surface('Graphite',top,7)
        st.stroke('Obsidian',[point(x,curve(top,x)[1],10) for x in steps(0,705,88)],4.3)
        surface('Felt',[(0,194,327),(354,181,327),(561,179,318),(611,178,301),
                        (650,178,248),(677,178,183)],13)
        surface('Obsidian',[(0,177,251),(175,177,251),(233,177,246),(318,177,221),
                            (609,177,219),(667,177,200),(679,177,178)],19)
        surface('Satin',[(0,242,253),(182,242,253),(235,238,249),(309,216,228),
                         (610,213,221),(658,208,211)],24)
        surface('Obsidian',[(315,370,372),(347,333,379),(475,328,378),
                            (565,323,360),(603,322,325)],14)
        surface('Ruby',[(330,368,370),(372,342,373),(470,341,371),
                        (545,338,360),(584,337,341)],20)
        surface('Stop',[(348,366,367),(385,349,366),(470,348,365),(548,345,349)],24)
        if self.sign < 0:
            st.stroke('Shutline',[point(446+29*cos(a),444+29*sin(a),2)
                                  for a in steps(0,2*pi,44)],1.05)

    def rear(self):
        st, body = self.st,self.body
        self.valance()
        st.group = 'badges'
        # Tapered deck opening. Keep the bottom almost flat in world height.
        joint = [(0,607),(.40,610),(.55,616),(.605,624),(.65,647),
                 (.675,686),(.701,767),(.713,826)]
        st.stroke('Shutline',[self.end(True,q,curve(joint,q)[0],3.4)
                              for q in steps(0,.713,126)],2.05)
        # A flat backing with rolled corners and a separate ceramic face.
        for mat,d,r in [('Obsidian',15,233),('Enamel',19,229)]:
            st.patch(mat,[[self.reflect(Vector((x,4621+depth-0.16*(z-739),z)))
                           for z in steps(665+k,813-k,4)]
                          for x,k,depth in [(0,0,d),(r-10,0,d),(r-3,3,d),(r,10,d-1),(r,10,d-12)]],(0,1,0))
        if self.sign>0:
            self.lettering()
            symbols = [
                [[(-1,1),(1,1)],[(0,.58),(0,-1)]],
                [[(-1,1),(1,1)],[(-1,0),(.93,0)],[(-1,-1),(1,-1)]],
                [[(1,1),(-1,1),(-1,0),(1,0),(1,-1),(-1,-1)]],
                [[(-1,1),(-1,-1),(1,-1)]],
                [[(-1,1),(1,1)],[(-1,-1),(-1,0),(1,0),(1,-1)]]]
            for i,glyph in enumerate(symbols):
                for path in glyph:
                    st.stroke('Steel',[self.end(True,(2-i)*.146-.018*x,917+10*z,4)
                                       for x,z in path],2.35,8)
        st.stroke('Obsidian',[self.end(True,q,821,9) for q in steps(0,.017,7)],8)
        # The charge-port flap wraps from the body side around the hatch corner.
        edge = body.end
        # All three layers roll continuously over the corner. Derive the
        # station on the bumper by solving for the desired physical height.
        def rear_point(q,z,d):
            if q > 1:
                return self.reflect(body.side(edge-(q-1)*830,z,d))
            k = z
            for _ in range(7):
                k += z-self.end(True,q,k,0).z
            p = self.end(True,q,k,0)
            turn = fade((q-.865)/.135)*pi/2
            # Let the lamp return follow the taper of the deck. The body
            # widens below this boundary, but the light pipe remains upright.
            return p+Vector((self.sign*d*sin(turn),d*cos(turn),0))

        def blade(mat,outline,d):
            rows = []
            for q in sorted(set([a[0] for a in outline]+steps(outline[0][0],outline[-1][0],49*self.body.density))):
                low,high = curve(outline,q)
                # Crown the lens, then fold its upper and lower edges
                # back towards the smoked housing instead of a flat decal.
                depth = min((high-low)*.16, 4 if mat=='Obsidian' else 2)
                rows.append([rear_point(q,mix(low,high,u),d+depth*k+(1.5 if mat=='Light guide' else 0))
                             for u,k in [(0,-1),(.035,-.16),(.12,0),(.35,.23),
                                         (.64,.23),(.88,0),(.965,-.16),(1,-1)]])
            st.patch(mat,rows,(self.sign,1,0))

        for mat,d,b,reach in [('Obsidian',5,0,1.308),('Ruby',8,6,.997),('Stop',11,12,.981)]:
            blade(mat,[(.469+b*.004,905+b,907+b),(.544+b*.003,908+b*.98,941-b*.61),
                       (.775,915+b,952-b*.8),(.855,910+b,960-b*.82),
                       (.89,892+b,963-b),(.954,896+b,954-b)],d)
            blade(mat,[(.639+b*.004,845-b*.6,847-b*.6),(.704+b*.003,810+b*.79,847-b*.54),
                       (.88,807+b*.79,847-b*.54),(.944,808+b*.79,851-b*.54)],d)
            blade(mat,[(.858+b*.002,912,915),(.884+b*.002,897,936),
                       (.897+b*.002,851,957-b),(.907+b*.0015,809+b*.75,959-b),
                       (.950,807+b*.8,953-b),(.972,810+b,947-b),
                       (reach,941-b,944-b)],d+.3)
        # Polished light-pipe return along the inside of the C.
        blade('Steel',[(.575,912,914),(.806,916,921),(.871,909,916),(.89,890,903)],8)
        blade('Steel',[(.886,852,895),(.891,850,909),(.895,851,903)],8)
        for q in steps(.728,.886,14):
            st.stroke('Ruby',[rear_point(q,z,12) for z in (816,839)],.85,4)
        # Narrow red side reflex within a smoked charge-port door.
        blade('Ruby',[(1.029,863,907),(1.13,870,906),(1.218,901,905)],11)
        blade('Stop',[(1.037,878,902),(1.133,878,888),(1.17,885,886)],13)
        blade('Light guide',[(.54,923,925),(.78,922,931),(.878,924,936),(.91,921,934),(.94,908,926),(.95,903,913)],13)
        blade('Light guide',[(.912,909,922),(.924,855,923),(.932,825,921),(.945,821,913),(.952,825,898)],13)
        # C-shaped light guides are recessed into a smoked surround.
        blade('Ruby',[(.74,822,824),(.9,821,825),(.954,824,826)],13)
        st.stroke('Shutline',[self.reflect(body.side(edge+t,z,2.3))
                  for t,z in [(-32,969),(-32,843),(-32,810),(-33,787),(-35,752),(-42,671),(-51,618),(-66,598),(-108,588)]]
                  +[self.reflect(body.side(y,mix(588,577,t),1))
                    for t,y in zip(steps(.01,1,24),steps(edge-108,4045,24))],1.6)
