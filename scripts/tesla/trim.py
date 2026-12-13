"""Hardware on the painted surfaces. The same evaluators place lenses and seams."""
from math import sin, cos, pi
from mathutils import Vector
from surface import steps, curve, mix, fade


class Trim:
    def __init__(self, body, sign):
        self.body, self.sign, self.st = body, sign, body.studio

    def reflect(self, p):
        return Vector((self.sign*p.x, p.y, p.z))

    def end(self, rear, q, z, h=3):
        return self.reflect(self.body.bumper(rear,q,z,h))

    def crown(self, s, v, h=3):
        return self.reflect(self.body.upper(s,v,h))

    def band(self, rear, mat, path, offset=4, n=48):
        rows = []
        for q in steps(path[0][0],path[-1][0],n):
            a,b = curve(path,q)
            rows.append([self.end(rear,q,z,offset) for z in steps(a,b,12)])
        self.st.patch(mat, rows, (0,1 if rear else -1,0))

    def side_hardware(self, *, repeater_lift=0, mirror_shift=0, mirror_lift=0, mirror_height=1):
        st, sign, body = self.st, self.sign, self.body
        _,_,a,_,_,_,door,_ = body.d.canopy
        st.group = 'badges'
        # Repeater camera, inlaid in the front wing.
        z = body.section(door)[-2]-55+repeater_lift
        st.patch('Obsidian', [[self.reflect(body.side(door+y,z+h,4)) for h in steps(lo,hi,4)]
                               for y,lo,hi in [(-221,-7,0),(-210,-27,5),(-175,-51,6),(-143,-45,7),
                                               (-65,-6,8),(-62,5,6)]],(sign,0,0))
        st.stroke('Steel',[self.reflect(body.side(door+y,z+2,7)) for y in (-206,-71)],3)
        st.group = 'mirrors'
        # Stalk and tapered mirror skull with a black lower bowl and silvered rear face.
        y, z = a+235+mirror_shift, body.section(a+210)[3]+53+mirror_lift
        edge = body.spec['mirrors']/2
        def p(x,f,h):
            return (sign*(edge+x), y+f, z+h*mirror_height)
        st.stroke('Obsidian',[p(-287,-90,-67),p(-209,-49,-54),p(-117,10,-34)],25,16)
        def ring(f,w,h,up):
            return [p(-112+w*cos(t),f-21*cos(t),up+h*sin(t)*(1-.25*cos(t))) for t in steps(0,pi*2,48)]
        for mat, start, stop in [('Enamel',0,25), ('Obsidian',24,49)]:
            st.patch(mat,[ring(*row)[start:stop] for row in [(-92,3,3,7),(-83,58,31,6),(-65,84,48,5),
                     (-40,101,58,4),(-10,111,61,3),(24,112,59,2),(35,110,56,1),(39,103,49,1)]],
                     (0,0,1 if start==0 else -1))
        st.patch('Obsidian', [ring(39,103,49,1),ring(36,95,42,1)],(0,1,0))
        st.patch('Steel',[ring(36,95,42,1),ring(38,.1,.1,1)],(0,1,0))

    def hood(self, start, end, badge):
        st = self.st
        st.group = 'badges'
        st.stroke('Shutline',[self.crown(start,v,1) for v in steps(0,.62,22)] +
                  [self.crown(y,v,1) for y,v in [(start+2,.66),(start+9,.71),(start+24,.75)]] +
                  [self.crown(y,mix(.75,1,(y-start-24)/(end-start-24))+.044*sin(pi*(y-start)/end),1)
                   for y in steps(start+25,end,70)],2.5)
        if badge:
            def tip(y, x):
                return self.crown(badge+y,x/self.body.section(badge)[2],5)
            st.stroke('Graphite',[tip(y,x) for x,y in [(0,19),(16,18),(28,16),(43,11)]],3)
            st.patch('Graphite',[[tip(y,x) for y in (lo,hi)] for x,lo,hi in
                     [(0,-23,4),(5,-6,11),(13,5,11),(32,5,8),(36,3,6)]],(0,0,1))

    def tailgate(self, height, base, plate, name=True, inset=0):
        st = self.st
        st.group = 'badges'
        def point(q,z):
            return self.end(True,q,z,3)
        st.stroke('Shutline', [point(q,base) for q in steps(0,.56,36)] +
                  [point(.56+.10*sin(t),base+53*(1-cos(t))) for t in steps(.01,pi/2,15)] +
                  [point(.66+.018*t,mix(base+54,height,t)) for t in steps(0,1,30)], 2.5)
        self.band(True,'Obsidian',[(0,plate-75,plate+75),(.267,plate-75,plate+75),(.28,plate-65,plate+65)],6+inset)
        self.band(True,'Graphite',[(0,plate-66,plate+66),(.262,plate-66,plate+66),(.27,plate-61,plate+61)],10+inset)
        if self.sign < 0 or not name:
            return
        # Individual strokes follow the curved hatch, including the separate Tesla crossbars.
        for i, glyph in enumerate([
            [[(-1,1),(1,1)],[(0,.55),(0,-1)]],
            [[(-1,1),(1,1)],[(-1,0),(.84,0)],[(-1,-1),(1,-1)]],
            [[(1,1),(-1,1),(-1,0),(1,0),(1,-1),(-1,-1)]],
            [[(-1,1),(-1,-1),(1,-1)]],
            [[(-1,1),(1,1)],[(-1,-1),(-1,0),(1,0),(1,-1)]]]):
            for path in glyph:
                st.stroke('Brushed',[self.end(True,(2-i)*.14-.022*x,height+12*z,3+inset) for x,z in path],2.7)

    def intake(self, lo, hi, reach):
        self.st.group = 'fascia'
        self.band(False,'Felt',[(0,lo,hi),(reach*.74,lo,hi),(reach*.88,lo,hi-9),
                                (reach,lo+1,lo+4)],5)
        for z in steps(lo+11,hi-13,4):
            self.band(False,'Graphite',[(0,z,z+4),(reach*(1-.16*(z-lo)/(hi-lo)),z,z+4)],10,26)

    def diffuser(self, bottom, top):
        self.st.group = 'fascia'
        self.band(True,'Graphite',[(0,bottom,top),(.61,bottom,top),(.71,bottom,top-21),
                                   (.81,bottom,bottom+5)],7)
        self.band(True,'Ruby',[(.39,top-19,top-16),(.44,top-32,top-13),(.64,top-34,top-15),
                               (.70,top-35,top-31)],12)
        self.band(True,'Felt',[(0,bottom,bottom+44),(.68,bottom,bottom+27),(.766,bottom,bottom+3)],11)

    def swept_light(self, path):
        self.st.group = 'headlights'
        for mat, low, high, inset, h in [('Obsidian',0,1,0,4),('Steel',.32,.81,.11,7),
                                         ('Graphite',.32,.77,.15,10),('Ice',.14,.24,.075,13)]:
            rows = []
            for v in steps(path[0][0]+inset, path[-1][0]-inset, 56):
                lo, hi = curve(path,v)
                turn = fade((v-path[-1][0]+.34)/.28) if mat=='Ice' else 0
                rows.append([self.crown(mix(lo,hi,t+.53*turn),v,h)
                             for t in steps(low,high,9)])
            self.st.patch(mat, rows, (0,-1,1))
        for v in [.96,1.14,1.37,1.6]:
            lo, hi = curve(path,v)
            self.st.stroke('Steel',[self.crown(mix(lo,hi,t),v,13) for t in steps(.38,.72,7)],5)

    def return_lens(self, mat, offset, high, low, reach):
        # Short facets around the corner keep the light out of the quarter panel.
        edge = self.body.end
        rows = [[self.reflect(self.body.side(y, mix(high-3,low,u)* (1-v)+high*v,offset*.50))
                 for v in steps(0,1,10)] for u,y in zip(steps(0,1,18),steps(edge-reach,edge,18))]
        for q in steps(1,.94,12):
            rows.append([self.end(True,q,z,offset) for z in steps(low,high,10)])
        self.st.patch(mat,rows,(self.sign,1,0))


