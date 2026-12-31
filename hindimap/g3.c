// small 3D renderer: triangles, z-buffer, sun shadows, window and road patterns, a layer of smoke near the ground
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned char u8;
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;}
static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
static inline unsigned hu(int i,int j){unsigned n=(unsigned)i*374761393u+(unsigned)j*668265263u;n=(n^(n>>13))*1274126177u;return n^(n>>16);}
static inline float hf(int i,int j){return (hu(i,j)&0xffff)/65535.f;}
static float vn(float x,float y){float fx=floorf(x),fy=floorf(y);int i=(int)fx,j=(int)fy;float a=x-fx,b=y-fy;a=a*a*(3-2*a);b=b*b*(3-2*b);return (hf(i,j)*(1-a)+hf(i+1,j)*a)*(1-b)+(hf(i,j+1)*(1-a)+hf(i+1,j+1)*a)*b;}
static float fbm(float x,float y){return .5f*vn(x,y)+.27f*vn(x*2.1f+7,y*2.1f)+.15f*vn(x*4.3f,y*4.3f+3)+.08f*vn(x*8.7f,y*8.7f);}
// line that stays smooth far away: width w, pixel footprint fp
static inline float ln(float x,float w,float fp){float a=fabsf(x)-w;return cl(.5f-a/(fp+1e-4f),0,1);}
// v: n*3*3 pos, nr: n*3, col: n*3 (0..1), mat: n, uv: n*3*2
// cam: px,py,pz, r(3), u(3), f(3), focal, cx, cy ; sun(3)
void g3(int n,const float*v,const float*nr,const float*col,const int*mat,const float*uv,const float*cam,const float*sun,const float*sunc,const float*amb,
 const float*skyt,const float*skyh,float fogk,const float*sm /*height,density,r,g,b,soft,time*/,const float*sb /*shadow box cx,cy,half*/,int W,int H,int SS,float t,u8*out,float*dep){
 int w=W*SS,h=H*SS,SM=2048;float*zb=malloc(sizeof(float)*w*h);int*id=malloc(sizeof(int)*w*h);float*bu=malloc(sizeof(float)*w*h*2);float*sh=malloc(sizeof(float)*SM*SM);
 for(int i=0;i<w*h;i++){zb[i]=0;id[i]=-1;}for(int i=0;i<SM*SM;i++)sh[i]=-1e9f;
 // sun frame
 float S[3]={sun[0],sun[1],sun[2]},A[3]={-S[1],S[0],0};float l=sqrtf(A[0]*A[0]+A[1]*A[1])+1e-6f;A[0]/=l;A[1]/=l;float B[3]={S[1]*A[2]-S[2]*A[1],S[2]*A[0]-S[0]*A[2],S[0]*A[1]-S[1]*A[0]};float k=SM*.5f/sb[2];
 for(int i=0;i<n;i++){if(mat[i]==9)continue;float p[3][3];for(int q=0;q<3;q++){const float*a=v+i*9+q*3;float x=a[0]-sb[0],y=a[1]-sb[1],z=a[2];p[q][0]=(x*A[0]+y*A[1])*k+SM*.5f;p[q][1]=(x*B[0]+y*B[1]+z*B[2])*k+SM*.5f;p[q][2]=x*S[0]+y*S[1]+z*S[2];}
  float D=(p[1][0]-p[0][0])*(p[2][1]-p[0][1])-(p[2][0]-p[0][0])*(p[1][1]-p[0][1]);if(fabsf(D)<1e-6f)continue;
  int x0=(int)floorf(fminf(p[0][0],fminf(p[1][0],p[2][0]))),x1=(int)ceilf(fmaxf(p[0][0],fmaxf(p[1][0],p[2][0]))),y0=(int)floorf(fminf(p[0][1],fminf(p[1][1],p[2][1]))),y1=(int)ceilf(fmaxf(p[0][1],fmaxf(p[1][1],p[2][1])));
  if(x0<0)x0=0;if(y0<0)y0=0;if(x1>SM-1)x1=SM-1;if(y1>SM-1)y1=SM-1;
  for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){float a=((p[1][0]-x)*(p[2][1]-y)-(p[2][0]-x)*(p[1][1]-y))/D,b=((p[2][0]-x)*(p[0][1]-y)-(p[0][0]-x)*(p[2][1]-y))/D,c=1-a-b;if(a<0||b<0||c<0)continue;float z=a*p[0][2]+b*p[1][2]+c*p[2][2];if(z>sh[y*SM+x])sh[y*SM+x]=z;}}
 const float*r=cam+3,*u=cam+6,*f=cam+9;float fo=cam[12]*SS,cx=cam[13]*SS,cy=cam[14]*SS;const float NR=.3f;
 #pragma omp parallel for schedule(static)
 for(int th=0;th<8;th++){int ya=h*th/8,yb=h*(th+1)/8;
  for(int i=0;i<n;i++){float c[3][5];int in=0;for(int q=0;q<3;q++){const float*a=v+i*9+q*3;float x=a[0]-cam[0],y=a[1]-cam[1],z=a[2]-cam[2];c[q][0]=x*r[0]+y*r[1]+z*r[2];c[q][1]=x*u[0]+y*u[1]+z*u[2];c[q][2]=x*f[0]+y*f[1]+z*f[2];c[q][3]=uv[i*6+q*2];c[q][4]=uv[i*6+q*2+1];in+=c[q][2]>NR;}
   if(!in)continue;float P[4][5];int m=0;if(in==3){memcpy(P,c,sizeof c);m=3;}else for(int q=0;q<3;q++){float*a=c[q],*b=c[(q+1)%3];if(a[2]>NR){memcpy(P[m++],a,20);}if((a[2]>NR)!=(b[2]>NR)){float s=(NR-a[2])/(b[2]-a[2]);for(int j=0;j<5;j++)P[m][j]=a[j]+(b[j]-a[j])*s;m++;}}
   for(int q=1;q+1<m;q++){float*T[3]={P[0],P[q],P[q+1]};float X[3],Y[3],I[3];for(int j=0;j<3;j++){I[j]=1/T[j][2];X[j]=cx+T[j][0]*fo*I[j];Y[j]=cy-T[j][1]*fo*I[j];}
    float D=(X[1]-X[0])*(Y[2]-Y[0])-(X[2]-X[0])*(Y[1]-Y[0]);if(fabsf(D)<1e-5f)continue;float mx=fminf(X[0],fminf(X[1],X[2])),Mx=fmaxf(X[0],fmaxf(X[1],X[2])),my=fminf(Y[0],fminf(Y[1],Y[2])),My=fmaxf(Y[0],fmaxf(Y[1],Y[2]));if(Mx<0||mx>w||My<ya||my>yb)continue;
    int x0=mx<0?0:(int)mx,x1=Mx>w-1?w-1:(int)Mx+1,y0=my<ya?ya:(int)my,y1=My>yb-1?yb-1:(int)My+1;if(x1>w-1)x1=w-1;if(y1>yb-1)y1=yb-1;float iD=1/D;
    float dax=-(Y[2]-Y[1])*iD,dbx=-(Y[0]-Y[2])*iD;
    for(int y=y0;y<=y1;y++){float py=y+.5f,px=x0+.5f;float a=((X[1]-px)*(Y[2]-py)-(X[2]-px)*(Y[1]-py))*iD,b=((X[2]-px)*(Y[0]-py)-(X[0]-px)*(Y[2]-py))*iD;
     for(int x=x0;x<=x1;x++,a+=dax,b+=dbx){float g=1-a-b;if(a<-1e-5f||b<-1e-5f||g<-1e-5f)continue;float z=a*I[0]+b*I[1]+g*I[2];int o=y*w+x;if(z>zb[o]){zb[o]=z;id[o]=i;bu[o*2]=(a*I[0]*T[0][3]+b*I[1]*T[1][3]+g*I[2]*T[2][3])/z;bu[o*2+1]=(a*I[0]*T[0][4]+b*I[1]*T[1][4]+g*I[2]*T[2][4])/z;}}}}}}
 #pragma omp parallel for schedule(dynamic,16)
 for(int Y=0;Y<H;Y++)for(int X=0;X<W;X++){float ac[3]={0},ad=0;
  for(int sy=0;sy<SS;sy++)for(int sx=0;sx<SS;sx++){int x=X*SS+sx,y=Y*SS+sy,o=y*w+x;float dx=(x+.5f-cx)/fo,dy=-(y+.5f-cy)/fo;float d[3]={f[0]+r[0]*dx+u[0]*dy,f[1]+r[1]*dx+u[1]*dy,f[2]+r[2]*dx+u[2]*dy};float L=sqrtf(d[0]*d[0]+d[1]*d[1]+d[2]*d[2]);float e=d[2]/L;float c[3];float sk=cl(e*2.2f+.05f,0,1);sk=sqrtf(sk);for(int j=0;j<3;j++)c[j]=skyh[j]*(1-sk)+skyt[j]*sk;float sd=(d[0]*S[0]+d[1]*S[1]+d[2]*S[2])/L;if(sd>0){float g=powf(sd,60)*.5f+powf(sd,900)*2.f;for(int j=0;j<3;j++)c[j]+=g*sunc[j]*.6f;}
   float z=1e5f;int i=id[o];
   if(i>=0){z=1/zb[o];float p[3]={cam[0]+d[0]*z,cam[1]+d[1]*z,cam[2]+d[2]*z};const float*N=nr+i*3;float nn[3]={N[0],N[1],N[2]};if(nn[0]*d[0]+nn[1]*d[1]+nn[2]*d[2]>0){nn[0]=-nn[0];nn[1]=-nn[1];nn[2]=-nn[2];}
    float a=bu[o*2],b=bu[o*2+1];float q[3]={col[i*3],col[i*3+1],col[i*3+2]};float em=0,gl=0;float fp=z/fo*1.2f;int m=mat[i];
    if(m==1||m==4){ // facade: a along wall, b up, 3.2 m floors, 2.6 m bays
     float bx=a/2.6f,by=b/3.2f;int ix=(int)floorf(bx),iy=(int)floorf(by);float ux=bx-ix-.5f,uy=by-iy-.52f;float fq=fp/2.8f;float ax=m==4?.44f:.31f,ay=m==4?.40f:.27f;float in=ln(ux,ax,fq)*ln(uy,ay,fq);in*=1-ss(.5f,1.6f,fq)*.35f;float hh=hf(ix+i/2*7,iy);float gc=.16f+.22f*hh;float gs[3]={gc*.62f,gc*.86f,gc*1.15f};float dirt=.93f+.07f*vn(a*.7f,b*.25f);for(int j=0;j<3;j++)q[j]=q[j]*dirt*(1-in)+gs[j]*in;gl=in*.5f;if(hh>sm[7])em=in*.9f;
     float sl=ln(by-floorf(by+.5f),.05f,fq);for(int j=0;j<3;j++)q[j]*=1-.18f*sl;}
    else if(m==2){ // city ground: roads every 60 m, 14 m wide
     float g=vn(p[0]*.08f,p[1]*.08f);float gx=p[0]-floorf(p[0]/60+.5f)*60,gy=p[1]-floorf(p[1]/60+.5f)*60;float rx=ln(gx,7,fp),ry=ln(gy,7,fp),rd=fmaxf(rx,ry);float base[3]={q[0]*(.86f+.25f*g),q[1]*(.86f+.25f*g),q[2]*(.86f+.25f*g)};float pv=fmaxf(ln(gx,9.4f,fp),ln(gy,9.4f,fp));for(int j=0;j<3;j++)base[j]=base[j]*(1-pv)+.62f*pv;float as=.20f+.04f*vn(p[0]*1.3f,p[1]*1.3f);float da=0;if(rx>.5f&&ry<.3f)da=ln(gx,.14f,fp)*(fmodf(p[1]+6000,8)<4.5f);if(ry>.5f&&rx<.3f)da=fmaxf(da,ln(gy,.14f,fp)*(fmodf(p[0]+6000,8)<4.5f));if(rx>.5f&&ry<.05f&&fabsf(gy)>7.6f&&fabsf(gy)<10.5f)da=fmaxf(da,ln(fmodf(gx+60,1.4f)-.7f,.33f,fp));if(ry>.5f&&rx<.05f&&fabsf(gx)>7.6f&&fabsf(gx)<10.5f)da=fmaxf(da,ln(fmodf(gy+60,1.4f)-.7f,.33f,fp));for(int j=0;j<3;j++){q[j]=base[j]*(1-rd)+as*(j==2?1.06f:1)*rd;q[j]=q[j]*(1-da*.8f)+.85f*da*.8f;}}
    else if(m==3)em=1;
    else if(m==5){float g=fbm(p[0]*.05f*sm[8],p[1]*.05f*sm[8]+p[2]*.03f);for(int j=0;j<3;j++)q[j]*=.72f+.56f*g;} // earth, rock
    else if(m==6){ // water
     float g=fbm(p[0]*.10f+t*.25f,p[1]*.16f+t*.1f),g2=vn(p[0]*2.6f+t*1.6f,p[1]*4.2f);float fr=powf(1-cl(-d[2]/L,0,1),4);for(int j=0;j<3;j++)q[j]=q[j]*(.75f+.5f*g)*(1-fr*.6f)+skyh[j]*fr*.6f;float k2=1-ss(.15f,1.2f,fp);if(g2>.86f)for(int j=0;j<3;j++)q[j]+=(g2-.86f)*1.5f*k2*ss(.006f,.03f,fp);gl=.2f;}
    else if(m==7){float g=vn(a*3.f,b*3.f);for(int j=0;j<3;j++)q[j]*=.8f+.35f*g;} // foliage
    else if(m==8){float bx=a/2.f,ux=bx-floorf(bx)-.5f;float g=1-.35f*ln(ux-.5f+(ux<0),.03f,fp/2.f)-.35f*ln(b/1.9f-floorf(b/1.9f+.5f),.02f,fp/1.9f);for(int j=0;j<3;j++)q[j]*=g;} // concrete panels
    float nl=nn[0]*S[0]+nn[1]*S[1]+nn[2]*S[2];float lit=1;
    if(nl>0){float X_=p[0]+nn[0]*.5f-sb[0],Y_=p[1]+nn[1]*.5f-sb[1],Z_=p[2]+nn[2]*.5f;float qx=(X_*A[0]+Y_*A[1])*k+SM*.5f,qy=(X_*B[0]+Y_*B[1]+Z_*B[2])*k+SM*.5f,qz=X_*S[0]+Y_*S[1]+Z_*S[2];float bias=.12f+3.4f/k;int cnt=0,tt=0;for(int yy=-1;yy<=1;yy++)for(int xx=-1;xx<=1;xx++){int xi=(int)(qx+xx*1.1f),yi=(int)(qy+yy*1.1f);if(xi>=0&&yi>=0&&xi<SM&&yi<SM){tt++;cnt+=sh[yi*SM+xi]>qz+bias;}}if(tt)lit=1-(float)cnt/tt;}else{nl=0;lit=0;}
    float ao=.72f+.28f*cl(p[2]/9.f+(nn[2]>.5f?.55f:0),0,1);if(m==5||m==8||m==0||m==7)ao=1;float up=.62f+.38f*nn[2];
    if(em<1){float hx=S[0]-d[0]/L,hy=S[1]-d[1]/L,hz=S[2]-d[2]/L,hl=sqrtf(hx*hx+hy*hy+hz*hz);float sp=gl>0?powf(cl((nn[0]*hx+nn[1]*hy+nn[2]*hz)/hl,0,1),40)*gl*lit*1.6f:0;for(int j=0;j<3;j++)c[j]=q[j]*(amb[j]*up*ao+sunc[j]*nl*lit)*(1-em*.0f)+sp*sunc[j];}else for(int j=0;j<3;j++)c[j]=q[j];
    if(em>0&&em<1){c[0]=c[0]*(1-em)+1.f*em;c[1]=c[1]*(1-em)+.80f*em;c[2]=c[2]*(1-em)+.46f*em;}
    float fg=1-expf(-z*L*fogk);for(int j=0;j<3;j++)c[j]=c[j]*(1-fg)+skyh[j]*fg;}
   if(sm[1]>0){ // smoke below height sm[0]
    float zz=z*L,hc=cam[2],hl=sm[0];float a0=0,a1=zz;float vz=e;if(zz>4000)a1=4000;
    if(fabsf(vz)<1e-5f)vz=1e-5f;float th_=(hl-hc)/vz;if(hc>hl){if(vz>=0)a1=a0;else a0=fmaxf(a0,th_);}else if(vz>0)a1=fminf(a1,th_);float len=a1-a0;
    if(len>0){float mx=a0+fminf(len,220)*.5f;float qx=cam[0]+d[0]/L*mx,qy=cam[1]+d[1]/L*mx,qz=hc+e*mx;float g=fbm(qx*.012f+t*.10f,qy*.012f+qz*.02f)+.35f*fbm(qx*.05f-t*.16f,qz*.06f+qy*.05f);float al=1-expf(-len*sm[1]*(.35f+1.15f*g));al*=sm[5];for(int j=0;j<3;j++)c[j]=c[j]*(1-al)+sm[2+j]*(.86f+.28f*g)*al;}}
   ac[0]+=c[0];ac[1]+=c[1];ac[2]+=c[2];ad+=z<1e4f?z:1e4f;}
  float s2=1.f/(SS*SS);u8*q=out+(Y*W+X)*4;for(int j=0;j<3;j++){float a=ac[j]*s2;a=a<0?0:a;a=a/(1+a*.18f)*1.12f;a=powf(cl(a,0,1),.80f);q[2-j]=(u8)cl(a*255+.5f,0,255);}q[3]=255;dep[Y*W+X]=ad*s2;}
 free(zb);free(id);free(bu);free(sh);}
