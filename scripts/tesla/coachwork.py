"""Swept upper body, recessed wheel houses and bumper returns."""
from math import sin, cos, pi, exp, sqrt
from functools import lru_cache
from mathutils import Vector
from surface import clamp, fade, mix, steps, curve


class Body:
    longitudinal_steps = 204
    density = 1
    flank_steps = (74,74,51)
    cap_steps = 54
    wheel_segments = 92
    rim_finish = 'Brushed'

    def __init__(self, studio, design):
        self.studio, self.d = studio, design
        self.spec = p = studio.spec
        self.length = p['length']
        self.axles = [p['front'], p['front']+p['wheelbase']]
        self.radii = [w*r/100 + inch*12.7 for w, r, inch in p['tires']]
        self.wells = [r+49 for r in self.radii]
        self.base = p['clearance']
        self.start = self.wrap(0,1)
        self.end = self.wrap(self.length,1)

    @lru_cache(None)
    def section(self, s):
        return curve(self.d.sections, s)

    def wrap(self, s, q):
        front = 1-fade(s/940)
        rear = 1-fade((self.length-s)/800)
        return s + 131*q*q*exp(-((s-self.d.canopy[0])/393)**2) - 136*q*q*exp(-((s-self.d.canopy[1])/380)**2) + sum(sign*(profile[-1][1]+profile[-1][2]*(.32*q*q+.68*q**5))
                     for sign, profile in [(front, self.d.nose), (-rear, self.d.tail)])

    @lru_cache(None)
    def cross(self, s):
        top, edge, rail, belt, shoulder, width = self.section(s)
        _, _, a, b, *_ = self.d.canopy
        cab = fade((s-a+260)/570)*fade((b+300-s)/540)
        sill = mix(width-65, width-83, cab)
        return [(0, 0, top), (.1, rail*.10, mix(top, edge, .009)), (.7, rail*.70, mix(top, edge, .42)),
                (1, rail, edge), (1.14, rail+22, mix(edge, belt, .035)),
                (1.29, rail+37, mix(edge, belt, .10)),
                (1.66, mix(rail+37, sill, .55)+6, mix(edge, belt, .55)),
                (2, sill, belt), (2.13, sill+10, belt-5),
                (2.6, width-19, mix(belt, shoulder, .45)),
                (2.88, width-4, mix(belt, shoulder, .81)), (3, width, shoulder)]

    def upper(self, s, v, h=0):
        x, z = curve(self.cross(s), v)
        q = x/self.section(s)[-1]
        f = fade((v-1)/.36)*fade((2.42-v)/.42)
        return Vector((x + h*f, self.wrap(s, q), z + h*(1-f)))

    @lru_cache(None)
    def edge_height(self, s, q):
        a, b = 0, 3
        for _ in range(16):
            t = (a+b)/2
            if self.upper(s,t).x < q*self.section(s)[-1]:
                a=t
            else:
                b=t
        return self.upper(s,t).z

    def bumper(self, rear, q, z, h=0):
        data = self.d.tail if rear else self.d.nose
        s = self.length if rear else 0
        peak = self.section(s)[0]
        shoulder, width = self.section(s)[-2:]
        setback, sweep = curve(data, z)
        offset = setback+sweep*(.32*q*q+.68*q**5)
        bottom = data[0][0]
        f = fade((z-bottom)/(peak-bottom))
        z += (self.edge_height(s,q)-peak)*f
        end = self.length-self.end if rear else self.start
        offset += (end-setback-sweep)*q**6
        w = mix(self.flank_width(s, z, bottom),width,f**6)
        # Round the last few degrees of the corner into the flank.
        offset -= (.06 if rear else .11)*end*(q**5-q**22)*(1-f)

        return Vector((q*w, (self.length-offset+h) if rear else (offset-h),
                       z))

    def flank_width(self, s, z, bottom):
        shoulder, width = self.section(s)[-2:]
        f = clamp((shoulder-z)/(shoulder-bottom))
        muscle = max(exp(-((s-y)/445)**2) for y in self.axles)
        sill = fade((s-1090)/650)*fade((self.axles[1]+20-s)/700)
        return width + curve([(0,0),(.09,-4),(.36,-8),(.6,-19),(.69,-15),
                              (.72,-14),(.90,-36),(1,-56)], f)[0]*(1-.68*muscle) \
               + sill*curve([(0,0),(.45,-1),(.65,-13),(.705,6),(.85,4),(1,0)], f)[0]

    @lru_cache(None)
    def station(self, y):
        a, b = 0, self.length
        for _ in range(18):
            s = (a+b)/2
            if self.wrap(s, 1) < y:
                a = s
            else:
                b = s
        return (a+b)/2

    def bottom(self, y):
        return self.base+(self.d.nose[0][0]-self.base)*(1-fade((y-self.start)/380)) + \
               (self.d.tail[0][0]-self.base)*(1-fade((self.end-y)/290))

    def side(self, y, z, h=0):
        s = self.station(y)
        x = self.flank_width(s, z, self.bottom(y))
        for axle, radius, well in zip(self.axles, self.radii, self.wells):
            dist = sqrt((y-axle)**2 + max(0, z-radius)**2) - well
            x += fade(1-dist/57)*4
        return Vector((x+h, y, z))

    def build(self):
        st = self.studio
        front, rear, a, b, post, quarter, door, shut = self.d.canopy
        # The same rail guides the paint, daylight opening, seals and pillar trims.
        stations = sorted(set(steps(0, self.length, self.longitudinal_steps)+[k[0] for k in self.d.sections]+
                              [front, rear, a, b, post, quarter]))
        for sign in (-1, 1):
            def mirror(p):
                return Vector((sign*p[0], p[1], p[2]))
            def roof(y, v, h=0):
                return mirror(self.upper(y, v, h))
            def side(y, z, h=0):
                return mirror(self.side(y, z, h))
            out = (sign, 0, 0)
            self.greenhouse(sign, stations, roof)

            def flank_column(y, low):
                high = self.section(self.station(y))[-2]
                return [side(y,mix(low,high,t)) for t in self.column_steps(y,low,high)]
            last = self.start
            for index, (axle, radius, well) in enumerate(zip(self.axles, self.radii, self.wells)):
                st.patch('Enamel', [flank_column(y,self.bottom(y)) for y in steps(last,axle-well,self.flank_steps[index]*self.density)],out)
                arc = [(axle-well*cos(t), radius+well*sin(t)) for t in steps(0,pi,76*self.density)]
                st.patch('Enamel', [flank_column(y,z) for y,z in arc], out)
                last = axle+well
                opening = [(axle-well,self.bottom(axle-well))]+arc+[(last,self.bottom(last))]
                lip = [side(y,z) for y,z in opening]
                st.patch('Felt', [[p, Vector((sign*540,p.y,p.z)), Vector((sign*540,p.y,self.well_floor(p.y)))]
                                  for p in lip], out)
                st.stroke('Enamel', lip, 5)
            st.patch('Enamel', self.rear_flank(last, flank_column, side), out)
            self.doors(sign, roof, side)
            for rear_end, data, end in [(False,self.d.nose,self.start),(True,self.d.tail,self.end)]:
                s = self.length if rear_end else 0
                zs = self.cap_rows(data)
                def cap(q,z):
                    return mirror(self.bumper(rear_end,q,z))
                profile = [self.upper(s,t) for lo,hi,n in
                          [(0,1,18),(1,1.29,6),(1.29,2,9),(2,3,12)] for t in steps(lo,hi,n*self.density)[:-1]]+[self.upper(s,3)]
                across = [p.x/self.section(s)[-1] for p in profile]
                across[-1] = 1
                rows = [[cap(q,z) for q in across] for z in zs]
                if rear_end and getattr(self.d,'shared_lip',False):
                    rows[-1] = [mirror(p) for p in profile]
                st.patch('Enamel',rows,(0,1 if rear_end else -1,0))

                st.patch('Felt', [[cap(q,zs[0]),Vector((sign*q*(self.section(s)[-1]-56),end,zs[0]))]
                                  for q in across], (0,0,-1))
            st.patch('Felt', [[Vector((0,y,self.well_floor(y))),side(y,self.bottom(y)) if
                      all(abs(y-a)>w for a,w in zip(self.axles,self.wells)) else Vector((sign*540,y,self.well_floor(y)))]
                      for y in steps(self.start,self.end,180)], (0,0,-1))

    def cap_rows(self, data):
        return sorted(set([z[0] for z in data]+steps(data[0][0],data[-1][0],self.cap_steps*self.density)))

    def rear_flank(self, last, column, side):
        return [column(y,self.bottom(y)) for y in steps(last,self.end,self.flank_steps[-1]*self.density)]

    def greenhouse(self, sign, stations, roof):
        st = self.studio
        front, rear, a, b, post, quarter, door, shut = self.d.canopy
        out = (sign, 0, 0)
        for u, v, count, start, stop, norm in [
                (0, 1, 18, front, rear, (0,0,1)), (1, 1.29, 6, 0, 0, (sign,0,1)),
                (1.29, 2, 9, a, b, out), (2, 3, 12, 0, 0, (sign,0,1))]:
            for lo, hi, mat in [(0,start,'Enamel'), (start,stop,'Solar glass'), (stop,self.length,'Enamel')]:
                if hi <= lo:
                    continue
                ys = [y for y in stations if lo <= y <= hi]
                st.patch(mat, [[roof(y,t) for t in steps(u,v,count)] for y in ys], norm)
        for v, lo, hi, r in [(1,front,rear,5), (1.29,a,b,10), (2,a,b,10)]:
            st.stroke('Obsidian', [roof(y, v) for y in steps(lo, hi, 120)], r)
        for y in ((front, rear) if getattr(self.d, 'single_pane', False) else (front, rear, post)):
            st.stroke('Obsidian', [roof(y, v, 1) for v in steps(0,1,28)], 6)
        for y, w, lean in [(post, 54, 101), (quarter, 19, 41)]:
            st.patch('Obsidian', [[roof(y+lean*(2-v)/.71+t, v, 3) for t in steps(-w,w,5)]
                                  for v in steps(1.29,2,10)], out)
        # Fillets around the daylight opening.
        for y, direction in [(a,1), (b,-1)]:
            st.patch('Obsidian', [[roof(y+direction*mix(0, 8+62*(2*v-1)**4, t), mix(1.29,2,v),3)
                                    for t in steps(0,1,6)] for v in steps(0,1,16)], out)

    def doors(self, sign, roof, side):
        st = self.studio
        front, rear, a, b, post, quarter, door, shut = self.d.canopy
        out = (sign, 0, 0)
        for y, shift in [(door, -20),(post, 16),(shut,-585)]:
            st.stroke('Shutline',[roof(y,v,1) for v in steps(2,3,25)],2.5)
            shoulder = self.section(y)[-2]
            st.stroke('Shutline',[side(mix(self.wrap(y,1),y+shift,t**1.16)-22*sin(t*pi),mix(shoulder,self.base+119,t),1)
                                  for t in steps(0,1,54)],2.5)
        st.stroke('Shutline',[side(y,self.base+119,1) for y in steps(door-20,shut-585,80)],2.6)
        handles = [post-154,post+148] if getattr(self.d, 'falcon', False) else [post-210,shut-238]
        if getattr(self.d, 'flush', False):
            for y in handles:
                z = self.section(y)[3]-134
                for mat, h, depth in [('Obsidian',17,3),('Steel',12,6)]:
                    st.patch(mat, [[side(y+t,z+t*.055+v*h*scale,depth) for v in (-1,0,1)]
                                   for t,scale in [(-107,.4),(-97,1),(97,1),(107,.4)]],out)
            handles = []
        for y in handles:
            z = self.section(y)[3]-146
            st.patch('Obsidian', [[side(y+t, z+t*.065+v*dz, 4) for v in steps(-1,1,4)]
                                   for t,dz in [(-110,1),(-105,9),(-40,10),(31,10),(48,16),(106,16),(110,9),(99,1)]],out)
        st.patch('Satin', [[side(y,self.base+z,h) for h,z in [(-43,0),(0,6),(12,37),(6,55)]]
                           for y in steps(self.axles[0]+self.wells[0],self.axles[1]-self.wells[1],90)],out)

    def well_floor(self, y):
        return self.base

    def column_steps(self, y, low, high):
        return steps(0, 1, 32)