def cladding(body, sign):
    t = Trim(body, sign)
    st = body.studio
    st.group = 'coachwork'
    for y, radius, well in zip(body.axles, body.radii, body.wells):
        rows = []
        for angle in steps(0,pi,70):
            rows.append([t.reflect(body.side(y-r*cos(angle),radius+r*sin(angle),7))
                         for r in steps(well-4,well+33,6)])
        for i,d in [(0,-1),(-1,1)]:
            x = y+d*well
            row = [t.reflect(body.side(x+d*r,body.bottom(x),7)) for r in steps(-4,33,6)]
            rows.insert(0,row) if i==0 else rows.append(row)
        st.patch('Graphite',rows,(sign,0,0))
    st.patch('Graphite',[[t.reflect(body.side(y,body.base+z,14)) for z in steps(26,112,6)]
                          for y in steps(body.axles[0]+body.wells[0],body.axles[1]-body.wells[1],72)],(sign,0,0))


def signature(t, front, rear, duct):
    """Palladium chrome spear, corner ducts, rear light reflectors and inset garnish."""
    t.st.group = 'fascia'
    t.band(False,'Obsidian',[(0,front-78,front+10),(.115,front-35,front+6),(.45,front-8,front+4),
                              (.54,front+1,front+3)],8)
    t.band(False,'Brushed',[(0,front-21,front-13),(.068,front-31,front-22),(.117,front-29,front-25)],14)
    t.band(False,'Brushed',[(0,front-69,front-25),(.016,front-41,front-26),(.055,front-33,front-31)],16)
    t.band(False,'Obsidian',[(.65,duct-30,duct-26),(.735,duct-57,duct+36),(.85,duct-67,duct+48),
                              (.90,duct-74,duct+26),(.935,duct-78,duct-73)],7)
    t.band(False,'Steel',[(.718,duct+7,duct+11),(.828,duct+22,duct+31),(.89,duct+19,duct+24)],12)
    t.band(True,'Obsidian',[(0,rear-39,rear+18),(.56,rear-36,rear+19),(.67,rear-30,rear+17)],6)
    t.band(True,'Obsidian',[(.48,rear-22,rear+5),(.57,rear-70,rear+39),(.825,rear-82,rear+48),
                            (.985,rear-100,rear+23),(1,rear-81,rear+13)],8)
    t.band(True,'Ruby',[(.51,rear-10,rear+2),(.59,rear-19,rear+28),(.84,rear-20,rear+31),
                        (.985,rear-29,rear+8)],12)
    t.band(True,'Stop',[(.55,rear+6,rear+11),(.8,rear+12,rear+24),(.985,rear-14,rear+4)],16)
    t.band(True,'Ruby',[(.565,rear-49,rear-45),(.66,rear-62,rear-40),(.95,rear-77,rear-50),
                        (.985,rear-69,rear-34)],12)
    t.return_lens('Obsidian',10,rear+6,rear-115,272)
    t.return_lens('Ruby',14,rear-2,rear-85,231)
    t.return_lens('Stop',18,rear-9,rear-31,164)
