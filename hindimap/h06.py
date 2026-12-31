import size;size.tall(63.2)
from engine import *
import os
CYN,OG2,WB=(50,200,255),(255,130,40),(60,160,255);RT=json.load(open(KIT+'data/s7route.json'));BA=Lay(KIT+'data/map_india.png',30,66,40,0);B=json.load(open(KIT+'data/india.json'))
P0=[tuple(p) for p in RT['r']];P=[P0[0]]
for p in P0[1:]:
    if math.hypot(p[0]-P[-1][0],p[1]-P[-1][1])>.012:P.append(p)
D=[0.]
for a,b in zip(P,P[1:]):D.append(D[-1]+math.hypot((b[0]-a[0])*math.cos(math.radians(a[1])),b[1]-a[1]))
D=np.array(D)/D[-1];PX,PY=np.array(P)[:,0],np.array(P)[:,1]
def at(u):return float(np.interp(u,D,PX)),float(np.interp(u,D,PY))
def seg(u0,u1,n=None):
    us=[u0]+[d for d in D if u0<d<u1]+[u1];return [at(u) for u in us]
def uof(n):i=[k for a,k in RT['st'] if a==n][0];q=P0[i];return float(D[np.hypot(PX-q[0],PY-q[1]).argmin()])
DB,KK=(94.91,27.48),(77.548,8.086)
def label2(c,s,q,x,y,t,a,b,col,rot=-3):j=s.split('|');[glow(c,s_,q,x,y+(i-(len(j)-1)/2)*q*1.13,t,a+.08*i,b,col,rot) for i,s_ in enumerate(j)]
RED_,GRY=(214,40,44),(236,238,242)
def rails(c,cam,u,al=1.,w=7,col=OG2,t=0):                # track on the map: dark bed, glowing line, sleepers of light
    Q=[cam(*p)[:2] for p in seg(0,1)]
    if al>0 and u<1:path(c,Q);c.set_line_width(w*.9);rgb(c,(255,255,255),.30*al);c.set_dash((10,14));c.stroke();c.set_dash([])
    if u>0:gline(c,[cam(*p)[:2] for p in seg(0,max(.0005,u))],col,w,al)
def train(c,cam,u,q=1.,n=7,rev=0,cc=RED_):                        # top view of a train that bends along the track
    s=-1 if rev else 1;Q=[cam(*at(clip(u-s*d))) for d in np.linspace(0,.16*max(1.,q*1.5),420)];T=[(0.,Q[0])]
    for a,b in zip(Q,Q[1:]):T.append((T[-1][0]+math.hypot(b[0]-a[0],b[1]-a[1]),b))
    L=np.array([a for a,_ in T]);X=np.array([b[0] for _,b in T]);Y=np.array([b[1] for _,b in T]);ln,gp,wd=58*q,8*q,27*q;x0,y0=X[0],Y[0]
    for k in range(n-1,-1,-1):
        a=k*(ln+gp);b=a+ln
        if a>L[-1]:continue
        xa,ya,xb,yb=np.interp(a,L,X),np.interp(a,L,Y),np.interp(min(b,L[-1]),L,X),np.interp(min(b,L[-1]),L,Y);an=math.atan2(ya-yb,xa-xb);c.save();c.translate((xa+xb)/2,(ya+yb)/2);c.save();c.translate(5*q,9*q);c.rotate(an);rr_(c,-ln/2,-wd/2,ln,wd,6*q);rgb(c,(0,0,0),.42);c.fill();c.restore();c.rotate(an)
        if k==0:c.new_path();c.move_to(-ln/2,-wd/2);c.line_to(ln*.28,-wd/2);c.curve_to(ln*.56,-wd/2,ln*.56,wd/2,ln*.28,wd/2);c.line_to(-ln/2,wd/2);c.close_path();col=(255,196,40)
        else:rr_(c,-ln/2,-wd/2,ln,wd,6*q);col=cc
        rgb(c,col,1);c.fill_preserve();c.set_line_width(4*q);rgb(c,WH,1);c.stroke()
        if k==0:c.rectangle(ln*.12,-wd*.32,ln*.16,wd*.64);rgb(c,(24,44,80),1);c.fill();c.rectangle(-ln*.40,-wd*.18,ln*.38,wd*.36);rgb(c,(214,60,44),1);c.fill()
        else:
            c.rectangle(-ln*.42,-wd*.17,ln*.84,wd*.34);rgb(c,GRY,1);c.fill()
            for j in(-1,0,1):c.new_path();c.arc(j*ln*.26,0,wd*.11,0,7);rgb(c,(130,140,156),1);c.fill()
        c.restore()
    return x0,y0
