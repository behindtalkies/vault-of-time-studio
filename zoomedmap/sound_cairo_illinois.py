q=open('../v2/snd2.py').read()
def z(a,b,n=1):
    global q
    assert q.count(a)==n,(q.count(a),a);q=q.replace(a,b)
z('"D=64.4"','"D=55.6"');z("t<61.6","t<48.6");z("64.2)","54.9)");z("61.7<tt","48.8<tt")
z("STOP,GO,END=30.42,30.97,60.1","STOP,GO,END=53.34,53.52,54.6");z("16.6<t<23.4","27.6<t<33.6");z("hot=GO<=t","hot=0<=t<9.5 or 12.7<t<27.5 or 46.3<t<50.8 or 53.5<t")
a=q.index("ly=np.interp(x,");b=q.index("MUS*=(g*ly)");q=q[:a]+"ly=np.interp(x,[0,1.4,2.2,3.0,4.4,5.6,6.8,7.7,8.4,9.5,10.8,12.2,12.8,13.8,14.6,15.4,16.6,17.8,19.0,20.8,21.5,22.9,24.2,25.8,27.4,27.9,29.5,31.0,33.0,33.6,34.9,37.0,38.3,39.5,41.2,42.8,43.9,45.4,46.3,47.2,48.4,49.0,50.0,50.8,52.4,53.3,53.55,54.7,55.6],[1.5,1.6,1.15,1.2,1.3,1.5,1.4,1.1,1.4,1.0,1.1,1.4,1.1,1.5,1.1,1.3,1.2,1.5,1.4,1.0,1.4,1.2,1.4,1.2,1.3,.9,.75,.8,.9,.7,.85,.9,.8,.95,.85,.9,1.1,1.4,1.1,1.5,1.1,1.5,1.3,1.1,1.3,1.0,1.5,1.6,1.2]);g*=np.clip(np.maximum((53.35-x)/.05,(x-53.52)/.05),0,1);"+q[b:]
z("int(16.6*SR),int(23.4*SR)","int(14.6*SR),int(20.8*SR)");z("int(62.9*SR)","int(54.66*SR)")
i=q.index("impact(0,.60)");j=q.index("# ---- mix")
W='"Water Splash Hands Big Splash 05.wav"'
fx='''
put(0,THUD,.90,trim=1.0);impact(0,.9);swell(.0,1.6,.46,120,1300);[tk(.05+i*.075,.12,392+30*i) for i in range(16)];rumble(0,1.6,.6);put(1.12,THUD,.66,trim=.9)
put(1.9,WS,.32,peak_at=2.18);put(2.42,POP,.36);tk(2.42,.24,523);put(2.44,TAP,.26);put(4.3,WTR,.42,trim=2.2);swell(4.3,1.8,.46,90,800);put(4.52,TAP,.26);put(5.32,THUD,.86,trim=1.0);impact(5.32,.6);put(5.86,POP,.30);put(6.0,WTR,.34,trim=1.6);put(6.82,POP,.30)
put(7.4,WC,.30,peak_at=7.67);put(7.76,TAP,.28);put(8.2,THUD,.74,trim=.9);swell(8.2,.8,.44,200,1500);[tk(8.2+i*.07,.13,392+44*i) for i in range(10)];chime(8.95,.22)
put(9.25,WD,.28,peak_at=9.51);put(9.52,G_+"Paper Unroll 01.wav",.26,trim=.8);put(9.92,THUD,.84,trim=1.0);impact(9.92,.6);put(9.9,WTR,.52,trim=1.4);rumble(9.6,1.1,.7)
put(10.5,WS,.30,peak_at=10.80);put(10.88,TAP,.24);[put(10.92+i*.24,G_+"Stone Scrape Single .wav",.32,trim=.3) for i in range(5)];put(11.28,THUD,.92,trim=1.0);impact(11.28,.7);put(12.15,G_+"Telephone Book Set Down 01.wav",.40,trim=.4)
put(12.4,WC,.28,peak_at=12.67);put(12.70,G_+"Paper Unroll 01.wav",.26,trim=.8);put(12.84,TAP,.26);put(13.52,THUD,.94,trim=1.0);impact(13.52,.7);chime(13.56,.30)
put(14.3,WS,.32,peak_at=14.56);rumble(14.5,1.0,.8);[put(14.62+i*.14,G_+"Telephone Book Set Down 01.wav",.14,trim=.12) for i in range(6)];put(14.64,TAP,.26);put(15.40,THUD,.94,trim=1.0);impact(15.40,.8)
put(16.1,SWISH,.30);put(16.4,WTR,.44,trim=2.2);swell(16.4,1.3,.40,80,600);put(16.62,THUD,.70,trim=.9);tk(16.62,.24,440);put(17.78,THUD,.96,trim=1.0);impact(17.78,.8);[tk(17.78+i*.055,.10,392+22*i) for i in range(18)];put(17.8,WTR,.40,trim=2.2);[put(18.0+i*.21,G_+"Telephone Book Set Down 01.wav",.13,trim=.12) for i in range(12)];put(18.82,TAP,.28);put(19.96,THUD,.62,trim=.9)
put(20.55,WD,.30,peak_at=20.84);put(20.86,G_+"Paper Unroll 01.wav",.26,trim=.8);wind(20.8,2.0,.30,200,900);put(21.32,THUD,.92,trim=1.0);impact(21.32,.7);put(21.90,TAP,.28)
put(22.6,WS,.30,peak_at=22.88);put(23.0,TAP,.24);put(23.2,G_+"Stone Scrape Single .wav",.34,trim=.6);[put(23.7+i*.15,G_+"Telephone Book Set Down 01.wav",.13,trim=.12) for i in range(6)];put(24.04,THUD,.72,trim=.9);tk(24.04,.24,494);swell(24.1,3.0,.44,90,700);put(25.12,TAP,.26);put(26.38,THUD,.92,trim=1.0);impact(26.38,.7)
put(27.3,WD,.30,peak_at=27.60);put(27.74,THUD,.70,trim=1.2);wind(27.8,5.8,.50,140,700);rumble(28.4,1.8,.6);put(30.64,THUD,.72,trim=1.3);put(32.46,THUD,.84,trim=1.4);impact(32.46,.5)
put(33.3,WS,.20,peak_at=33.60);put(33.7,WTR,.30,trim=1.6);put(34.94,THUD,.80,trim=1.2);[put(35.0+i*.32,G_+"Stone Scrape Single .wav",.36,trim=.4) for i in range(6)];rumble(35.0,2.0,.8);put(36.90,THUD,.72,trim=1.2)
put(38.05,WC,.20,peak_at=38.31);put(38.68,TAP,.24);put(39.56,THUD,.80,trim=1.1);impact(39.56,.4);put(40.26,TAP,.26);put(41.24,TAP,.22);put(41.96,THUD,.60,trim=.9);[put(42.0+i*.22,SWISH,.10) for i in range(5)];put(43.10,THUD,.70,trim=1.0)
[(put(43.88+i*.083,TAP,.30),put(43.88+i*.083,G_+"Telephone Book Set Down 01.wav",.22,trim=.14)) for i in range(12)]
put(44.86,G_+"Paper Unroll 01.wav",.24,trim=.8);wind(44.8,1.5,.40,200,900);put(45.38,THUD,.98,trim=1.2);impact(45.38,.8)
put(46.0,WS,.28,peak_at=46.28);put(46.42,TAP,.26);[put(46.76+i*.06,POP,.13) for i in range(16)];[tk(46.8+i*.055,.10,392+24*i) for i in range(16)];put(47.66,THUD,.70,trim=.9)
put(48.92,THUD,.72,trim=1.0);[put(48.96+i*.085,SWISH,.11) for i in range(11)];[tk(48.96+i*.06,.10,776-24*i) for i in range(16)];hiss(49.0,.9,.20);put(49.94,THUD,.96,trim=1.1);impact(49.94,.8)
put(50.5,WC,.30,peak_at=50.81);swell(50.9,1.8,.42,120,1300);put(51.58,TAP,.28);put(52.44,THUD,.72,trim=.9);chime(52.5,.24)
put(53.52,THUD,1.0,trim=1.3);impact(53.52,1.0);rumble(53.5,1.7,1.0);hiss(53.6,1.3,.26);[put(53.6+i*.13,G_+"Stone Scrape Single .wav",.18,trim=.25) for i in range(8)];put(54.66,THUD,.96,trim=1.0);impact(54.66,.8)
'''.replace('WTR',W)
open('snd16.py','w').write(q[:i]+fx+q[j:])
