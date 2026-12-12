"""Model X dual motor. Closed falcon-wing doors, panoramic windshield, 20-inch wheels."""
paint = (.36,.39,.44)
single_pane = True
flush = True
falcon = True
sections = [
    (0, 739, 751, 677, 773, 712, 903),
    (80, 786, 798, 702, 819, 771, 928),
    (220, 849, 867, 734, 890, 845, 967),
    (520, 935, 947, 754, 976, 914, 984),
    (903, 999, 1015, 780, 1030, 966, 991),
    (1140, 1048, 1050, 786, 1053, 983, 980),
    (1340, 1154, 1089, 759, 1065, 987, 968),
    (1600, 1297, 1222, 731, 1078, 984, 964),
    (1900, 1453, 1375, 708, 1094, 984, 963),
    (2210, 1588, 1514, 695, 1107, 989, 965),
    (2500, 1652, 1580, 692, 1123, 999, 968),
    (2800, 1670, 1601, 694, 1136, 1017, 970),
    (3030, 1666, 1596, 695, 1148, 1031, 978),
    (3370, 1636, 1560, 698, 1175, 1058, 988),
    (3680, 1571, 1504, 705, 1191, 1091, 995),
    (3980, 1489, 1427, 706, 1212, 1128, 999.5),
    (4280, 1386, 1340, 715, 1246, 1141, 990),
    (4480, 1304, 1279, 720, 1251, 1131, 969),
    (4720, 1209, 1198, 716, 1189, 1100, 947),
    (4920, 1156, 1151, 702, 1141, 1082, 923),
    (5057, 1122, 1115, 687, 1110, 1055, 891),
]
canopy = (1120, 4720, 1330, 4440, 2730, 3830, 1480, 3880)
nose = [(198,117,255),(227,62,246),(282,71,260),(363,83,249),(426,47,271),
        (504,7,307),(556,0,323),(658,37,312),(699,67,330),(739,52,363)]
tail = [(278,187,176),(335,112,169),(436,52,159),(565,0,147),(612,12,147),
        (682,56,150),(918,78,160),(975,44,171),(1021,52,176),(1090,48,180),(1122,46,182)]


def spokes(studio, point, rim, w, sign):
    from math import pi
    for i in range(5):
        for fork in [-1,1]:
            a = 2*pi*i/5
            for mat, profile in [('Satin',[(-.14,-19),(-.11,-4),(.12,-4),(.14,-18)]),
                                  ('Steel',[(-.1,-4),(-.09,-1),(.02,0),(.10,-4)])]:
                studio.patch(mat,[[point(r*rim,w+d+rise,a+fork*split+u*span) for u,d in profile]
                      for r,split,span,rise in [(.18,.148,1,-6),(.31,.145,.97,-5),(.68,.197,.91,1),
                                                 (.91,.30,.97,2),(.98,.31,1.1,-2)]], (sign,0,0))


def details(body):
    from trim import Trim, signature, cladding
    from surface import steps
    for sign in (-1,1):
        t = Trim(body,sign)
        t.side_hardware()
        t.hood(18,1120,0)
        t.intake(242,426,.63)
        signature(t,720,996,392)
        t.swept_light([(.706,12,20),(.81,29,127),(1.03,35,236),(1.34,68,295),
                       (1.72,120,344),(2.01,213,357),(2.22,309,341),(2.26,332,336)])
        t.diffuser(278,508)
        t.tailgate(987,692,805,inset=10)
        cladding(body,sign)
        st = t.st
        st.group = 'coachwork'
        # Fixed spine and two roof cut lines for the gull-wing upper sections.
        st.patch('Enamel', [[t.crown(y,v,5) for v in steps(0,.17,6)]
                             for y in steps(2831,3900,60)], (0,0,1))
        st.stroke('Obsidian',[t.crown(y,.17,5) for y in steps(2831,3900,60)],5)
        for y in (2831,3900):
            st.stroke('Obsidian',[t.crown(y,v,5) for v in steps(0,1.31,44)],5)
        # The elevated spoiler sits on a pair of separate stanchions.
        def wing(q, y, h):
            return (sign*870*q, 4840+y-95*q*q, 1234-14*q*q+h)
        for material, profile in [('Enamel',[(-92,0),(-82,8),(-40,9),(22,5),(83,12),(91,6)]),
                                  ('Graphite',[(91,6),(77,-7),(0,-22),(-66,-15),(-92,0)])]:
            st.patch(material,[[wing(q,y,h) for y,h in profile] for q in steps(0,1,52)],
                     (0,0,1 if material=='Enamel' else -1))
        def pedestal(q):
            return [wing(q,y,h) for y,h in [(-73,-4),(10,-7),(53,0),(50,-21),
                     (-18,-116),(-92,-118),(-73,-4)]]
        st.patch('Graphite',[pedestal(q) for q in steps(.75,.91,10)],(0,1,0))
        for q, n in [(.75,-1),(.91,1)]:
            st.patch('Graphite',[pedestal(q),[wing(q,-25,-45)]*7],(sign*n,0,0))
        st.patch('Enamel',[[wing(1,y,h) for y,h in profile] for profile in
                 [[(-92,0),(-82,8),(-40,9),(22,5),(83,12),(91,6)],
                  [(-92,0),(-66,-15),(0,-22),(65,-10),(77,-7),(91,6)]]], (sign,0,0))
        st.stroke('Stop',[wing(q,87,0) for q in steps(0,.41,26)],4)
