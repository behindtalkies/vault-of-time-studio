import runpy,cv2,sys,math
sys.path.insert(0,'/home/claude/w/kit/engine')
G=runpy.run_path('/home/claude/w/kit/scenes/h02.py');globals().update({k:v for k,v in G.items() if not k.startswith('__')})
v=orbit(0,(0,186,270,150,1450,650),(1,186,270,150,1450,650));f=v.draw();c=ctx(f)
ln3(c,v,N3,CY,26,5);ln3(c,v,S3L,OG2,26,5);ln3(c,v,CR,YE,9,5,.8)
x,y,_=v(*C0,4)
import cairocffi as CC
def big(x,y,q,a_,b_):
    r=30*q
    def sh(e):c.new_path();c.move_to(x,y-r*2.5-e*1.6);c.curve_to(x+r*.35,y-r*1.45,x+r+e,y-r*.75,x+r+e,y);c.arc(x,y,r+e,0,math.pi);c.curve_to(x-r-e,y-r*.75,x-r*.35,y-r*1.45,x,y-r*2.5-e*1.6);c.close_path()
    for k in range(14):sh(12+k*5);rgb(c,(8,16,30),.035);c.fill()
    sh(13);rgb(c,WH,1);c.fill();g=CC.RadialGradient(x-r*.35,y-r*.35,r*.1,x,y-r*.2,r*1.9)
    g.add_color_stop_rgba(0,*[v/255 for v in a_],1);g.add_color_stop_rgba(1,*[v/255 for v in b_],1);sh(0);c.set_source(g);c.fill()
    c.save();sh(0);c.clip();c.new_path();c.arc(x,y,r*.80,.25*math.pi,.62*math.pi);c.set_line_width(r*.10);rgb(c,WH,.45);c.stroke();c.restore();c.save();c.translate(x-r*.42,y-r*.30);c.rotate(.5);c.scale(.55,1);c.new_path();c.arc(0,0,r*.27,0,7);c.restore();rgb(c,WH,.92);c.fill()
big(x-262,y-150,4.9,(130,232,255),(0,104,220));big(x+262,y-150,4.9,(255,196,96),(226,74,0))
glow(c,'2 DROPS',215,W/2,250,1.,0,9,YE,-3);glow(c,'2 SEAS',215,W/2,470,1.,0,9,CY,-3)
c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite('/home/claude/w/s2/thumb.png',f[...,:3])
