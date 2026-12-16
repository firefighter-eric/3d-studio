"""XCD 2,8-4/35-100E, retracted at the mark for 35 mm. Flange at Y=138.
The dark sleeves and visible reflections approximate the view through
the glass. This model does not simulate the internal focusing mechanism.
"""


def zoom_optics():
    group('Visible optics')
    # The large front crown leads into a stepped, blackened moving cell.
    acoating((0,16.8,0),33.51,12.11,'front',F,.352)
    acoating((0,17.62,0),33.46,-7.71,'optical',B,.628)
    shell('Holder',14.29,19.77,35.08,32.84,'trim',.19)
    lathe('Hood',zero,[(33.55,17.06),(33.55,36.09),(23.18,36.07),(23.74,28.23),
                        (25.83,25.09),(31.19,19.77),(32.84,18.17)],m['baffle'],B,301)
    for j in range(11):
        y=18.17+j*.924
        rad=32.34-j*.87
        shell('Light stop',y,y+.642,rad+.618,rad-.38,'trim' if j!=5 else 'hard',.137,189)
    acoating((0,27.99,0),24.79,4.751,'optical',F,-.4)
    acoating((0,35.56,0),23.53,2.56,'rear',B)
    shell('Floating cell',33.6,66.42,33.61,22.57,'baffle',.282)
    for j,(y,r,colour) in enumerate([(36.36,22.89,'emerald'),(39.19,21.82,'trim'),
                                      (45.1,20.37,'disc'),(48.7,18.45,'indigo'),
                                      (53.47,16.81,'trim'),(57.25,15.14,'emerald')]):
        shell('Seat',y,y+3.78,23.41,r-.86,'baffle',.162,199)
        shell('Edge',y-.09,y+.33,r-.63,r-1.37,colour,.153,187)
        if j in [1,4]:
            acoating((0,y+2.13,0),r-.81,2.079,'optical',F,-.26)
    shutter_tube(66.31,22.04,9.92)
    shell('Aperture carrier',61.01,74.49,23.84,15.11,'baffle')
    disc('Pupil',(0,73.86,0),15.86,.4,m['inner'],B,.163,196)
    shell('Rear cell',74.11,136.31,25.07,19.28,'baffle',.23,192)
    for j in range(12):
        y=75.3+j*4.23
        r=min(18.967,13.34+j*.66)
        shell('Rear light stop',y,y+2.04,19.56,r,'trim',.242,151)
        if j in [2,8]:
            acoating((0,y-1.53,0),r+.16,1.223,'optical',B)
    acoating((0,132.31,0),18.93,2.604,'optical',B)
    acoating((0,137.16,0),18.992,3.749,'rear',B)
    end()


def zoom_tube():
    group('Outer extension sleeve')
    xcd_filter(44.53,43,33.54,'2,8-4/35-100','Ø86mm',16.8)
    shell('Lip',3.27,4.11,44.921,42.899,'trim',.137,300)
    shell('Moving sleeve',3.94,26.7,44.806,42.49,'tube',.182,307)
    shell('Sliding seat',6.33,29.67,42.7,38.01,'baffle',.245)
    xcd_label(14.03,44.806,'V','35-100')
    shell('Joint',26.53,27.57,44.31,41.03,'gap',.126,264)
    # Compound transition into the first grip. No straight cone at the
    # parting line; the middle carries a wide rolled highlight.
    barrel('Fixed sleeve',[(27.16,44.729),(27.32,44.947),(27.58,45),(34.39,45),
                          (35.04,44.968),(35.47,44.903),(36.27,44.677),(40.81,43.567),
                          (41.44,43.463),(42.03,43.446),(46.61,43.446),(46.86,43.33)],38.88)
    end()
    group('Focus')
    shell('Carrier',45.01,117.63,42.85,39.15,'baffle',.276)
    h_grip(47.107,59.51,43.552,54,2)
    shell('Separation',59.84,67.6,43.31,40.64,'tube',.176,255)
    end()
    group('Focal length')
    h_grip(67.91,85.96,43.555,54,3)
    shell('Scale ring',86.01,90.63,43.461,41.88,'tube',.159,245)
    for a,t in [(0,'35'),(-22.484,'45'),(-47.25,'60'),(-68.29,'75'),(-93.75,'100')]:
        legend(t,88.36,43.461,a,1.497*len(t)+.11,2.21)
    shell('Fixed barrel',90.986,104.28,43.433,40.33,'tube',.17,275)
    barrel_tick(94.97,43.458,0,7.53,.74,'mark')
    end()
    group('Assignment ring')
    h_grip(104.58,111.184,43.79,54,1)
    shell('Trailing bevel',111.247,114.74,43.534,41.11,'tube',.149,255)
    barrel('Shoulder',[(114.94,43.389),(115.127,43.43),(117.61,43.43),
                       (117.92,43.404),(118.41,43.175),(122.533,40.587),(122.958,40.394),
                       (123.244,40.35),(129.775,40.35),(130.34,40.224),(135.49,36.837),
                       (135.89,36.71),(136.11,36.21)],28.17)
    end()


def model(variant):
    xcd_finishes()
    group('XCD 2,8-4/35-100E',(0,0,45))
    zoom_tube()
    zoom_optics()
    xcd_mount(138)
    end()
