q=open('../v2/snd2.py').read()
def z(a,b,n=1):
    global q
    assert q.count(a)==n,(q.count(a),a);q=q.replace(a,b)
z('"D=64.4"','"D=54.8"');z("t<61.6","t<48.2");z("64.2)","54.1)");z("61.7<tt","48.4<tt")
z("STOP,GO,END=30.42,30.97,60.1","STOP,GO,END=44.14,44.32,53.8");z("16.6<t<23.4","28.97<t<33.9");z("hot=GO<=t","hot=0<=t<2.9 or 14<t<28.9 or 36<t<39.7 or 44.3<t")
a=q.index("ly=np.interp(x,");b=q.index("MUS*=(g*ly)");q=q[:a]+"ly=np.interp(x,[0,1.2,1.35,2.6,3.2,4.7,5.8,7.5,8.6,9.7,10.5,11.6,13.0,14.0,14.7,16.2,17.4,18.0,18.55,19.6,21.2,22.0,23.0,23.9,24.8,25.8,26.92,27.5,27.9,28.9,30.5,31.9,32.5,34.0,36.3,38.0,39.7,41.4,42.3,43.7,44.13,44.35,45.2,46.5,49.4,50.4,51.7,53.0,53.8,54.8],[1.45,1.2,1.5,1.2,1.0,1.05,1.2,1.1,1.3,1.4,1.0,1.2,1.35,1.1,1.5,1.2,1.4,1.3,1.8,1.4,1.4,1.2,1.5,1.2,1.5,1.1,1.6,1.2,1.7,1.1,1.1,1.2,1.5,1.0,1.2,1.1,1.0,1.5,1.2,1.0,.95,1.8,1.1,1.2,1.3,1.6,1.6,1.3,1.6,1.2]);g*=np.clip(np.maximum((44.15-x)/.05,(x-44.32)/.05),0,1);"+q[b:]
z("int(16.6*SR),int(23.4*SR)","int(13.97*SR),int(21.9*SR)");z("int(62.9*SR)","int(53.78*SR)")
i=q.index("impact(0,.60)");j=q.index("# ---- mix")
W='"Water Splash Hands Big Splash 05.wav"'
fx='''
put(0,THUD,.88,trim=1.0);impact(0,.9);put(0,WTR,.30,trim=1.8);swell(.1,1.2,.40,90,700);put(1.32,THUD,.92,trim=1.0);impact(1.32,.8);put(2.14,TAP,.28)
put(2.62,WC,.28,peak_at=2.91);put(2.93,G_+"Paper Unroll 01.wav",.26,trim=.8);put(3.64,THUD,.70,trim=.9);tk(3.64,.24,523)
put(4.4,WS,.30,peak_at=4.65);put(4.74,TAP,.26);put(5.6,POP,.32);tk(5.6,.22,494);put(6.46,THUD,.62,trim=.9);put(6.5,WTR,.34,trim=1.6);put(7.4,SWISH,.30);put(7.62,TAP,.26)
for a_,f in((7.95,392),(8.25,440),(8.55,494)):put(a_,POP,.34);tk(a_,.22,f)
put(9.60,THUD,.92,trim=1.0);impact(9.60,.7)
put(10.2,WD,.30,peak_at=10.46);put(10.48,G_+"Paper Unroll 01.wav",.24,trim=.8);put(10.6,TAP,.26);put(10.75,WTR,.46,trim=2.2);swell(10.7,1.5,.46,90,800);put(11.2,TAP,.26);put(12.18,TAP,.26);put(12.98,THUD,.86,trim=1.0);impact(12.98,.6);chime(13.0,.22)
put(13.7,WC,.30,peak_at=13.97);wind(13.9,3.9,.60,220,1500);put(14.62,THUD,.98,trim=1.1);impact(14.62,.9)
put(15.85,WS,.28,peak_at=16.10);put(16.14,TAP,.24);[put(16.15+i*.15,G_+"Stone Scrape Single .wav",.34,trim=.3) for i in range(11)];[put(16.25+i*.21,G_+"Telephone Book Set Down 01.wav",.24,trim=.16) for i in range(8)];rumble(16.1,1.9,1.0);put(16.98,THUD,.84,trim=1.0);impact(16.98,.6)
swell(17.6,.9,.60,60,900);put(18.05,WTR,.58,trim=2.2);put(18.54,THUD,1.0,trim=1.3);impact(18.54,1.0);put(18.6,WTR,.62,trim=2.4);rumble(18.3,1.6,1.1);put(19.64,THUD,.66,trim=.9);put(20.5,SWISH,.30);put(21.02,THUD,.72,trim=.9);[tk(20.5+i*.06,.12,440+36*i) for i in range(9)]
put(21.7,WD,.28,peak_at=21.97);put(22.04,THUD,.70,trim=.9);put(23.0,THUD,.96,trim=1.0);impact(23.0,.8);put(23.7,SWISH,.34);put(23.94,THUD,.70,trim=.9);tk(23.94,.24,523);put(24.70,THUD,.96,trim=1.0);impact(24.70,.8)
put(25.5,WS,.30,peak_at=25.74);wind(25.7,1.4,.34,140,700);put(25.82,TAP,.24);put(26.92,THUD,1.0,trim=.5);put(26.92,G_+"Telephone Book Set Down 01.wav",.70,trim=.3);impact(26.92,.9);put(27.36,THUD,1.0,trim=.6);put(27.36,G_+"Telephone Book Set Down 01.wav",.70,trim=.3);impact(27.36,.9)
put(27.90,THUD,1.0,trim=1.2);impact(27.90,1.0);chime(27.94,.40);swell(27.6,.5,.4,200,1500)
put(28.7,WC,.28,peak_at=28.97);put(29.02,TAP,.26);put(29.44,TAP,.26);put(29.4,WTR,.34,trim=2.0);swell(29.4,1.8,.34,80,500);put(30.44,THUD,.70,trim=.9);tk(30.44,.24,440)
put(31.3,SWISH,.30);put(31.86,TAP,.28);put(32.14,THUD,1.0,trim=1.1);impact(32.14,.9);put(32.14,WTR,.58,trim=1.6);put(32.82,THUD,.86,trim=1.0);impact(32.82,.5);chime(32.86,.24)
put(33.7,WD,.28,peak_at=33.96);put(34.14,TAP,.26);put(34.4,POP,.32);put(36.32,THUD,.66,trim=.9);[(put(36.32+i*.14,POP,.13),tk(37.1+i*.14,.16,1180+60*(i%3))) for i in range(9)];put(37.82,TAP,.26);put(38.14,THUD,.84,trim=1.0);impact(38.14,.5);tk(39.45,.26,880)
put(39.45,WS,.28,peak_at=39.70);put(39.88,TAP,.26);put(41.36,THUD,.98,trim=1.0);impact(41.36,.9);put(41.36,G_+"Stone Scrape Single .wav",.50,trim=.5);put(42.16,TAP,.28);put(42.2,SWISH,.34);put(43.0,POP,.24)
put(43.82,TAP,.26);put(44.32,THUD,1.0,trim=1.3);impact(44.32,1.0);put(44.32,G_+"Telephone Book Set Down 01.wav",.60,trim=.4)
put(44.9,WC,.30,peak_at=45.17);put(45.26,TAP,.26);put(46.12,TAP,.26);rumble(46.2,6.6,.45);swell(46.2,3.0,.40,90,600);swell(49.4,3.4,.42,100,700);put(46.6,POP,.24);put(48.02,POP,.28);put(48.08,THUD,.54,trim=.8)
put(49.32,THUD,.60,trim=.9);tk(49.32,.24,392);put(50.30,THUD,.96,trim=1.0);impact(50.30,.8);chime(50.32,.24);put(51.62,THUD,.96,trim=1.0);impact(51.62,.8);tk(51.62,.26,392)
put(52.9,WS,.30,peak_at=53.16);put(53.22,TAP,.28);put(53.2,WTR,.34,trim=1.5);put(53.78,THUD,.98,trim=1.0);impact(53.78,.8);chime(53.8,.34)
'''.replace('WTR',W)
open('snd17.py','w').write(q[:i]+fx+q[j:])
