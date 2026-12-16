"""Graphite X2D II 100C. X forward registration surface at Y = 12.13.
Both displays, the folded hinge, the handgrip and the prism-shaped brow
are separate assemblies. Optical internals are photographic proxies.
"""
CX,CZ,SEAT=21.48,45.82,12.13


def finishes():
    photographic_finishes('Medium format sensor')
    m.update({
        'graphite':paint('Graphite grey','444449',.392,.428,.32),
        'orange':paint('Shutter orange','fc9119',.251,.59,.089,glow=.18,coat=.197),
        'rgb':paint('Focus sensor','18253a',.085,.217,coat=.7),
        'screen':paint('OLED','0f0f10',.225,.113,glow=.31,coat=.21),
        'lit':paint('Active text','eeeff4',.471,.05,glow=.61),
        'dim':paint('Dividers','58575c',.435,.03,glow=.31),
        'button':paint('Soft control','222228',.517,.047,.138),
    })


def x_mount():
    group('X system',(CX,SEAT,CZ))
    lathe('Chamfer',zero,[(41.15,-11.3),(41.17,-10.21),(40.94,-9.56),(37.44,-1.91),
                         (37.04,-1.36),(36.84,-1.28),(31.5,-1.34),(31.5,-11.25)],m['mag'],F,291)
    ring('Joint',(0,1.27,0),37.11,30.88,.58,m['gap'],F,.237,230)
    ring('Ground face',(0,.627,0),36.49,31.24,1.254,m['silver'],F,.215,312)
    ring('Outer fillet',(0,.043,0),36.42,36.21,.131,m['edge'],F,.056,308)
    for i in range(9):
        ring('Turning marks',(0,.005,0),31.61+.46*i,31.57+.46*i,.04,m['steel'],F,.014,251)
    for i,a in enumerate([54,126,194,270,346]):
        x,z=33.71*cos(radians(a)),33.71*sin(radians(a))
        screw((x,.159,z),F,1.46,True,i*33.65)
    disc('Index',(0,1,29.35),.91,2.19,m['dot'],F,.32,67)
    disc('Latch',(24.61,-.31,-22.73),1.37,1.47,m['silver'],F,.31,59)
    for j,(a,b) in enumerate([(11,73),(113,183),(237,317)]):
        arc_band('Lug',(0,2.21,0),F,31.94,30.09,.86,a,b,m['strap'],.127)
        arc_band('Guide',(0,3.34,0),F,31.67,30.16,.91,a-7,b-5,m['alloy'],.096)
    ring('Well',(0,13.18,0),34.07,31.38,23.71,m['flat'],F,.278,224)
    for i in range(8):
        ring('Light baffle',(0,5+i*1.95,0),31.49,30.1,.68,m['black'],F,.229,177)
    for s in [-1,1]:
        panel('Curtain track',(0,18.94,s*20.03),47.08,6.21,2.08,7.31,m['hard'],.59,F)
        panel('Sensor surround',(s*25.76,18.94,0),6.55,31.82,1.59,8.16,m['hard'],.49,F)
    arc_band('Lower baffle',(0,9.43,0),F,31.63,23.04,7.39,231,309,m['hard'],.423)
    arc_band('Socket',(0,5.67,0),F,27.31,23.21,1.97,245,295,m['gap'],.652)
    for a in steps(250,290,8):
        x,z=25.22*cos(radians(a)),25.22*sin(radians(a))
        disc('Pogo holder',(x,4.76,z),.929,.793,m['alloy'],F,.21,39)
        disc('Contact',(x,4.23,z),.628,1.27,m['contact'],F,.413,53)
    optical_stack(0,0,18.63,43.8,32.9)
    end()


def logo_type(pos,axis,width,mat,roll=0):
    group('Print',pos,frame(axis,roll))
    for i,c in enumerate('HASSELBLAD'):
        a=width/10
        obj=lettering(c,((i-4.5)*a,0,0),a*.609,a*.648,mat,T,0,True)
        obj.data.shear=.29
    end()


