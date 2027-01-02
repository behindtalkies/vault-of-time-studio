import sys;from PIL import Image,ImageDraw,ImageFont;sys.argv=['x'];exec(open('/home/claude/war/kit/scenes/torpedo.py').read())
f=clip3('hit',HU,zoom=1.16,cx=.72,cy=.62);f=moody(f,1,1.12);f=rays(f,2.,.22);c=ctx(f);motes(c,2.)
g=C.LinearGradient(0,0,0,760);g.add_color_stop_rgba(0,.0,.05,.09,.80);g.add_color_stop_rgba(1,0,.05,.09,0);c.set_source(g);c.rectangle(0,0,W,760);c.fill()
def big(s,px,y,col,bar=None):
    q=text(s,px,col,XB);p=max(36,px//3);c.save();c.translate(W/2,y);c.rotate(math.radians(-2))
    if bar:rgb(c,(0,0,0),.4);c.rectangle(-q[1]/2+p-44,-px*.62+10,q[1]-2*p+88,px*1.22);c.fill();rgb(c,bar,1);c.rectangle(-q[1]/2+p-44,-px*.62,q[1]-2*p+88,px*1.22);c.fill()
    if bar:
        import engine as _e
        f0=ImageFont.truetype(XB,px);l,tt,r,b=f0.getbbox(s);im=Image.new('RGBA',(r-l+2*p,b-tt+2*p),(0,0,0,0));ImageDraw.Draw(im).text((p-l,p-tt),s,font=f0,fill=col+(255,));a=np.array(im).astype(np.float32);k=a[...,3:]/255;q=(surf(np.dstack([a[...,2::-1]*k,a[...,3]])),)+tuple(q[1:])
    c.set_source_surface(q[0],-q[1]/2,-q[2]/2);c.paint();c.restore()
big('PERFECT HIT',160,290,WH);big('ZERO BOOM',158,500,(12,16,26),(255,212,20));mark(c)
xmark(c,W*.80,1010,120,1);cv2.imwrite('/home/claude/war/short2/thumb.jpg',f[...,:3],[1,93])
