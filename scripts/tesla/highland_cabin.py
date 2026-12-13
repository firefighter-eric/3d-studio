"""Dark cabin visible through the Highland daylight openings. Dimensions in mm."""
from math import sin, cos, pi, copysign
from mathutils import Vector
from surface import steps


def cabin(body):
    st = body.studio
    st.group = 'coachwork'

    def rounded(v):
        return copysign(abs(v)**.53,v)

    def pad(x, y, z, width, depth, height, lean=0, material='Leather'):
        rings = []
        for t,ratio in [(-1,.01),(-.99,.76),(-.89,.94),(-.65,1),(.54,.99),(.85,.90),(.97,.72),(1,.01)]:
            rings.append([(x+width*ratio*rounded(cos(a)), y+lean*t+depth*ratio*rounded(sin(a)), z+t*height)
                          for a in steps(0,2*pi,20*body.density)])
        st.patch(material,rings)

    pad(0,2430,274,683,1010,50,material='Felt')
    pad(0,3200,565,651,234,105)
    pad(0,3460,772,651,82,241,86)
    pad(0,3520,1040,115,72,66)
    pad(0,3880,983,683,370,34,material='Alcantara')
    pad(0,2230,597,111,453,54,material='Alcantara')
    for sign in (-1,1):
        x = sign*397
        pad(x,2130,492,239,247,87)
        pad(x,2365,784,218,81,278,84)
        # Independent shoulder bolsters, inset head restraint and piping.
        for edge in (-1,1):
            pad(x+edge*177,2291,770,51,84,223,78)
        pad(x,2490,1096,114,78,126,25)
        pad(x,3480,1075,115,76,104,26)
        st.stroke('Alcantara',[(x+111*sign,2484+46*t,1096+106*t) for t in steps(-1,1,8)],2)
        st.patch('Alcantara', [[(sign*w,y,body.section(y)[3]-dz) for w,dz in
                  [(803,11),(764,13),(717,39),(694,220),(655,566)]]
                  for y in steps(1370,3810,26)],(-sign,0,0))
        for a,b in ((1390,2540),(2730,3550)):
            st.stroke('Leather',[(sign*699,y,body.section(y)[3]-145) for y in steps(a,b,15)],27,10)
        st.patch('Alcantara',[[Vector((sign*(p.x-20),p.y,p.z-14)) for v in steps(1,1.29,4) for p in [body.upper(y,v)]]
                               for y in steps(1440,3950,47)],(-sign,0,-1))

        # Curved cushion piping, rear shoulder belts and centre display bezel.
        for depth in (-1,1):
            st.stroke('Alcantara',[(x+depth*133,2214+72*t,788+221*t) for t in steps(-1,1,17)],2.2,6)
        st.patch('Alcantara',[[(sign*(u+h),y,z) for h in (-23,23)]
                 for u,y,z in [(667,2665,1228),(655,2630,1174),(622,2450,906),(604,2190,535)]],(sign,0,0))
        st.patch('Alcantara',[[(sign*(u+h),y,z) for h in (-22,22)]
                 for u,y,z in [(646,3608,1121),(622,3426,967),(415,3283,790),(207,3155,581)]],(sign,0,0))
    pad(0,2688,584,96,14,66,17,'Graphite')
    pad(0,2698,584,88,8,58,17,'Obsidian')

    # Dashboard with full width slot and floating centre display.
    st.patch('Alcantara',[[(x,y+.00019*x*x,z-.000036*x*x) for y,z in
              [(1230,869),(1260,899),(1440,922),(1580,920),(1620,911),(1626,896),
               (1615,870),(1614,814),(1540,740),(1320,520)]] for x in steps(-735,735,36)],(0,1,1))
    st.stroke('Satin',[(x,1624+.00019*x*x,875-.000036*x*x) for x in steps(-712,712,34)],6)
    for y,mat,w,h in [(1731,'Graphite',176,109),(1741,'Obsidian',170,103)]:
        pad(0,y,874,w,10,h,-21,mat)
    # Steering column, rim, spokes, horn pad and the camera pod at the header.
    def steer(u,v,d=0):
        return (-392+u,1855-.37*v+d,848+.927*v+.37*d)
    st.stroke('Alcantara',[steer(0,0,-263),steer(0,0)],42,12)
    st.stroke('Leather',[steer(177*cos(t),169*sin(t)) for t in steps(0,2*pi,64)],17,12)
    for angle in [0,pi,1.5*pi]:
        st.stroke('Graphite',[steer(r*cos(angle),r*sin(angle)) for r in [44,164]],18,8)
    pad(-392,1859,847,81,30,68,-22,'Alcantara')
    pad(0,2115,1258,98,104,36,68,'Alcantara')
    st.stroke('Obsidian',[(0,2090,1285),(0,2014,1204)],16)
    pad(0,2014,1207,119,27,34,0,'Obsidian')
