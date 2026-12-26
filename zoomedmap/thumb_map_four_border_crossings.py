import os;os.chdir('/home/claude/v24')
src=open('r24.py').read().replace('W,H,FPS,DUR=1080,1920','W,H,FPS,DUR=2160,3840');exec(src[:src.index("if __name__=='__main__'")])
v=cv_(1000,745,330,-150,.62,2900,2250);f,c=mp(v,TC,16);wall(c,v,520,2580,40,(255,50,44),.72,0)
bus(c,v,1000,742,.42,6.4);c._s.flush();cv2.imwrite('/home/claude/thumb24/map.png',f[...,:3])
