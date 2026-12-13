"""Tyre bead, grooves, disc, hub and swept wheel covers."""
from math import sin, cos, pi
from surface import steps


def wheels(body):
    studio = body.studio
    for i, (y, radius) in enumerate(zip(body.axles, body.radii)):
        width, _, inch = body.spec['tires'][i]
        rim, w = inch*12.7, width/2
        for sign in [-1, 1]:
            studio.group = ('front' if not i else 'rear')+('-left' if sign < 0 else '-right')
            x = body.spec['track'][i]/2

            def point(r, d, a):
                return (sign*(x+d), y+r*cos(a), radius+r*sin(a))

            def lathe(mat, profile, count=body.wheel_segments):
                studio.patch(mat, [[point(r, d, t) for t in steps(0,2*pi,count)]
                                   for r, d in profile][::sign])

            profile = [(rim-9,-.80*w),(rim+4,-.91*w),(rim+31,-w),(radius-31,-w),(radius-10,-w+10),
                       (radius-2,-w+21)]
            for k in [-.57,-.20,.20,.57]:
                profile.extend([(radius-1,k*w-6),(radius-9,k*w-4),(radius-9,k*w+4),(radius-1,k*w+6)])
            lathe('Rubber',profile+[(radius,w-25),(radius-3,w-15),(radius-11,w-6),(radius-20,w-2),
                                    (radius-33,w),(rim+32,w-1),(rim+18,w-4),(rim+6,w-9),(rim-9,w-10)])
            for r, d in [(radius-29,w-1),(rim+29,w-1)]:
                lathe('Rubber', [(r+2,d-1),(r,d+1),(r-2,d-1)])
            lathe('Obsidian', [(rim-10,-.85*w),(rim-3,w-8),(rim-16,w-8),(rim-20,0),(1,0)])
            lathe(body.rim_finish, [(rim+7,w-12),(rim+6,w-6),(rim+2,w-5),(rim-3,w-7)])
            lathe('Steel',[(rim*.69,w-45),(rim*.68,w-41),(75,w-41),(72,w-33),(1,w-33)])
            lathe('Satin',[(51,w-35),(49,w-7),(41,w-3),(1,w-2)],56)
            body.d.spokes(studio,point,rim,w,sign)
            if getattr(body.d,'centre_cap',False):
                continue
            for j in range(5):
                a = 2*pi*j/5
                studio.stroke('Steel',[point(29,w-2,a),point(29,w+1,a)],5)
            lathe('Obsidian', [(24,w-1),(22,w+2),(1,w+2)], 42)
            studio.stroke('Brushed',[(sign*(x+w+3),y+u,radius+z) for u,z in
                                     [(-14,7),(-6,9),(0,7),(6,9),(14,7)]],1.8)
            studio.stroke('Brushed',[(sign*(x+w+3),y,radius+z) for z in [7,-11]],1.7)
    studio.group = 'coachwork'