# ---------- side view train through different lands ----------
NS=np.random.default_rng(4).random((400,4))
def coach(c,x,y,q,t,k,nt):
    c.save();c.translate(x,y);c.scale(q,q)
    for wx in(-150,-112,112,150):
        c.new_path();c.arc(wx,58,19,0,7);rgb(c,(36,40,48),1);c.fill();c.new_path();c.arc(wx,58,8,0,7);rgb(c,(150,156,166),1);c.fill();c.save();c.translate(wx,58);c.rotate(t*16);c.set_line_width(3);rgb(c,(180,186,196),1);path(c,[(-15,0),(15,0)]);c.stroke();c.restore()
    c.rectangle(-190,36,380,14);rgb(c,(44,48,58),1);c.fill()
    if k==0:
        c.new_path();c.move_to(-196,40);c.line_to(-196,-74);c.line_to(120,-74);c.curve_to(170,-74,196,-30,204,40);c.close_path();rgb(c,(255,190,36),1);c.fill_preserve();c.set_line_width(5);rgb(c,WH,1);c.stroke();c.rectangle(-194,-12,392,24);rgb(c,(206,44,36),1);c.fill();path(c,[(120,-58),(146,-54),(172,-16),(120,-16)],True);rgb(c,(30,52,84),1);c.fill()
        for j in range(5):c.rectangle(-170+52*j,-58,36,28);rgb(c,(150,110,30),1);c.fill()
        path(c,[(-60,-76),(-90,-112),(-50,-140)]);c.set_line_width(6);rgb(c,(60,66,78),1);c.stroke();path(c,[(-84,-142),(-16,-142)]);c.stroke()
        if nt>.05:
            g=C.LinearGradient(200,0,900,0);g.add_color_stop_rgba(0,1,.95,.7,.55*nt);g.add_color_stop_rgba(1,1,.95,.7,0);path(c,[(196,10),(900,-60),(900,130),(196,26)],True);c.set_source(g);c.fill()
    else:
        rr_(c,-196,-74,392,114,14);rgb(c,RED_,1);c.fill_preserve();c.set_line_width(5);rgb(c,WH,1);c.stroke();c.rectangle(-193,-44,386,44);rgb(c,GRY,1);c.fill()
        for j in range(8):
            rr_(c,-176+45*j,-38,34,32,5);w=(255,214,120) if nt>.4 else (60,92,130);rgb(c,w,1);c.fill()
            if (j*3+k)%4==0:c.new_path();c.arc(-159+45*j,-20,8,0,7);rgb(c,(70,44,34),1);c.fill();c.rectangle(-168+45*j,-14,18,8);c.fill()
    c.restore()
def hills(c,t,sp,y,am,wl,col,seed,al=1.):
    c.new_path();c.move_to(-10,H);[c.line_to(x,y-am*(.5*math.sin((x+t*sp)/wl+seed)+.32*math.sin((x+t*sp)/wl*2.3+seed*2)+.18*math.sin((x+t*sp)/wl*4.7+seed))) for x in range(-10,W+30,14)];c.line_to(W+20,H);c.close_path();rgb(c,col,al);c.fill()
