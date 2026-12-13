"""Highland-specific section fairing, daylight openings and sheet metal."""
from bisect import bisect_right
from functools import lru_cache
from math import exp
from mathutils import Vector
from coachwork import Body
from surface import clamp, curve, fade, mix, steps


def fairing(keys):
    """Natural cubic spline on unequal station intervals, continuous curvature."""
    positions = [k[0] for k in keys]
    h = [b-a for a,b in zip(positions,positions[1:])]
    coefficients = []
    for values in list(zip(*keys))[1:]:
        slopes = [(b-a)/d for a,b,d in zip(values,values[1:],h)]
        u, v = [0], [0]
        for i in range(1,len(h)):
            d = 2*(h[i-1]+h[i])-u[-1]*h[i-1]
            u.append(h[i]/d)
            v.append((6*(slopes[i]-slopes[i-1])-v[-1]*h[i-1])/d)
        v.append(0)
        for i in reversed(range(1,len(h))):
            v[i] -= u[i]*v[i+1]
        coefficients.append((values,v))

    def sample(x):
        i = max(0,min(bisect_right(positions,x)-1,len(h)-1))
        t = clamp((x-positions[i])/h[i])
        a, b = ((1-t)**3-1+t)*h[i]**2/6, (t**3-t)*h[i]**2/6
        return tuple(mix(y[i],y[i+1],t)+a*c[i]+b*c[i+1] for y,c in coefficients)
    return sample