def chassis():
    group('Monocoque')
    # Section changes are concentrated along the shoulder chamfers. The
    # front of the prism is a single sloped plane under the wordmark.
    rows=[]
    table=[(0,-63.34,65.64,25.58,53.22,2.51),(.56,-65.14,68.36,23.11,55.71,3.34),
           (2.38,-66.11,70.07,22.27,56.71,3.64),(4.55,-67.52,70.68,22.17,56.96,4.21),
           (6.1,-67.91,70.84,22.06,57.16,4.34),(67.38,-68.21,70.84,22.06,57.16,4.34),
           (86.03,-68.11,70.84,22.06,57.16,4.34),(88.91,-67.11,70.63,22.06,57.06,4.04),
           (89.98,-66.82,69.29,22.31,56.66,3.67),(90.43,-66.15,67.97,23.43,55.71,3.41)]
    for z in samples([k[0] for k in table],5):
        l,r,f,b,radius=profile(table,z)
        rows.append([(x+(l+r)*.5,y+(f+b)*.5,z) for x,y in outline(r-l,b-f,radius,25)])
    housing=sections('Shell',rows,m['graphite'])
    plate=panel('Mount plate',(CX,22.09,CZ),87.13,80.63,8.32,3.04,m['mag'],.785,F,steps=28)
    rim=panel('Plate seam',(CX,22.42,CZ),87.67,81.19,8.36,2.49,m['gap'],.67,F,steps=24)
    bit=disc('Box recess',(CX,17,CZ),32.16,39,m['gap'],F,.22,255)
    for obj in [housing,plate,rim]:
        recess(obj,bit)
    recess(housing,panel('Recess for foot',(-.22,39.28,-.64),122.86,28.14,4.31,3.25,m['gap'],.133,D))
    for x,mat in [(-14.78,'rgb'),(58.11,'glass')]:
        disc('Window bezel',(x,20.51,78.24),3.11,.59,m['gap'],F,.257,85)
        disc('Front sensor',(x,20.32,78.24),2.89,.49,m[mat],F,.233,89)
        disc('Pupil',(x,20.1,78.24),1.28,.43,m['finder'],F,.211,78)
    panel('Ranging aperture',(-30.17,22.02,80.31),11.62,8.06,1.32,.63,m['border'],.293)
    panel('Filter',(-30.17,21.74,80.31),11.01,7.52,1.17,.32,m['glass'],.143)
    for x,mat,rad in [(-13.97,'paint',3.14),(57.02,'silver',3.62)]:
        ring('Button skirt',(x,20.39,13.18),4.41,rad-.42,1.67,m['gap' if x<0 else 'steel'],F,.31)
        disc('Button',(x,19.48,13.18),rad,2.13,m[mat],F,1.04,94)
        if x>0:
            disc('Cap',(x,18.51,13.18),rad-.88,.47,m['strap'],F,.22,89)
    end()


def top_shell():
    group('Finder and brow',(CX,0,0))
    keys=[(86.96,96,22.07,57.01,4.34),(89.43,90.53,22.8,56.51,4.76),
          (90.68,82.81,23.51,55.95,4.91),(92.55,78.82,25.15,55.31,5.45),
          (97.33,71.22,29.26,54.68,5.49),(99.47,68.94,31.13,54.21,5.69),
          (100.29,66.52,32.05,53.41,5.39),(100.56,64.77,33.31,52.69,5.25)]
    rows=[]
    for z in samples([p[0] for p in keys],6):
        w,f,b,r=profile(keys,z)
        f=25.15+(z-92.55)*.861 if 89.41<z<99.61 else f
        rows.append([(x,y+(b+f)/2,z) for x,y in outline(w,b-f,r,19)])
    sections('Shoulder chamfer',rows,m['graphite'])
    logo_type((0,27.019,94.81),(0,-1,.861),49.54,m['black'])
    panel('Back cap',(0,52.1,88.43),51.29,24.71,5.21,22.88,m['mag'],1.41,T,steps=18)
    panel('Accessory plate',(0,44.41,100.34),52.43,24.84,4.62,2.47,m['hard'],.77,T)
    hotshoe((0,47.76,101.99))
    panel('Shoe cover',(0,48.33,104.66),15.24,18.9,1.29,2.19,m['pad'],.54,T)
    for i in range(4):
        panel('Grip rib',(0,46.11+1.83*i,105.73),9.13,.41,.21,.29,m['mag'],.132,T)
    lettering('X2D II 100C',(-5.34,47.28,105.804),13.62,1.26,m['grey'],T,90)
    panel('EVF housing',(0,60.92,86.41),51.71,26.71,3.98,22.51,m['hard'],1.39,B,steps=16)
    panel('Frame',(0,71.13,86.41),51.91,26.81,3.99,3.67,m['paint'],1.66,B,steps=24)
    contours=[(70.92,51.83,26.86,3.93),(73.66,51.61,26.39,3.97),(74.74,50.32,25.61,3.38),
              (75,48.47,24.02,2.98),(74.98,39.48,20.88,2.98),(74.68,33.78,19.84,2.56),
              (74.11,27.38,18.21,2.04),(72.13,22.18,16.97,1.66)]
    sections('Eyecup',[[(-x,y,z+86.41) for x,z in outline(w,h,r,24)] for y,w,h,r in contours],m['button'],False)
    panel('Light trap',(0,72.62,86.41),22.29,16.42,1.71,1.09,m['border'],.49,B)
    panel('Ocular',(0,73,86.41),20.36,14.57,1.56,.84,m['finder'],.36,B)
    cushion('Glass',(0,73.26,86.41),(8.63,.636,6.25),m['finder'],(.63,.74),n=88,bands=45)
    panel('Proximity window',(-16.53,74.88,86.41),4.51,6.63,1.48,.238,m['glass'],.113,B)
    end()