NOW=[0.]
def scene(kind,t,a,nt=0.,x0=None):
    t=NOW[0];a=float(np.interp(a,OLD,NEW))
    sky={'tea':((236,196,120),(250,236,214)),'plain':((240,190,96),(255,240,210)),'coast':((236,176,70),(255,226,176)),'palm':((226,170,90),(214,226,255)),'dawn':((190,130,110),(130,190,255))}[kind];k=np.linspace(0,1,H)[:,None,None]**.8;f=np.empty((H,W,4),np.uint8);s=(np.float32(sky[0])*(1-k)+np.float32(sky[1])*k)
    s=s*(1-nt)+(np.float32([74,34,16])*(1-k)+np.float32([110,60,34])*k)*nt;f[...,:3]=s;f[...,3]=255;c=ctx(f);T=t-a+3;d=lambda col:tuple(int(v*(1-.62*nt)*(1-.0*j)+(12,20,44)[j]*nt) for j,v in enumerate(col))
    if nt>.3:
        for x,y,z,_ in NS[:110]:c.new_path();c.arc(x*W,y*900,1.2+2.6*z,0,7);rgb(c,WH,nt*(.4+.6*abs(math.sin(t*2+x*20))));c.fill()
        c.new_path();c.arc(760,770,58,0,7);rgb(c,(255,248,220),nt**4);c.fill()
    elif kind=='dawn':
        g=C.RadialGradient(W/2,930,20,W/2,930,520);g.add_color_stop_rgba(0,1,.93,.6,1);g.add_color_stop_rgba(.25,1,.75,.4,.7);g.add_color_stop_rgba(1,1,.7,.4,0);c.set_source(g);c.paint()
    if kind in('tea','dawn'):
        hills(c,T,16,960,170,260,d((92,132,150)),1);hills(c,T,40,1080,120,210,d((60,128,92)),2);hills(c,T,90,1190,70,260,d((52,146,66)),4)
        for r_ in range(7):
            y=1210+r_*r_*7+r_*22;sp=110+r_*42;q=.55+r_*.13;st=92*q
            for i in range(int(W/st)+3):
                x=((i*st-T*sp)%(W+2*st))-st
                if y<1370 or y>1590:c.save();c.translate(x,y);c.scale(q,q*.62);c.new_path();c.arc(0,0,52,0,7);c.restore();rgb(c,d((34,120+(i*7)%22,48)),1);c.fill();c.save();c.translate(x-6*q,y-9*q);c.scale(q,q*.5);c.new_path();c.arc(0,0,38,0,7);c.restore();rgb(c,d((82,178,70)),1);c.fill()
    elif kind=='plain':
        hills(c,T,14,1040,40,330,d((120,164,140)),2);c.rectangle(0,1050,W,H);rgb(c,d((120,180,66)),1);c.fill()
        for i in range(9):
            y=1066+i*i*5;c.rectangle(0,y,W,5+i*1.4);rgb(c,d((150,206,84) if i%2 else (92,150,56)),1);c.fill()
        for i in range(4):
            x=((i*430-T*150)%(W+400))-200;c.save();c.translate(x,1230);c.scale(1,.26);c.new_path();c.arc(0,0,170,0,7);c.restore();rgb(c,d((150,206,240)),1);c.fill()
            hx=((i*430+230-T*95)%(W+400))-200;SC(hut)(c,hx,1140,.9) if False else None
            c.rectangle(hx-6,1070,12,80);rgb(c,d((110,78,50)),1);c.fill();c.new_path();c.arc(hx,1050,52,0,7);c.arc(hx-34,1076,36,0,7);c.arc(hx+36,1074,38,0,7);rgb(c,d((54,128,54)),1);c.fill()
    elif kind=='coast':
        c.rectangle(0,1010,W,H);rgb(c,d((26,132,190)),1);c.fill()
        for i in range(60):x=((NS[i,0]*1400-T*(20+50*NS[i,1]))%(W+200))-100;y=1024+240*NS[i,1];path(c,[(x,y),(x+26+60*NS[i,1],y)]);c.set_line_width(3+3*NS[i,1]);rgb(c,WH,.5*(1-.5*nt));c.stroke()
        for i in range(2):boat(c,((i*620+200-T*34)%(W+400))-200,1090+i*50,.55,t)
        hills(c,T,190,1300,20,190,d((236,206,140)),3);hills(c,T,210,1345,18,150,d((96,160,72)),5)
        for i in range(4):x=((i*330-T*200)%(W+300))-150;c.save();c.translate(x,1360);c.scale(1.1,1.1);palm(c,0,0,1.,t+i);c.restore()
    else:
        hills(c,T,14,1000,90,280,d((104,150,130)),1);c.rectangle(0,1090,W,260);rgb(c,d((96,180,190)),1);c.fill()
        for i in range(30):x=((NS[i,0]*1300-T*70)%(W+200))-100;y=1100+200*NS[i,1];path(c,[(x,y),(x+70,y)]);c.set_line_width(3);rgb(c,WH,.4);c.stroke()
        for i in range(7):x=((i*190-T*52)%(W+260))-130;c.save();c.translate(x,1105);c.scale(.75,.75);palm(c,0,0,1.,t+i*2);c.restore()
        fx=((900-T*60)%(W+500))-250;c.save();c.translate(fx,1215);path(c,[(-170,0),(-130,46),(130,46),(176,-6)],True);rgb(c,d((110,70,40)),1);c.fill();c.new_path();c.move_to(-120,2);c.curve_to(-110,-92,90,-92,110,2);c.close_path();rgb(c,d((214,170,100)),1);c.fill_preserve();c.set_line_width(4);rgb(c,d((140,100,56)),1);c.stroke();[(c.rectangle(-84+j*46,-44,26,24),rgb(c,d((90,60,40)),1),c.fill()) for j in range(4)];c.restore()
        hills(c,T,200,1360,14,170,d((74,152,64)),5)
    # track bed
    c.rectangle(0,1512,W,H);rgb(c,d((126,108,92)),1);c.fill();c.rectangle(0,1600,W,H);rgb(c,d((84,142,58)),1);c.fill()
    for i in range(24):x=((i*56-T*620)%(24*56))-60;c.rectangle(x,1530,30,14);rgb(c,d((214,208,198)),1);c.fill()
    c.rectangle(0,1518,W,9);rgb(c,d((226,230,238)),1);c.fill();X0=mix(300,x0 or 800,S(t,a,a+.8))+10*math.sin(t*1.7)
    for i in range(4):x=((i*430-T*640)%(4*430))-120;c.rectangle(x-7,1100,14,420);rgb(c,d((88,96,108)),1);c.fill();c.rectangle(x-7,1180,150,9);c.fill()
    path(c,[(-10,1240),(W+10,1240)]);c.set_line_width(4);rgb(c,d((60,66,76)),1);c.stroke()
    for k in range(4,-1,-1):coach(c,X0-k*404*1.02,1440+2.5*math.sin(t*19+k*1.3),1.02,t,k,nt)
    for i in range(60):
        x=((NS[i,0]*1700-T*(820+260*NS[i,2]))%(W+240))-120;y=1700+260*NS[i,1];c.save();c.translate(x,y);[(path(c,[(j*9,0),(j*17,-34-30*NS[i,2])]),c.set_line_width(7),rgb(c,d((66,132,48)),1),c.stroke()) for j in(-1,0,1)];c.restore()
    c._s.flush();Z=1.24;M_=np.float32([[Z,0,W*.62*(1-Z)],[0,Z,1290*(1-Z)-30]]);g=cv2.warpAffine(f,M_,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);g[...,3]=255;f=np.ascontiguousarray(g);return f,ctx(f)