class Highland(Body):
    longitudinal_steps = 115
    flank_steps = (12,65,17)
    cap_steps = 40
    wheel_segments = 127
    rim_finish = 'Graphite'

    def __init__(self, studio, design):
        self.frames = lru_cache(None)(fairing(design.sections))
        self.quarter = fairing(design.quarter)
        super().__init__(studio, design)
        self.die = fairing(design.door_relief)
        self.density = studio.spec.get('surfaceSamples', 3)
        self.longitudinal_steps *= self.density
        self.wheel_segments *= self.density
        for name, alpha in [('Windscreen',.38),('Side glass',.39),('Backlight',.78)]:
            studio.finish(name,(.092,.086,.1),.16,.14,coat=.35)
            mat = studio.materials[name]
            mat.surface_render_method = 'BLENDED'
            next(n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Alpha'].default_value = alpha
        studio.finish('Leather',(.024,.024,.029),.59)
        studio.finish('Alcantara',(.016,.017,.021),.82)
        studio.finish('Satin',(.106,.103,.109),.37,.37)
        studio.finish('Rocker',(.315,.312,.318),.405,.44)
        studio.finish('Rubber',(.043,.042,.044),.59)
        studio.finish('Enamel',design.paint,.25,.51,coat=.4)
        studio.finish('Steel',(.085,.082,.085),.32,.68)
        studio.finish('Solar glass',(.019,.016,.02),.58,.08,coat=.0)
        studio.finish('Obsidian',(.009,.008,.010),.31,.14)
        studio.finish('Stop',(.34,.004,.006),.21,.30,glow=.07)
        studio.finish('Light guide',(.95,.34,.29),.19,.1,glow=.72)

    @lru_cache(None)
    def section(self, s):
        # Each transverse frame sweeps forward at its outer edge. Use
        # physical Y so the crown peaks over the axle, not ahead of it.
        frame = self.frames(s)
        y = self.wrap(s,1)
        start, end = self.d.quarter[0][0], self.d.quarter[-1][0]
        if not start < y < end:
            return frame
        width, height = self.quarter(y)
        weight = fade((y-start)/300)*fade((end-y)/92)
        return (*frame[:-2],mix(frame[-2],height,weight),mix(frame[-1],width,weight))

    def build(self):
        super().build()
        self.join_returns()
        self.check_boundaries()
        from highland_cabin import cabin
        cabin(self)

    def rear_flank(self, last, column, side):
        # Carry every fascia row around the corner, including the shelf
        # and the rolled edge. The last column is shared with the cap.
        edge = [self.bumper(True,1,z) for z in self.cap_rows(self.d.tail)]
        edge[-1] = self.upper(self.length,3)
        seam = [p.z for p in edge]
        result = []
        for y in steps(last,self.end,self.flank_steps[-1]*self.density):
            low = self.bottom(y)
            high = self.section(self.station(y))[-2]
            result.append([side(y,mix(low,high,(z-seam[0])/(seam[-1]-seam[0]))) for z in seam])
        sign = 1 if result[-1][0].x>0 else -1
        result[-1] = [Vector((sign*p.x,p.y,p.z)) for p in edge]
        return result

    def join_returns(self):
        # Weld the actual vertices for smooth shading across adjoining
        # enamel strips. Preserve the sharp crease around the trunk lip.
        verts, faces, _ = self.studio.meshes['coachwork','Enamel']
        shared, remap = {}, {}
        for i,p in enumerate(verts):
            if p.y < 3750 or p.y > self.end+.01:
                continue
            key = tuple(round(a,2) for a in p)
            remap[i] = shared.setdefault(key,i)
        for i,f in enumerate(faces):
            if any(k in remap for k in f):
                ids = tuple(dict.fromkeys(remap.get(k,k) for k in f))
                if len(ids) >= 3:
                    faces[i] = ids

    def check_boundaries(self):
        # Compare physical points, without relying on vertex ordering or
        # assuming that a given transverse coordinate has linear spacing.
        lip, corner = [], []
        for v in steps(0,3,180):
            p = self.upper(self.length,v)
            q = p.x/self.section(self.length)[-1]
            lip.append((p-self.bumper(True,q,self.d.tail[-1][0])).length)
        for z in self.cap_rows(self.d.tail):
            p = self.bumper(True,1,z)
            corner.append((p-self.side(self.end,p.z)).length)
        print('Highland max boundary separation (mm)',max(lip),max(corner))
        if max(lip+corner) > .02:
            raise ValueError('Separated tail or quarter panel')

    def wrap(self, s, q):
        if s < 3100:
            return super().wrap(s,q)
        # One plan curve for the crown, lamp corners and trailing fascia.
        end = self.d.tail[-1]
        arc = 100*fade((s-3280)/1010)
        return s - arc*q*q - fade((s-4190)/530)*(end[1]+(end[2]-100)*q**4)

    @lru_cache(None)
    def cross(self, s):
        top, edge, rail, belt, shoulder, width = self.section(s)
        cab = fade((s-1110)/550)*fade((4340-s)/545)
        # Keep the glass opening independent of the flare.
        old_shoulder, old_width = self.frames(s)[-2:]
        sill = old_width-64-12*cab
        sail = fade((s-2560)/1360)
        rim = rail+42+63*sail
        reveal = cab*min(19,max(0,edge-belt)*.15)+sail*26
        # Narrow the roof rail towards the lip before its control polygon
        # can cross the belt. Fade out the turnover below the daylight opening.
        rim = mix(rim,rail+.37*(sill-rail),fade((s-3920)/510))
        reveal = mix(reveal,(edge-belt)*.41,fade((s-3800)/475))
        belt = mix(belt,edge-.51*(edge-old_shoulder),fade((s-3820)/370))
        # Above the rear wheel blend the belt into the sail as a
        # single convex arc. Avoid a second horizontal crease at the tip.
        rounding = fade((s-3290)/620)
        belt = mix(belt,mix(edge-reveal,old_shoulder,.44),rounding*.65)
        # Hermite arc with a vertical tangent at the widest point. The
        # upper shoulder rolls continuously into the quarter at the wheel.
        def haunch(u,x,z):
            a = 1-(1-u)**2*(1+.44*u)
            b = u*(.58+.42*u)
            return 2+u, mix(x,mix(sill,width,a),rounding), mix(z,mix(belt,shoulder,b),rounding)
        return [(0,0,top),(.1,.10*rail,mix(top,edge,.009)),
                (.60,.60*rail,mix(top,edge,.31)),(.86,.86*rail,mix(top,edge,.70)),
                (1,rail,edge),(1.14,mix(rail,rim,.52),edge-reveal*.33),
                (1.29,rim,edge-reveal),
                (1.66,mix(rim,sill,.52)+5,mix(edge-reveal,belt,.48)),
                (2,sill,belt),haunch(.13,sill+10,belt-5),
                haunch(.40,mix(sill,width,.58),mix(belt,shoulder,.31)),
                haunch(.73,width-12,mix(belt,shoulder,.59)),
                haunch(.93,width-1.55,mix(belt,shoulder,.84)),(3,width,shoulder)]

    @lru_cache(None)
    def sail_section(self,s):
        return fairing(self.cross(s))

    def upper(self, s, v, h=0):
        # Round the bottom of the backlight by reparametrizing the whole
        # patch, without kinks where the glass meets the buttress.
        if 4020 < s < 4480:
            # Turn in the corners of the rear window. The deck and black
            # ceramic border use the same coordinates as the glass.
            r = fade((s-4020)/270)*fade((4480-s)/190)
            v -= .03*r**2*exp(-((v-1.015)/.15)**2)
        if 3910 < s < 4610:
            r = fade((s-3910)/380)*fade((4610-s)/320)
            s -= r*(75*fade(v)+136*exp(-((v-1.045)/.135)**2))*fade((2-v)/.82)
        p = super().upper(s,v,h)
        if v <= 1:
            p.z += fade(s/350)*fade((1190-s)/320)*(9*exp(-((v-.82)/.11)**2)-4*exp(-((v-.65)/.13)**2))
        if s > 3120:
            x,z = self.sail_section(s)(v)
            centre, _, _, _, shoulder, width = self.section(s)
            z = mix(z,centre+(shoulder-centre)*(x/width)**2.65,fade((s-3830)/690))
            offset = fade((v-1)/.36)*fade((2.42-v)/.42)
            target = Vector((x+h*offset,self.wrap(s,x/width),z+h*(1-offset)))
            p = p.lerp(target,fade((s-3120)/490))
        # A short integral kick-up on the trailing edge, tapering to the
        # lamp. Keep a clear break where the lid meets the upright return.
        if s > 4420:
            p.z += 7*fade((s-4420)/260)*fade((4720-s)/24)*fade((3-v)/1.4)
        return p

    def flank_width(self, s, z, bottom):
        shoulder, width = self.section(s)[-2:]
        f = clamp((shoulder-z)/(shoulder-bottom))
        muscle = max(exp(-((s-y)/405)**2) for y in self.axles)
        active = fade((s-1275)/350)*fade((3380-s)/357)
        height = 328+(s-1400)*.050
        relief = self.die(z-height)[0]
        roll = -f*(2+48*f**1.3)*(1-.64*muscle)
        normal = width+roll+active*relief*fade(f/.24)
        # A round quarter behind the tyre. The sill rolls under before the
        # centre diffuser, with a crisp shoulder break at the bumper shelf.
        rear = fade((s-3530)/777)
        # Carry the crown down to the rolled arch. Fading it twice
        # (in both the flare and the skin) would pinch the rear quarter.
        old_width = self.frames(s)[-1]
        flare = (880-old_width)*fade((shoulder-z)/406)
        flare += fade((s-3990)/454)*curve([(180,-3),(402,-1),(527,7),(540,8),(547,5),(612,-1),(940,0)],z)[0]
        tuck = curve([(0,158),(6,135),(30,94),(86,52),(152,23),(246,7),
                      (344,0),(470,0)],z-bottom)[0]
        skin = mix(normal,width+flare-tuck,rear)
        # The sheet fans out gently towards the wheel opening, then
        # turns back at the lip. Leave the shoulder tangent untouched.
        arch = fade((s-3320)/585)*fade((4510-s)/440)
        skin += 6*arch*fade((z-345)/300)*fade((shoulder-z)/225)
        # Blend out the extra width below the arch, including on the door.
        return skin-(width-old_width)*(1-fade((z-250)/395))

    def bottom(self, y):
        last = self.axles[1]+self.wells[1]
        if y >= last:
            u = (y-last)/(self.end-last)
            return mix(self.base,self.d.tail[0][0],fade(u*1.08))
        if y < self.axles[0]-self.wells[0]:
            return mix(self.d.nose[0][0],self.base,fade((y-self.start)/114)*.38)
        return super().bottom(y)

    def side(self, y, z, h=0):
        p = super().side(y,z,h)
        # Shallow annular flat between the rolled edge and the outer fender.
        for axle,radius,well in zip(self.axles,self.radii,self.wells):
            d = ((y-axle)**2+max(0,z-radius)**2)**.5-well
            p.x -= max(0,1-d/53)*(7+3*fade((y-3320)/400))*fade((z-138)/240)
        return p

    def well_floor(self, y):
        return self.bottom(y)

    def bumper(self, rear, q, z, h=0):
        if rear:
            bottom, peak = self.d.tail[0][0], self.d.tail[-1][0]
            t = abs(q)
            blend = fade((z-931)/(peak-931))
            height = z+(self.edge_height(self.length,t)-peak)*fade((z-861)/(peak-861))
            width = self.flank_width(self.length,height,bottom)
            setback = curve(self.d.tail,z)[0]
            g = .68*t*t+.32*t**5
            inset = mix(setback,self.length-self.end,g)
            # Integrate the step above the plate into the shoulder, fading
            # the stamping out before the rounded return.
            inset += 9*(1-fade((t-.24)/.45))*fade((z-592)/122)*fade((839-z)/37)
            inset = mix(inset,mix(63,self.length-self.end,g),
                        fade((t-.67)/.26)*fade((z-543)/97)*fade((857-z)/170))
            inset -= 6*t**2*(1-t**4)*fade((z-255)/230)*fade((918-z)/130)
            # Match the side derivative, including the changing transverse
            # section and its plan-view contraction, not just the position.
            if t > .76 and blend < 1:
                slope = width-self.flank_width(self.station(self.end-1),height,bottom)
                dy = (self.length-self.end-setback)*2.96
                x = t*width+(width+slope*dy)*(t**10-t**20)*fade((t-.76)/.19)/10
            else:
                x = t*width
            x -= 12*fade((z-720)/158)*(1-fade((t-.80)/.2))
            x = mix(x,t*width,blend)
            y = mix(self.length-inset,self.wrap(self.length,t),blend)
            return Vector((x if q>=0 else -x,y+h,height))
        p = super().bumper(False,q,z,h)
        extent = fade((abs(q)-.65)/.35)
        # Front blade. The inward roll fades before the wheel. Straight
        # station interpolation keeps the lower intake tangent to its lip.
        t = abs(q)
        g = .32*t*t+.68*t**5
        y = curve(self.d.nose,z)[0]
        projected = mix(y,self.start,g)
        p.y = projected - h
        # A single rising break runs from beneath the recovery cap into
        # the fender. Its highlight narrows at the outer extremity.
        p.z += 89*t**3.6*fade((z-190)/115)*fade((573-z)/268)
        p.y += 5*fade((z-311)/64)*fade((471-z)/110)*(1-extent)
        p.y -= 3*exp(-((z-305)/10)**2)*(1-extent)
        # Keep the wing convex where its profile returns to the side.
        p.y -= 12*(t**6-t**16)*fade((573-z)/180)
        p.y += (1-t**10)*fade((t-.59)/.34)*fade((512-z)/179)*(34-y*.58)
        flank = self.flank_width(0,p.z,self.d.nose[0][0])
        p.x = mix(p.x,q*flank,fade((abs(q)-.90)/.10))
        return p

    def column_steps(self, y, low, high):
        # Explicit samples on both sides of the stamped character line.
        t = clamp((328+(self.station(y)-1400)*.050-low)/(high-low))
        if t < .05 or t > .93:
            return steps(0,1,26*self.density)
        return (steps(0,t-.018,7*self.density)[:-1]+steps(t-.018,t, self.density)[:-1]+
                steps(t,t+.016,self.density)[:-1]+steps(t+.016,t+.041,self.density)[:-1]+
                steps(t+.041,1,16*self.density))

    def greenhouse(self, sign, stations, roof):
        st = self.studio
        front,rear,a,b,post,quarter,_,_ = self.d.canopy
        out = (sign,0,0)
        up = (0,0,1)
        def panel(mat, lo, hi, v0, v1, n, axis=up, h=0):
            ys = [lo]+[s for s in stations if lo<s<hi]+[hi]
            st.patch(mat,[[roof(y,v,h) for v in steps(v0,v1,n*self.density)] for y in ys],axis)
        for lo,hi,mat in [(0,front,'Enamel'),(front,front+65,'Obsidian'),
                           (front+65,2170,'Windscreen'),(2170,3300,'Solar glass'),
                           (3300,rear-75,'Backlight'),(rear-75,rear,'Obsidian'),
                           (rear,self.length,'Enamel')]:
            panel(mat,lo,hi,0,1,18)
        panel('Enamel',0,self.length,1,1.29,6,(sign,0,1))

        def rake(y,v):
            return ((2-v)/.71)*(83*fade((y-a)/460)*fade((quarter-y)/455)+
                                 41*fade((y-post)/560)*fade((b-y)/390))

        def window(y,v,h=0):
            # The quarter light ends in a swept arc across the C pillar.
            u = clamp((v-1.29)/.71)
            return roof(y+rake(y,v)-(27+243*u**2.67)*fade((y-quarter)/525)*fade((4520-y)/480),v,h)

        for lo,hi,mat in [(0,a,'Enamel'),(a,a+97,'Obsidian'),(a+97,post-69,'Side glass'),
                          (post-69,post+63,'Obsidian'),(post+63,quarter-17,'Side glass'),
                          (quarter-17,quarter+17,'Obsidian'),(quarter+17,b,'Solar glass'),
                          (b,self.length,'Enamel')]:
            ys = [lo]+[s for s in stations if lo<s<hi]+[hi]
            st.patch(mat,[[window(y,v) for v in steps(1.29,2,9*self.density)] for y in ys],out)
        panel('Obsidian',2050,2170,0,1,18,up,1.2)
        for y in (front,2170,post,3300,rear):
            st.stroke('Obsidian',[roof(y,v,-2 if y==post else -6) for v in steps(0,1,24)],
                      5 if y==post else 10)
        for v,lo,hi,r in [(1,front,rear,5),(1.29,a,b,8),(2,a,b,8)]:
            st.stroke('Obsidian',[(roof if v==1 else window)(y,v) for y in steps(lo,hi,96)],r,8)
        for lo,hi in [(front,2170),(3300,rear)]:
            panel('Obsidian',lo,hi,.918,1,3,up,1.8)
            # Interior pillar trims behind the ceramic frit.
            st.patch('Alcantara',[[roof(s,.92),roof(s,.91)+Vector((-sign*33,0,-55)),
                                   roof(s,1.17)+Vector((-sign*11,0,-50)),roof(s,1.28)]
                                  for s in steps(lo,hi,41)],(-sign,0,-1))
        for v0,v1 in [(1.29,1.365),(1.946,2)]:
            st.patch('Obsidian',[[window(y,v,2.5) for v in steps(v0,v1,6)] for y in steps(a,b,138)],out)
        for y,direction in [(a,1),(b,-1)]:
            st.patch('Obsidian', [[window(y+direction*(5+45*(2*t-1)**4)*v,mix(1.29,2,t),3)
                       for v in (-.16,.1,.6,1)] for t in steps(0,1,14)],out)
        # Deep black inner headliner and door returns follow the daylight opening.
        for v in [1.29,2]:
            st.patch('Alcantara',[[window(y,v),window(y,v)+Vector((-sign*62,0,-28 if v<2 else -18))]
                                   for y in steps(a,b,88)],(0,0,-1 if v<2 else 1))
        # Follow a smooth path in physical Y, compensating for the rear wrap.
        start_y = window(b,1.29).y
        path = []
        for t in steps(0,1,44):
            v = 1.29+1.71*t
            target = mix(start_y,self.end-32,1-(1-t)**1.16)
            lo,hi = b-100,self.length
            for _ in range(13):
                mid = (lo+hi)/2
                if roof(mid,v).y < target:
                    lo = mid
                else:
                    hi = mid
            path.append(roof(mid,v,1.7))
        st.stroke('Shutline',path,1.45)
        # The ceramic surround continues down the curved rear corner.
        st.stroke('Obsidian',[window(b,v,1.5) for v in steps(1.29,2,38)],7,8)
        for y in (post,quarter):
            w = 64 if y==post else 16
            st.patch('Alcantara',[[roof(y+rake(y,v)+d,v)+Vector((-sign*h,0,0))
                                  for d,h in [(-w,2),(-w+4,42),(w-4,42),(w,2)]]
                                  for v in steps(1.29,2,15)],(-sign,0,0))
        for y in (post-70,post+62,quarter-18,quarter+16):
            st.stroke('Graphite',[roof(y+rake(y,v),v,2) for v in steps(1.29,2,14)],2.3)

        self.door_start = len(st.meshes['coachwork','Enamel'][1])
        panel('Enamel',0,self.length,2,3,12,(sign,0,1))

    def doors(self, sign, roof, side):
        st = self.studio
        from highland_panels import split_doors
        split_doors(st, self.door_start, sign, self.d.door_cuts)
        for y in (2390,3395):
            z = self.section(y)[3]-114
            st.patch('Obsidian', [[side(y+t,z+t*.062+dz,4) for dz in steps(lo,hi,3)]
                                 for t,lo,hi in [(-109,-7,-5),(-104,-10,5),(-95,-10,9),(28,-10,9),
                                  (48,-10,13),(62,-10,22),(106,-9,22),(110,-3,19)]],(sign,0,0))
        # A thin folded return tucks beneath each door and along the door sill.
        st.patch('Graphite',[[side(y,self.base+z,h) for h,z in [(-35,0),(0,1),(3,8)]]
                             for y in steps(self.axles[0]+self.wells[0],self.axles[1]-self.wells[1],66)],(sign,0,0))
        # Rocker moulding continues below the sill and folds in at each arch.
        st.patch('Rocker',[[side(y,self.base+z,h) for h,z in [(-44,0),(-12,0),(2,8),(10,24),(15,48),(17,72),(14,88),(1,93)]]
                              for y in steps(self.axles[0]+self.wells[0],self.axles[1]-self.wells[1],68)],(sign,0,0))
        st.stroke('Shutline',[side(y,233,3) for y in steps(1253,1430,10)],1.6)
        for y in (self.axles[0]+self.wells[0],self.axles[1]-self.wells[1]):
            st.patch('Felt',[[side(y,self.base+z,h) for h in (-56,d)]
                           for z,d in [(0,0),(8,4),(24,11),(48,15),(72,16),(88,14),(93,1)]],(0,1,0))
