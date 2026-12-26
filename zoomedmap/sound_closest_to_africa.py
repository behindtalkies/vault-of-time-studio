q=open('../v2/snd2.py').read()
def z(a,b,n=1):
    global q
    assert q.count(a)==n,(q.count(a),a);q=q.replace(a,b)
z('"D=64.4"','"D=54.9"');z("t<61.6","t<48.2");z("64.2)","54.1)");z("61.7<tt","48.4<tt")
z("STOP,GO,END=30.42,30.97,60.1","STOP,GO,END=48.74,48.90,54.14");z("16.6<t<23.4","13.6<t<21.1");z("hot=GO<=t","hot=0<=t<3.3 or 26.5<t<35.4 or 41.7<t<44 or 48.9<t")
a=q.index("ly=np.interp(x,");b=q.index("MUS*=(g*ly)");q=q[:a]+"ly=np.interp(x,[0,.45,1.6,2.45,2.65,3.4,3.8,5.0,5.85,6.6,8.7,10.3,11.2,12.6,13.5,14.6,15.7,17.0,18.4,19.2,21.2,23.2,24.2,25.6,26.4,27.8,29.0,30.4,31.6,32.7,33.45,34.6,35.5,37.0,38.3,39.8,40.6,41.8,43.0,44.1,45.7,47.0,47.95,48.72,48.92,49.9,50.8,51.4,52.9,53.8,54.15,54.9],[1.4,1.55,1.2,1.5,1.7,1.2,1.6,1.1,1.4,1.0,1.2,1.35,1.2,1.35,1.0,1.2,1.1,1.3,1.35,1.1,1.1,1.3,1.1,1.45,1.1,1.5,1.1,1.3,1.4,1.4,1.7,1.3,1.1,1.2,1.4,1.4,1.0,1.3,1.6,1.1,1.3,1.1,1.4,.95,1.8,1.3,1.4,1.1,1.2,1.4,1.7,1.2]);g*=np.clip(np.maximum((48.75-x)/.05,(x-48.90)/.05),0,1);"+q[b:]
z("int(16.6*SR),int(23.4*SR)","int(26.4*SR),int(31.5*SR)");z("int(62.9*SR)","int(54.12*SR)")
i=q.index("impact(0,.60)");j=q.index("# ---- mix")
W='"Water Splash Hands Big Splash 05.wav"'
fx='''
put(0,THUD,.86,trim=1.0);impact(0,.8);swell(.0,1.3,.44,90,800);put(.45,THUD,.96,trim=1.0);impact(.45,.9);put(1.05,TAP,.24);put(2.42,THUD,1.0,trim=1.1);impact(2.42,1.0)
put(3.05,WC,.32,peak_at=3.35);swell(3.3,1.0,.44,120,1100);put(3.76,THUD,.98,trim=1.0);impact(3.76,.8);chime(3.8,.34);put(5.53,TAP,.26);put(5.86,THUD,.84,trim=.9);tk(5.86,.24,440);put(5.97,POP,.30)
put(6.3,WS,.30,peak_at=6.56);wind(6.5,2.0,.34,220,1400);put(6.72,TAP,.26);put(7.52,THUD,.66,trim=.9);tk(7.52,.22,523)
put(8.36,WD,.30,peak_at=8.62);put(8.70,TAP,.24);swell(8.7,1.6,.50,120,1300);[tk(8.8+i*.1,.12,440+30*i) for i in range(15)];put(9.06,THUD,.74,trim=.9);put(10.3,POP,.40);tk(10.3,.26,784)
put(11.1,THUD,.60,trim=.9);swell(11.2,1.4,.46,90,900);[tk(11.3+i*.1,.10,392+14*i) for i in range(13)];put(12.1,THUD,.80,trim=.9);put(12.6,POP,.36);tk(12.6,.24,392)
put(13.2,WC,.28,peak_at=13.45);put(13.94,TAP,.26);put(14.58,THUD,.62,trim=.9);put(15.62,TAP,.28);tk(15.62,.24,523);swell(15.7,1.5,.40,150,900);put(16.9,THUD,.80,trim=.9);impact(16.9,.4);put(17.2,POP,.32)
put(17.66,TAP,.26);[tk(17.7+i*.09,.10,620) for i in range(8)];put(18.4,SWISH,.42);put(18.92,THUD,.78,trim=.9);put(19.2,POP,.34);tk(19.2,.24,659);put(19.54,TAP,.26)
put(20.95,WS,.32,peak_at=21.2);put(21.35,G_+"Paper Unroll 01.wav",.42,trim=1.0);swell(21.3,1.0,.40,300,1400);put(21.42,TAP,.28);tk(21.42,.24,587);put(23.1,SWISH,.40);put(23.22,THUD,.80,trim=.9);impact(23.22,.4);put(24.5,POP,.36);put(24.62,TAP,.26);[tk(24.55+i*.09,.11,523+24*i) for i in range(12)];put(25.17,THUD,.94,trim=1.0);impact(25.17,.7);chime(25.2,.26)
put(26.1,WD,.30,peak_at=26.35);put(26.74,TAP,.28);tk(26.74,.24,659);put(27.78,THUD,1.0,trim=1.1);impact(27.78,1.0);put(28.1,G_+"Stone Scrape Single .wav",.30,trim=.4);put(28.66,TAP,.26);swell(29.6,.9,.40,120,1000);put(30.0,TAP,.24);put(30.34,THUD,.70,trim=.9);put(30.5,POP,.30)
put(31.5,G_+"Paper Unroll 01.wav",.50,trim=1.2);swell(31.5,1.4,.60,160,1600);put(31.62,THUD,.70,trim=.9);[tk(31.7+i*.08,.12,900-30*i) for i in range(13)];put(33.46,THUD,1.0,trim=1.2);impact(33.46,1.0);chime(33.5,.38);put(34.58,THUD,.60,trim=.9)
put(35.15,WC,.30,peak_at=35.42);put(35.62,TAP,.26);swell(35.6,1.1,.44,140,1200);put(36.9,TAP,.28);put(37.94,THUD,.92,trim=1.0);impact(37.94,.7);tk(37.94,.24,440);swell(38.4,1.7,.56,160,1700);put(38.5,SWISH,.40);put(38.66,TAP,.22);put(39.78,THUD,.94,trim=1.0);impact(39.78,.7);put(40.0,POP,.40);chime(40.0,.30)
put(40.3,WS,.30,peak_at=40.55);put(40.76,THUD,.70,trim=.9);[(put(41.83+i*.088,POP,.20),tk(41.83+i*.088,.18,440+34*i)) for i in range(15)];put(42.96,THUD,1.0,trim=1.2);impact(42.96,1.0)
put(43.75,WD,.28,peak_at=44.02);put(44.22,TAP,.26);put(44.46,POP,.34);put(44.9,THUD,.70,trim=.9);tk(44.9,.26,659);put(45.66,TAP,.28);put(45.76,THUD,.80,trim=.9);tk(46.26,.24,698);put(46.95,SWISH,.34);put(47.62,THUD,.92,trim=.9);impact(47.62,.6)
put(48.3,WC,.34,peak_at=48.55);put(48.90,THUD,1.0,trim=1.3);impact(48.90,1.0);chime(48.94,.40);put(49.62,TAP,.26);swell(49.5,1.3,.50,120,1300);put(50.7,POP,.40);tk(50.7,.26,784);tk(50.82,.24,392)
put(51.1,WS,.28,peak_at=51.36);put(51.82,TAP,.26);put(52.28,THUD,.80,trim=.9);put(53.74,TAP,.26);swell(53.7,.8,.46,160,1500);put(54.14,THUD,1.0,trim=.8);impact(54.14,.9);chime(54.14,.40)
'''.replace('WTR',W)
open('snd18.py','w').write(q[:i]+fx+q[j:])