# ---------- A hook ----------
def A(t):
    cam=zc(t,(0,82.3,25.3,30,20,0),(4.3,82.3,24.3,33.5,14,1),(8.2,83.3,22.3,35,8,-1),(11.3,83.5,21.6,36.5,6,1));f=paint(cam,[BA],fog=.3);c=ctx(f);area(c,cam,B['INDIA'],YL,.05,6,1)
    a,b=cam(77.2,36.9)[:2],cam(77.55,8.1)[:2];al=1-S(t,4.0,4.5)
    if al>0:dim(c,a,b,S(t,.05,1.2)*al,CYN)
    hl(c,'INDIA: 3,200 KM',122,t,.25,4.25,CYN,y=250);u=S(t,3.4,7.0)
    if t>3.3:rails(c,cam,u,1,8);train(c,cam,max(.004,u),1.25)
    label2(c,'THIS TRAIN:|4,150 KM!',134,W/2,270,t,4.5,8.0,OG2);label2(c,'LONGER THAN|INDIA ITSELF?',128,W/2,270,t,8.2,10.5,YE);hl(c,'HOW?',230,t,10.6,11.3,YE,y=290);return f,c
def B1(t):
    if t<14.95:
        f,c=scene('tea',t,11.3,0,760);hl(c,'VIVEK EXPRESS',138,t,11.5,14.95,YE,y=300);hl(c,"INDIA'S LONGEST RAIL ROUTE",70,t,12.7,14.95,CYN,y=450);return f,c
    cam=zc(t,(14.95,85.0,20.8,37.5,14,0),(24.4,85.2,20.0,40,8,1));f=paint(cam,[BA],fog=.25);c=ctx(f);area(c,cam,B['INDIA'],YL,.05,6,1);a,b=cam(*DB)[:2],cam(*KK)[:2]
    dot(c,a,1.2,'Dibrugarh',-60,-80,74,GR);dot(c,b,1.2,'Kanyakumari',120,74,74,RE);rails(c,cam,S(t,15.0,15.25)*.999 if t<15.38 else 0,1-S(t,15.35,15.8),7);gline(c,part([a,b],S(t,15.5,17.8)),CYN,8,1);hl(c,'ASSAM TO KANYAKUMARI',92,t,14.99,15.33,OG2,y=250) if t<15.36 else None
    hl(c,'STRAIGHT LINE',130,t,15.4,18.3,CYN,y=250);hl(c,'ONLY 2,800 KM',134,t,18.4,20.8,YE,y=250)
    if t>21.9:
        p=.55+.45*math.sin(t*6);path(c,part([a,b],1));c.set_dash((30,26));c.set_line_width(10);rgb(c,RE,p);c.stroke();c.set_dash([]);x,y,_=cam(86.6,16.2);nosign(c,x,y,120*pop(t,22.1))
    lay(c,'Bay of Bengal',76,cam(89.0,10.6)[0],cam(89,10.6)[1],t,20.2,99,-4);hl(c,'THE SEA!',190,t,22.05,24.4,WB,y=260);return f,c