def controls():
    group('Handgrip')
    keys=[(.43,-66.21,-41.47,4.73,61.21,10.61),(1.03,-67.63,-40.16,2.95,62.13,11.56),
          (3.14,-68.87,-39.71,1.21,63.49,12.51),(5.74,-69.31,-39.36,.68,64.03,13.41),
          (25.27,-70.21,-38.17,.33,65.06,14.11),(48.18,-70.92,-37.98,.68,65.65,14.46),
          (61.44,-70.92,-38.34,.86,65.87,14.89),(70.97,-70.92,-38.24,.32,65.96,15.54),
          (75.41,-70.92,-38.23,.18,66.33,15.58),(87.37,-70.92,-38.23,0,66.33,15.58),
          (88.86,-70.42,-38.68,.42,65.81,15.44),(90.49,-69.01,-39.97,1.39,64.43,14.34)]
    for a,b,mat in [(.43,5.79,'graphite'),(5.78,6.08,'gap'),(6.05,73.14,'grip'),(73.11,73.37,'gap'),(73.34,90.49,'graphite')]:
        rows=[]
        for z in samples([a]+[p[0] for p in keys if a<p[0]<b]+[b],5):
            l,r,f,v,t=profile(keys,z)
            row=[]
            for u,w in outline(r-l,v-f,t,22):
                y=w+.5*(f+v)
                x=u+.5*(l+r)+4.27*soft((y-35)/16)*soft((u-6)/9)
                row.append((x,y,z-soft((z-74)/13)*4.61*soft((22-y)/22)))
            rows.append(row)
        band=sections('Grip',rows,m[mat])
    panel('Front return',(-36.46,22.49,39.31),18.53,67.18,3.26,6.64,m['grip'],2.44,F)
    panel('Rear return',(-34.1,56.02,39.03),21.01,66.45,3.67,5.12,m['grip'],2.03,B)
    for y,z,axis,k in [(0,77.65,F,1),(66.33,79.86,B,-1)]:
        recess(band,panel('Wheel opening',(-54.52,y+2.51*k,z),19.61,5.47,1.39,9.53,m['gap'],.407,axis))
        panel('Shadow',(-54.52,y+6.06*k,z),19.41,5.37,1.44,2.12,m['gap'],.756,axis)
        knurl((-54.52,y+11.27*k,z),T,11.27,3.77,68,'pad',0,.398)
    group('Release',(-52.49,12.21,88.05),Matrix.Rotation(radians(16),3,'X'))
    disc('Rest',zero,7.18,1.46,m['mag'],T,.69,110)
    ring('Spigot',(0,0,.59),6.17,4.94,.56,m['gap'],T,.233)
    lathe('Shutter',zero,[(5.71,.38),(5.71,.94),(5.51,1.13),(4.89,1.29),
                          (3.44,1.43),(2.34,1.471),(.47,1.479)],m['orange'],T,151,False)
    lettering('H',(0,0,1.501),3.36,3.18,m['black'],T,180,True).data.shear=.31
    end()
    for i,(x,y,rad) in enumerate([(-57.31,57.11,3.94),(-29.49,30.47,3.33),(-39.61,30.47,3.33)]):
        disc('Rebate',(x,y,90.54),rad+.89,.71,m['gap'],T,.34)
        disc('Cap',(x,y,90.88),rad,1.12,m['button'],T,.51,85)
        if i==2:
            for j,l in enumerate(['ISO','WB']):
                lettering(l,(x,y-1.16+j*2.39,91.451),3.58,1.79,m['ink'],T,180)
        elif i:
            lettering('M',(x,y,91.451),2.42,2.54,m['ink'],T,180)
        else:
            arc_band('Power',(x,y,91.477),T,1.61,1.28,.083,301,599,m['ink'],.028)
            panel('Power line',(x,y-1.36,91.477),.35,1.39,.15,.081,m['ink'],.036,T)
    for z,l,w,h in [(42.39,'X2D II',11.47,3.47),(47.36,'HANDMADE',10.67,1.16),(49.49,'IN SWEDEN',10.13,1.11)]:
        lettering(l,(-34.94,z,90.477),w,h,m['black'],T,180)
    end()


