q=open('../v2/snd2.py').read()
def z(a,b,n=1):
    global q
    assert q.count(a)==n,(q.count(a),a);q=q.replace(a,b)
z('"D=64.4"','"D=51.6"');z("t<61.6","t<44.6");z("64.2)","50.9)");z("61.7<tt","44.8<tt")
z("STOP,GO,END=30.42,30.97,60.1","STOP,GO,END=47.38,47.55,49.2");z("16.6<t<23.4","40.8<t<44.6");z("hot=GO<=t","hot=0<=t<3.1 or 15<t<23.5 or 27.8<t<32.5 or 36.8<t<44.6 or 47.5<t")
a=q.index("ly=np.interp(x,");b=q.index("MUS*=(g*ly)");q=q[:a]+"ly=np.interp(x,[0,1.7,2.2,3.0,3.6,4.8,5.5,6.6,7.5,8.4,9.4,10.6,12.4,13.6,15.0,17.0,18.6,19.8,20.8,21.76,22.9,23.6,25.0,25.9,27.5,27.9,29.5,29.9,31.5,31.8,32.6,34.6,36.0,36.8,38.8,39.3,41.0,42.2,43.2,44.7,46.4,47.36,47.55,48.4,49.0,50.3,51.5],[1.4,1.2,1.5,1.2,1.05,1.0,1.1,1.4,1.2,1.5,.95,1.05,1.0,1.2,1.15,1.25,1.4,1.3,1.4,1.7,1.7,1.0,1.2,1.5,1.2,1.7,1.3,1.4,1.5,1.7,1.0,1.1,1.5,1.05,1.3,1.1,1.15,1.35,1.6,1.0,1.05,.95,1.8,1.5,1.2,1.7,1.2]);g*=np.clip(np.maximum((47.39-x)/.05,(x-47.55)/.05),0,1);"+q[b:]
z("int(16.6*SR),int(23.4*SR)","int(15.0*SR),int(23.4*SR)");z("int(62.9*SR)","int(50.24*SR)")
i=q.index("impact(0,.60)");j=q.index("# ---- mix")
W='"Water Splash Hands Big Splash 05.wav"'
fx='''
put(0,THUD,.84,trim=1.0);impact(0,.9);swell(.05,1.6,.42,90,600);rumble(0,2.8,.45);put(1.76,SWISH,.30);put(1.78,TAP,.28);put(2.24,THUD,.92,trim=1.0);impact(2.24,.7)
put(2.78,WC,.30,peak_at=3.06);put(3.08,G_+"Paper Unroll 01.wav",.28,trim=.8);put(3.10,WTR,.30,trim=1.6);put(4.12,THUD,.80,trim=1.0);impact(4.12,.5);tk(4.12,.24,523)
put(4.6,WS,.32,peak_at=4.87);put(4.92,TAP,.26);put(5.0,WTR,.42,trim=2.2);swell(5.0,1.7,.42,90,700)
for a,f in((5.5,440),(5.95,523),(6.42,659)):put(a,POP,.36);tk(a,.22,f)
put(6.40,THUD,.66,trim=.9);put(7.5,SWISH,.32);put(7.6,POP,.36);tk(7.6,.24,294);put(8.40,THUD,.94,trim=1.0);impact(8.40,.7)
put(9.05,WD,.30,peak_at=9.33);wind(9.3,3.0,.36,200,900);put(9.4,TAP,.22);put(9.94,THUD,.86,trim=1.0);impact(9.94,.6);put(11.58,THUD,.56,trim=.8);put(11.3,G_+"Stone Scrape Single .wav",.20,trim=.4);[put(10.4+i*.28,G_+"Telephone Book Set Down 01.wav",.12,trim=.2) for i in range(3)]
put(12.2,WS,.32,peak_at=12.48);put(12.56,TAP,.26);put(13.56,SWISH,.28);put(13.64,THUD,.56,trim=.8);tk(13.64,.24,523);put(14.2,SWISH,.28);put(14.26,THUD,.62,trim=.8);tk(14.26,.24,392)
put(14.7,WC,.32,peak_at=15.05);put(15.08,TAP,.28);swell(15.1,3.4,.48,200,1500);[tk(15.2+i*.24,.09,600+22*i) for i in range(14)];put(17.12,THUD,.50,trim=.8);put(17.4,WTR,.30,trim=1.6)
put(18.5,WS,.30,peak_at=18.75);put(18.82,TAP,.26);put(18.85,WTR,.46,trim=2.2);swell(18.9,1.5,.5,90,800);put(19.78,THUD,.62,trim=.9);tk(19.78,.24,523)
put(20.9,SWISH,.34);put(21.0,TAP,.26);put(21.76,THUD,1.0,trim=1.1);impact(21.76,.9);put(21.76,WTR,.50,trim=1.4);put(22.46,THUD,.80,trim=1.0);put(22.50,WTR,.36,trim=1.0);put(22.92,THUD,1.0,trim=1.2);impact(22.92,1.0);put(22.92,WTR,.50,trim=1.4)
put(23.2,WD,.28,peak_at=23.46);put(23.54,TAP,.26);swell(23.5,1.0,.36,60,500);put(24.74,THUD,.72,trim=.9);tk(24.74,.22,294);put(25.5,G_+"Stone Scrape Single .wav",.42,trim=.7);rumble(25.5,1.0,.9);put(25.64,THUD,.60,trim=.9);put(27.14,THUD,.74,trim=.9);tk(27.14,.24,523);chime(27.16,.18)
put(27.6,WS,.34,peak_at=27.88);put(27.90,THUD,1.0,trim=1.2);impact(27.90,1.0);put(28.42,POP,.38);tk(28.42,.24,196)
put(29.4,WC,.30,peak_at=29.68);put(29.74,THUD,.72,trim=.9);rumble(29.7,1.8,1.0);[put(29.95+i*.41,SWISH,.30) for i in range(4)];put(30.78,THUD,.66,trim=.9);put(31.64,TAP,.28);put(31.80,THUD,.90,trim=1.0);impact(31.80,.6);chime(31.86,.30)
put(32.3,WD,.28,peak_at=32.52);put(32.54,G_+"Paper Unroll 01.wav",.28,trim=.8);wind(32.5,2.0,.26,200,900);put(32.96,TAP,.26);put(34.0,THUD,.80,trim=1.0);impact(34.0,.5)
put(34.4,WS,.28,peak_at=34.61);[put(34.74+i*.075,POP,.13) for i in range(15)];put(35.14,THUD,.78,trim=1.0);impact(35.14,.5);put(35.68,TAP,.28);tk(35.7,.22,587)
put(36.5,WC,.30,peak_at=36.76);put(37.0,POP,.28);put(37.12,TAP,.28);swell(37.0,1.7,.42,90,600);rumble(37.0,1.6,.4);put(38.22,THUD,.80,trim=1.0);impact(38.22,.5);put(39.28,G_+"Paper Unroll 01.wav",.34,trim=.6);put(39.34,TAP,.26);[put(39.6+i*.35,SWISH,.18) for i in range(3)]
put(40.5,WS,.30,peak_at=40.76);put(40.98,THUD,.72,trim=.9);tk(40.98,.24,440);put(41.62,TAP,.28);put(41.66,POP,.30);swell(41.2,2.8,.44,90,600);rumble(41.0,3.0,.4);[tk(42.2+i*.05,.10,420+24*i) for i in range(20)];put(43.20,THUD,.98,trim=1.0);impact(43.20,.8);put(43.54,THUD,.60,trim=.8)
put(44.4,WD,.28,peak_at=44.63);put(44.66,G_+"Paper Unroll 01.wav",.28,trim=.8);put(44.82,TAP,.26);put(45.46,THUD,.60,trim=.9);wind(44.7,1.6,.30)
put(46.1,WS,.28,peak_at=46.36);put(46.44,TAP,.26);[put(46.46+i*.07,SWISH,.10) for i in range(11)];hiss(46.5,.8,.22)
put(47.55,THUD,1.0,trim=1.3);impact(47.55,1.0);[put(47.56+i*.03,POP,.16) for i in range(9)];chime(47.6,.30)
put(48.2,WC,.30,peak_at=48.45);put(48.52,TAP,.28);swell(48.5,2.4,.42,90,600);rumble(48.5,2.6,.4);put(49.26,THUD,.66,trim=.9);put(50.26,THUD,.98,trim=1.0);impact(50.26,.8);chime(50.3,.38)
'''.replace('WTR',W)
open('snd15.py','w').write(q[:i]+fx+q[j:])