KU=[(24.4,0),(26.6,.06),(31.4,.13),(32.0,.22),(34.1,.40)]
def Cc(t):
    if t<26.6:
        u=S(t,24.4,27.2)*.11+.075;x,y=at(u);cam=zc(t,(24.4,88.0,22.0,44,16,0),(25.5,92.5,26.0,104,22,-2),(26.7,92.6,25.8,110,22,-2));f=paint(cam,[BA],fog=.2);c=ctx(f);area(c,cam,B['INDIA'],YL,.0,6,1);rails(c,cam,u,1,9);train(c,cam,u,1.5);hl(c,'SO IT GOES AROUND',108,t,24.7,26.6,OG2,y=260);return f,c
    if t<28.55:f,c=scene('tea',t,26.6,0,820);label2(c,'ASSAM|TEA GARDENS',138,W/2,340,t,26.8,28.55,GR);return f,c
    if t<31.35:
        f,c=scene('dawn',t,28.55,0,760);hl(c,'NEXT MORNING...',124,t,28.75,29.75,CYN,y=310);label2(c,'STILL VERY|FAR AWAY!',148,W/2,350,t,29.85,31.35,YE);return f,c
    if t<32.35:
        u=mix(.285,.375,(t-31.35)/1.0);x,y=at(u);cam=zc(t,(31.3,x+.2,y+.5,92,30,-6),(32.4,x+.2,y+.5,100,34,2));f=paint(cam,[BA],fog=.45);c=ctx(f);area(c,cam,B['INDIA'],YL,.0,6,1);area(c,cam,B['WEST BENGAL'],GR,.20,5,1);rails(c,cam,u,1,10);train(c,cam,u,1.7);hl(c,'BENGAL PLAINS',134,t,31.45,32.35,GR,y=290);return f,c
    if t<32.35:f,c=scene('plain',t,31.35,0,800);hl(c,'BENGAL PLAINS',134,t,31.45,32.35,GR,y=310);return f,c
    f,c=scene('coast',t,32.35,0,800);hl(c,'THE EAST COAST',130,t,32.45,33.9,CYN,y=310);return f,c
