q=open('../v2/snd2.py').read()
def z(a,b,n=1):
    global q
    assert q.count(a)==n,(q.count(a),a);q=q.replace(a,b)
z('"D=64.4"','"D=55.0"');z("t<61.6","t<48.2");z("64.2)","54.1)");z("61.7<tt","48.4<tt")
z("STOP,GO,END=30.42,30.97,60.1","STOP,GO,END=50.80,50.87,54.3");z("16.6<t<23.4","27.4<t<34.1");z("hot=GO<=t","hot=0<=t<5.1 or 15.8<t<22.8 or 28.9<t<34.1 or 38.7<t<42.3 or 50.87<=t")
a=q.index("ly=np.interp(x,");b=q.index("MUS*=(g*ly)");q=q[:a]+"ly=np.interp(x,[0,1.6,3.06,5.2,7.2,8.7,10.9,12.9,14.1,15.9,17.3,18.7,20.9,22.8,24.3,25.9,27.5,29,30,31.5,32.8,34.1,36.4,38.7,40.5,42.3,44.4,46,47.4,49.2,50.8,50.87,52,53.2,54.3,55],[1.6,1.6,1.3,1.1,1.6,1.2,1.4,1.4,1.4,1.5,1.7,1.3,1.5,1.4,1.2,1.2,1.1,1.6,1.8,1.4,1.6,1.4,1.2,1.5,1.6,1.3,1.2,1.4,1.4,1.2,1.0,1.2,1.5,1.8,1.8,1.2]);g*=np.clip(np.maximum((50.80-x)/.05,(x-50.87)/.05),0,1);"+q[b:]
z("int(16.6*SR),int(23.4*SR)","int(27.4*SR),int(34.1*SR)");z("int(62.9*SR)","int(54.28*SR)")
i=q.index("impact(0,.60)");j=q.index("# ---- mix")
W='"Water Splash Hands Big Splash 05.wav"'
fx='''
H=lambda t,a=.90,m=.8:(put(t,THUD,a,trim=1.0),impact(t,m))
def CUTS(t,s=WC):put(t-.30,s,.28,peak_at=t)
fire=lambda t,d,g=.4:(wind(t,d,g,90,700),[put(t+.05+i*.11,TAP,.10+.06*(i%3==0)) for i in range(int(d/.11)-1)])
put(0,THUD,.90,trim=1.0);impact(0,.6);rumble(0,3.0,1.4);fire(0,3.0,.42);H(1.98,1.0,1.0)
CUTS(3.06);put(3.7,POP,.34);H(4.07,.76,.5)
CUTS(5.19,WD);put(5.24,TAP,.24);wind(5.2,2.0,.26,200,1100);
CUTS(7.2,WS);fire(7.2,1.45,.40);rumble(7.2,1.4,1.2);H(7.32,.98,1.0)
CUTS(8.63);swell(8.9,1.8,.30,1200,160);[put(9.5+i*.22,G_+"Stone Scrape Single .wav",.20,trim=.18) for i in range(6)]
CUTS(10.9,WD);wind(10.9,2.0,.40,90,500);[put(11.0+i*.33,TAP,.24) for i in range(6)];
CUTS(12.9);H(12.95,1.0,1.0);put(14.05,SWISH,.30);fire(14.1,1.75,.36);put(14.62,POP,.30)
CUTS(15.85,WS);fire(15.85,2.75,.40);[tk(16.6+i*.10,.13,900-45*i) for i in range(8)];swell(17.2,.8,.5,120,1700);H(17.64,1.0,1.0);rumble(17.6,1.0,1.3)
CUTS(18.64);put(18.7,TAP,.24);[put(18.8+i*.28,G_+"Stone Scrape Single .wav",.32,trim=.22) for i in range(6)];
CUTS(20.86,WD);fire(20.86,1.9,.36);put(20.9,TAP,.24);
CUTS(22.83);swell(22.85,1.2,.36,900,200);
CUTS(24.24,WS);[put(24.28+i*.09,POP,.18) for i in range(9)];chime(24.54,.24)
CUTS(25.84);wind(25.9,1.6,.22,400,1600);put(26.76,THUD,.86,trim=.6);impact(26.76,.7)
CUTS(27.57,WD);H(27.62,1.0,.9);rumble(29.2,2.0,1.7);H(29.40,1.0,1.0);[put(29.45+i*.13,G_+"Stone Scrape Single .wav",.38,trim=.2) for i in range(8)];swell(29.45,.8,.46,1500,120);put(30.4,POP,.26);put(32.42,SWISH,.34);swell(33.0,.9,.34,200,1600);chime(33.86,.30)
CUTS(34.07,WS);swell(34.05,1.15,.36,1500,150);H(34.37,.94,.9);[tk(34.35+i*.09,.12,392+30*i) for i in range(15)];put(35.0,POP,.28)
CUTS(36.35);[(put(36.45+i*.38,POP,.34),chime(36.47+i*.38,.20)) for i in range(4)];rumble(36.5,2.1,.8)
CUTS(38.74,WD);put(38.8,TAP,.22);swell(39.6,1.9,.40,1300,160);[put(39.7+i*.16,G_+"Stone Scrape Single .wav",.28,trim=.18) for i in range(11)];H(40.82,1.0,1.0)
CUTS(42.34);put(42.4,TAP,.24);put(42.98,SWISH,.40);H(43.2,.96,.9)
CUTS(44.43,WS);[put(44.5+i*.18,POP,.26) for i in range(4)];H(46.1,.92,.8);[(put(47.4+i*.13,POP,.30),tk(47.4+i*.13,.18,523+66*i)) for i in range(5)];
CUTS(49.26);put(49.32,TAP,.24);wind(49.3,1.5,.30,150,900);
CUTS(50.86,WD);fire(50.9,2.3,.42);rumble(50.9,2.3,1.3);swell(50.9,2.0,.42,150,1700);
CUTS(53.2,WS);H(53.42,1.0,1.0);fire(53.2,1.7,.44);rumble(53.2,1.7,1.5);H(54.28,.90,.8);chime(54.3,.30)
'''.replace('WTR',W)
open('snd26.py','w').write(q[:i]+fx+q[j:])
