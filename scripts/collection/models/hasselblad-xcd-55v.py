"""XCD 2,5/55V. Manual focus with the engraved distance window exposed.
Lens cross-section and markings derived from the official XCD 55V photos.
The coloured crowns are a visual reconstruction, not optical design data.
"""


def marks(y,r):
    distances=['0,45','0,5','0,6','0,7','0,8','1','1,2','1,5','2','3','7','∞','m']
    feet=['1,5','1,7','2','2,5','3','4','5','7','10','25','ft']
    for names,angles,dy,finish in [
        (distances,[59,45,25.7,12.53,2.91,-10.22,-18.37,-25,-31.76,-39.04,-48.31,-53.07,-64.35],1.317,'ink'),
        (feet,[57.15,42.3,24.3,6.03,-5.004,-18.59,-25.7,-33.27,-38.55,-46.34,-64.35],-1.29,'mark')
    ]:
        for t,a in zip(names,angles):
            if t=='∞':
                around('Infinity',y+dy,r+.035,a)
                cord('Loop',[(.49*sin(2*v),1.26*sin(v),0) for v in steps(0,tau,41)[:-1]],.094,m['ink'],6,True)
                end()
            else:
                legend(t,y+dy,r,a,.423 if t=='1' else .923*len(t)+.34,2.03,90,finish)


def field_scale(y,r):
    group('Depth of field')
    barrel_tick(y+3.838,r,0,7.21,.539,'mark')
    legend('2,5',y+9.488,r,0,3.69,2.13)
    for side in [-1,1]:
        for i,(v,b,outer) in enumerate(zip(['5,6','8','11','16','22','32'],
                                         [1.72,3.71,5.96,8.18,15.34,22.6],
                                         [7.41,15.14,22.93,31.16,39.44,47.83])):
            legend(v,y+9.474,r,side*outer,1.201*len(v)+.424,2.06)
            path=[]
            start=1.54+(5-i)*.108
            for t in steps(0,1,21):
                angle=radians(side*mix(b,outer if i else 2.94,t))
                y1=y+start+(6.42-start)*t
                path.append(((r+.031)*sin(angle),y1,(r+.031)*cos(angle)))
            if not i:
                # The innermost range line wraps the central index.
                for t in steps(0,1,9):
                    a=radians(side*(2.94-.796*t))
                    path.append(((r+.031)*sin(a),y+6.42+.54*t,(r+.031)*cos(a)))
                a=radians(side*3.42)
                path.append(((r+.031)*sin(a),y+7.41,(r+.031)*cos(a)))
            else:
                path.append((path[-1][0],y+7.41,path[-1][2]))
            path.insert(0,(path[0][0],y+.263,path[0][2]))
            cord('Depth indication',path,.102,m['ink'],7)
    end()


def prime_optics():
    group('Nine element study')
    acoating((0,12.89,0),22.14,6.3,'front')
    acoating((0,14.24,0),22.11,-4.22,'optical',B)
    shell('Sleeve',11.15,15.69,22.54,21.63,'baffle',.198)
    lathe('Funnel',zero,[(22.43,14.91),(22.49,25.42),(16.32,25.4),
                         (16.71,19.64),(19.23,16.91),(21.64,14.89)],m['baffle'],B,212)
    for j in range(5):
        y=15.36+j*.943
        r=21.45-j*.931
        shell('Reflection ring',y,y+.56,r+.28,r-.596,'trim' if j!=3 else 'emerald',.119,145)
    acoating((0,20.02,0),17.343,4.3,'optical',F,-.51)
    acoating((0,24,0),17.33,-1.47,'rear',B)
    for y,r,k in [(26.09,14.99,1.43),(31.39,11.51,.85),(34.71,10.76,1.82)]:
        shell('Front carrier',y-1.39,y+2.96,18.14,r-.31,'baffle',.23,178)
        shell('Reflection band',y-1.263,y-.856,r,r-.697,'indigo' if y>30 else 'emerald',.127,155)
        acoating((0,y,0),r,k,'optical')
    shell('Seat',37.41,48.64,19.29,10.71,'baffle')
    shutter_tube(41.22,15.71,7.21)
    disc('Pupil',(0,47,0),10.861,.222,m['inner'],F,.101,160)
    for y,r,sag in [(48.12,10.01,1.01),(53.21,11.27,2.46),(63.82,14.41,1.07)]:
        acoating((0,y,0),r,sag,'optical',B)
        shell('Rear carrier',y-1.11,y+.13,19.73,r-.16,'baffle',.098,153)
    shell('Baffle',53.31,64.62,19.44,14.21,'baffle',.171)
    acoating((0,69.93,0),18.932,4.81,'rear',B)
    acoating((0,65.98,0),18.93,-3.53,'optical')
    end()


def model(variant):
    xcd_finishes()
    group('XCD 2,5/55V',(0,0,38))
    xcd_filter(37.56,36,22.15,'2,5/55','Ø72mm',13.01)
    shell('Focus track',6.39,67.55,36.01,30.13,'trim',.143)
    shell('Name band',3.57,24.27,37.852,35.64,'tube',.201,309)
    xcd_label(13.15,37.852,'V','55')
    h_grip(24.67,36.61,38,48,2)
    shell('Distance sleeve',36.52,42.93,36.724,35.67,'tube',.196,307)
    marks(39.766,36.724)
    shell('Fixed index',43.04,55.245,37.85,35.93,'tube',.201,290)
    field_scale(43.06,37.85)
    h_grip(55.56,62.789,38,48,1)
    shell('Lower collar',62.89,66,37.86,35.29,'tube',.135,306)
    barrel('Shoulder',[(66.06,37.71),(66.39,37.732),(66.703,37.65),(67.066,37.56),
                       (69.39,36.66),(70.11,36.52),(70.41,36.17)],30,'tube')
    prime_optics()
    xcd_mount(72)
    end()