def Cd(t):f,c=scene('palm',t,33.35,0,820);hl(c,'KERALA PALMS',136,t,33.45,34.3,GR,y=310);return f,c
ST8=['ASSAM','NAGALAND','WEST BENGAL','BIHAR','ODISHA','ANDHRA PRADESH','TAMIL NADU','KERALA'];CL8=[(90,210,110),(255,170,60),(255,214,70),(240,110,120),(80,190,250),(190,130,250),(255,130,60),(70,220,190)]
US=[uof(n) for n,_ in RT['st']]
def Dd(t):
    if t<39.75:
        cam=zc(t,(34.3,84.6,20.8,38,10,0),(39.75,84.6,20.2,41,5,1));f=paint(cam,[BA],fog=.2);c=ctx(f);area(c,cam,B['INDIA'],YL,.03,5,1);n=0
        for i,(s,cl) in enumerate(zip(ST8,CL8)):
            a=S(t,34.35+.13*i,34.6+.13*i)
            if a>0:area(c,cam,B[s],cl,.38*a,4,a);n=i+1
        rails(c,cam,1,1,7)
        k=int(clip((t-35.35)/1.35)*len(US))
        for u in US[:k]:x,y,_=cam(*at(u));c.new_path();c.arc(x,y,11,0,7);rgb(c,WH,1);c.fill_preserve();c.set_line_width(5);rgb(c,(200,40,40),1);c.stroke()
        train(c,cam,clip((t-34.3)/7+.1),1.2);hl(c,f'{max(1,n)} STATES' if n>1 else '1 STATE',160,t,34.3,35.3,YE,y=260) if t<35.3 else None;hl(c,'50+ STATIONS',150,t,35.4,37.15,OG2,y=260);hl(c,'AND THE TIME?',136,t,37.25,39.75,CYN,y=260);return f,c
    w=(t-39.75)/(42.1-39.75);nt=.5-.5*math.cos(w*3*2*math.pi);f,c=scene('coast',t,39.75,nt,800);n=min(3,int(w*3+.62));hl(c,'75 HOURS',190,t,39.85,41.05,YE,y=300);hl(c,'3 NIGHTS!',180,t,41.1,42.1,CYN,y=300)
    for i in range(3):
        if n>i:c.new_path();c.arc(W/2-170+(i-1)*150,520,50,0,7);rgb(c,(255,240,190),1);c.fill();c.new_path();c.arc(W/2-170+(i-1)*150+22,506,43,0,7);rgb(c,(40,50,90),1);c.fill()
    return f,c
SG=(103.99,1.36);DL=(77.1,28.57)
def gc(a,b,n=60):
    v=lambda p:np.array([math.cos(math.radians(p[1]))*math.cos(math.radians(p[0])),math.cos(math.radians(p[1]))*math.sin(math.radians(p[0])),math.sin(math.radians(p[1]))]);A_,B_=v(a),v(b);w=math.acos(A_@B_);o=[]
    for i in range(n+1):k=i/n;q=(math.sin((1-k)*w)*A_+math.sin(k*w)*B_)/math.sin(w);o.append((math.degrees(math.atan2(q[1],q[0])),math.degrees(math.asin(q[2])),.0+.05*math.sin(math.pi*k)))
    return o
GC=gc(DL,SG)
def plane(c,x,y,an,q):
    c.save();c.translate(x,y);c.rotate(an);c.scale(q,q);c.new_path();c.move_to(70,0);c.curve_to(60,-14,30,-13,14,-13);c.line_to(-22,-68);c.line_to(-42,-68);c.line_to(-20,-13);c.line_to(-52,-11);c.line_to(-68,-32);c.line_to(-80,-32);c.line_to(-70,0);c.line_to(-80,32);c.line_to(-68,32);c.line_to(-52,11);c.line_to(-20,13);c.line_to(-42,68);c.line_to(-22,68);c.line_to(14,13);c.curve_to(30,13,60,14,70,0);c.close_path();rgb(c,WH,1);c.fill_preserve();c.set_line_width(5);rgb(c,(30,60,110),1);c.stroke();c.restore()