def displays():
    group('Folding monitor')
    panel('Recess',(22.13,57.02,38.41),91.27,69.67,3.37,2.43,m['gap'],.94,B)
    panel('Frame',(22.13,58.61,38.41),90.52,69.13,3.28,4.05,m['hard'],1.39,B,steps=22)
    for x in [47.6,-3.92]:
        disc('Pivot',(x,57.89,8.13),1.91,15.57,m['paint'],R,.411,68)
    panel('Glass',(24.89,60.39,38.47),81.33,67.43,2.49,1.31,m['border'],.509,B,steps=23)
    logo_type((24.89,61.063,9.51),B,38.52,m['mag'])
    group('Information display',(24.89,61.052,41.74),frame(B))
    face('Screen',zero,73.16,54.88,.311,m['screen'],T)
    for y in [24.13,15.49,-17.91]:
        face('Rule',(0,y,.011),73.11,.093,.034,m['dim'],T)
    for x in [-29.91,-20.42,-10.65,19.21]:
        face('Separator',(x,19.81,.011),.118,8.63,.051,m['dim'],T)
    face('Active AF',(-25.21,19.81,.012),8.02,4.16,.13,m['lit'],T)
    for t,x,y,w,h,color in [
      ('100%',28.76,25.81,5.11,1.58,'lit'),('A',-33.39,20.91,2.29,2.03,'lit'),
      ('WB',-33.39,18.52,3.67,1.52,'lit'),('AF C',-25.21,19.87,6.71,2.72,'gap'),
      ('[   ]',-15.29,19.87,5.84,3.59,'lit'),('AUTO',23.06,21.09,5.34,1.49,'lit'),
      ('ISO',23.06,18.62,4.68,1.84,'lit'),('50',30.58,19.93,7.94,4.98,'lit'),
      ('f/',-33.93,8.81,4.81,3.96,'lit'),('2.5',-19.39,7.22,20.63,9.06,'lit'),
      ('2000',16.79,7.15,34.16,9.08,'lit'),('AF-L',-29.38,-6.41,6.42,1.97,'lit'),
      ('HDR',-19.21,-6.41,6.11,1.97,'dim'),('-8.7',-32.25,-10.29,5.76,1.54,'lit'),
      ('EV',-11.27,-14.41,3.02,1.86,'lit'),('13.7',-4.76,-14.35,7.31,2.67,'lit'),
      ('M',-31.11,-22.16,3.42,3.45,'lit'),('[ 4795 ]',22.59,-22.11,14.28,3.16,'lit'),
      ('SSD',33.23,-21.16,3.49,1.51,'orange'),('CFe',33.23,-23.19,3.39,1.48,'dim')]:
        lettering(t,(x,y,.042),w,h,m[color],T,0,h>2.51)
    ring('Status ring',(-24.62,-22.16,.033),2.14,1.79,.04,m['lit'],T,.017,64)
    disc('Mode',(-24.62,-22.16,.033),1.41,.036,m['lit'],T,.015)
    disc('Tab',(0,25.73,.03),.42,.028,m['lit'],T,.012,32)
    face('Battery',(33.14,25.81,.018),3.12,1.49,.13,m['lit'],T)
    for j in range(21):
        face('Exposure',(-34.76+j*.91,-14.45,.026),.207,1.53 if j%5==0 else .89,.11,m['lit'],T)
    end()
    for j in range(4):
        z=63.75-j*14.85
        panel('Key socket',(-19.29,60.51,z),4.57,13.32,1.08,.71,m['gap'],.35,B)
        panel('Key',(-19.29,60.77,z),4.19,12.85,.93,1.19,m['button'],.48,B)
        if j==0:
            mesh('Play',[(-18.54,61.41,z+1.26),(-18.54,61.41,z-1.26),(-20.67,61.41,z)],[(0,1,2)],m['ink'],False)
        if j==1:
            ring('Select',(-19.29,61.407,z),1.14,.91,.073,m['ink'],B,.028,47)
        if j==2:
            lettering('X',(-19.29,61.411,z),2.14,2.07,m['ink'],B)
        if j==3:
            for k in range(3):
                panel('Menu',(-19.29,61.391,z+.63*(k-1)),2.32,.164,.08,.07,m['ink'],.026,B,0,4,2)
    disc('Activity LED',(-19.29,60.65,7.77),1.23,.64,m['finder'],B,.31,57)
    end()
    group('Shoulder LCD',(-54.73,36.96,90.54),frame(T,180))
    panel('Mask',zero,23.34,23.14,1.11,.41,m['border'],.2,T)
    face('LCD',(0,0,.216),22.09,21.93,.66,m['screen'],T)
    for t,x,y,w,h in [('AUTO',-8.28,8.61,3.46,1.13),('ISO',-8.28,7.05,3.48,1.21),
                       ('50',-4.12,7.97,4.11,2.64),('f/2.5',-5.15,2.91,9.15,3.21),
                       ('2000',3.16,-2.67,12.19,3.38),('M',-8.26,-8.07,2.57,2.48),
                       ('4795',5.79,-8.07,6.88,1.76)]:
        lettering(t,(x,y,.249),w,h,m['lit'],T,0,h>2.42)
    face('Battery',(7.19,7.94,.24),2.36,1.42,.14,m['lit'],T)
    for y in [-5.86,5.51]:
        face('Separator',(0,y,.231),22.08,.071,.024,m['dim'],T)
    end()