def Ee(t):
    g=G_(t,(42.1,86,23,1200),(47.05,91,19,1500));f=g.draw();c=ctx(f);area(c,g,B['INDIA'],YL,.06,5,1);rails(c,g,1,.9,5);u=S(t,42.8,45.4);Q=[g(*p)[:2] for p in GC];gline(c,part(Q,max(.02,u)),CYN,7,1);k=min(len(Q)-2,int(u*(len(Q)-1)));q=part(Q,max(.02,u))[-1];plane(c,q[0],q[1],math.atan2(Q[k+1][1]-Q[k][1],Q[k+1][0]-Q[k][0]),1.0)
    a,b=g(*DL)[:2],g(*SG)[:2];dot(c,a,1.,'Delhi',-30,-70,74,CYN);dot(c,b,pop(t,45.0),'Singapore',-60,84,78,RE);hl(c,'SAME DISTANCE AS',108,t,42.3,44.5,CYN,y=250);label2(c,'DELHI TO|SINGAPORE!',150,W/2,290,t,44.6,47.05,YE);return f,c
SIX=[(.06,0),(.38,0),(.70,0),(.22,1),(.54,1),(.86,1)]
def Ff(t):
    if t<57.25:
        cam=zc(t,(47.05,84.6,20.8,37,10,0),(52.4,84.6,20.4,40,6,1),(57.25,84.8,20.0,42,6,-1));f=paint(cam,[BA],fog=.2);c=ctx(f);area(c,cam,B['INDIA'],YL,.05,6,1);rails(c,cam,1,1,8);n=0
        for i,(u,rv) in enumerate(SIX):
            if t>52.0+.28*i:
                v=clip(u+(-1 if rv else 1)*(t-52)*.007);q=.92*pop(t,52.0+.28*i);train(c,cam,v,max(.05,q),3,rv,(36,104,220) if rv else RED_);n+=1
        if t<52:train(c,cam,.04+(t-47)*.03,1.25)
        hl(c,'IT RUNS EVERY DAY',112,t,48.9,50.8,CYN,y=250);hl(c,'RIGHT NOW...',140,t,50.9,52.0,CYN,y=250)
        if t>=52:label2(c,f'ABOUT {max(1,n)}|AT ONCE!',150,W/2,290,t,52.05,57.2,YE)
        lay(c,'Dibrugarh',58,cam(94.0,29.2)[0]-20,cam(94,28.6)[1],t,47.2,99,-3);lay(c,'Kanyakumari',58,cam(78.0,6.7)[0]+60,cam(78,6.9)[1],t,47.2,99,-3);return f,c
    nt=S(t,57.3,58.9);f,c=scene('palm',t,57.25,nt,760);label2(c,'3 NIGHTS|ON THIS TRAIN?',132,W/2,320,t,57.4,99,YE);return f,c
# scenes above were drawn on an older clock; this table moves them to the real voice times
OLD=[0,.85,3.3,4.5,8.2,10.6,11.3,12.7,14.95,15.35,18.4,20.8,22.05,24.4,26.6,28.55,29.85,31.35,32.35,33.35,34.3,34.35,35.4,37.25,39.75,41.1,42.1,42.3,44.6,47.05,48.9,50.9,52.0,57.25,57.4,61]
NEW=[0,.85,4.4,5.7,8.35,10.76,11.5,13.25,15.15,18.2,20.6,22.7,24.15,25.2,27.4,29.35,30.75,32.3,33.7,35.4,38.4,38.55,39.6,41.3,42.0,43.65,45.3,45.5,47.3,48.85,50.65,52.3,54.75,58.65,58.9,63.2]
def RT_(fn):
    def g(t):NOW[0]=t;return fn(float(np.interp(t,NEW,OLD))+1e-6)
    return g
CUT=[11.5,25.2,35.4,38.4,45.3,48.85]
SCN=[RT_(q) for q in(A,B1,Cc,Cd,Dd,Ee,Ff)]