def details():
    group('Rear controls')
    for i in range(4):
        for j in range(2):
            disc('Speaker',(59.11-i*2.18,57.21,79.24+j*2.21),.673,.259,m['gap'],B,.12,38)
    for label,x in [('AE-L',-11.02),('AF-D',-21.67)]:
        disc('Socket',(x,57.21,81.62),4.14,.991,m['gap'],B,.38)
        disc('Cap',(x,57.77,81.62),3.27,1.51,m['button'],B,.72,84)
        lettering(label,(x,58.56,81.62),4.42,1.65,m['grey'],B)
    for z,r in [(56.41,5.21),(36.97,4.43)]:
        disc('Socket',(-30.96,58.43,z),r+.97,1.81,m['gap'],B,.846,91)
        disc('Selector',(-30.96,59.39,z),r-.22,3.42,m['button'],B,1.58,93)
    for i in range(8):
        ring('Ridge',(-30.96,61.11,56.41),.43+i*.398,.23+i*.398,.156,m['hard'],B,.065,69)
    end()
    group('Body details')
    for s in [-1,1]:
        n=(s,0,0)
        disc('Lug stem',(s*72.12,46.32,80.63),1.89,3.91,m['paint'],n,.37,87)
        disc('Strap button',(s*73.69,46.32,80.63),3.68,1.12,m['alloy'],n,.541,103)
        disc('Dot',(s*74.11,46.32,80.63),2.44,.228,m['mag'],n,.093,92)
    panel('Side joint',(70.63,40.12,38.22),33.94,68.89,4.26,.95,m['gap'],.46,R)
    for z,h in [(24.13,40.14),(58.61,28.34)]:
        panel('Side cover',(71.11,40.03,z),33.33,h,2.43,1.11,m['mag'],.541,R)
    for x in steps(34.36,43.33,4):
        panel('Relief',(71.69,x,57.77),.41,8.17,.19,.16,m['gap'],.073,R)
    lettering('H',(71.73,40.11,24.83),9.15,9.31,m['hard'],R,0,True).data.shear=.37
    ring('Datum',(70.87,29.81,80.34),1.43,1.06,.149,m['black'],R,.071,56)
    panel('Line',(70.91,29.81,80.34),.31,5.13,.109,.12,m['black'],.04,R)
    panel('Battery hatch',(-53.37,33.61,.781),25.42,54.35,8.61,1.12,m['mag'],.31,D)
    panel('Base',(-.22,39.28,.69),122.35,27.66,4.16,1.369,m['mag'],.46,D)
    disc('Socket',(CX,31.42,.056),4.06,.11,m['gap'],D,.054,96)
    ring('Socket rim',(CX,31.42,.113),4.45,3.11,.217,m['edge'],D,.091,128)
    for x in [-52,-21,7,52]:
        for y in [30.8,48.41]:
            screw((x,y,.179),D,1.17)
    panel('Baseplate',(-11.22,39.38,.151),25.46,14.61,1.52,.31,m['alloy'],.141,D)
    for i,t in enumerate(['HASSELBLAD','X2D II 100C','SWEDEN']):
        lettering(t,(-11.22,43.57-4.61*i,-.018),19.51 if i==0 else 13.81,1.72,m['grey'],D,180)
    end()


def model(variant):
    finishes()
    chassis()
    top_shell()
    controls()
    displays()
    details()
    x_mount()
