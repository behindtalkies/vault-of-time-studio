// a real lake that drains: builds height + colour for the lake box each frame (crater, whirlpool, mud, stream)
#include <math.h>
typedef unsigned char u8;
static inline float ss(float a,float b,float x){x=(x-a)/(b-a);if(x<0)x=0;if(x>1)x=1;return x*x*(3-2*x);}
static inline float n2(const float*N,float x,float y){int i=((int)floorf(x))&511,j=((int)floorf(y))&511;float a=x-floorf(x),b=y-floorf(y);int i1=(i+1)&511,j1=(j+1)&511;return (N[j*512+i]*(1-a)+N[j*512+i1]*a)*(1-b)+(N[j1*512+i]*(1-a)+N[j1*512+i1]*a)*b;}
// full-res pixels; heights are in half-res pixels. P: level,cx,cy,Rc,Dc,r0,vd,sw,t,stream,mx,my,salt,mudw
void build(const u8*T,const float*M,const float*Hb,const float*N,int W,int H,int x0,int y0,int x1,int y1,const float*P,u8*O,float*Ho,int hw){
 float lv=P[0],cx=P[1],cy=P[2],Rc=P[3],Dc=P[4],r0=P[5],vd=P[6],sw=P[7],t=P[8],st=P[9],mx=P[10],my=P[11],salt=P[12],spin=P[13],clv=P[14],film=P[15];
 float ex=cx-mx,ey=cy-my,el=sqrtf(ex*ex+ey*ey);ex/=el;ey/=el;
 for(int y=y0;y<y1;y++)for(int x=x0;x<x1;x++){const u8*p=T+(y*W+x)*3;u8*o=O+(y*W+x)*3;float m=M[y*W+x];float dx=x-cx,dy=y-cy,r=sqrtf(dx*dx+dy*dy);
  float wob=Rc>1?1+.10f*(n2(N,x*.021f+7,y*.021f)-.5f)*2:1;float q=Rc>1?1-ss(.42f,1.f,r/(Rc*wob)):0;
  int half=!(x&1)&&!(y&1);float hb=Hb[(y>>1)*hw+(x>>1)];
  if(m<.004f&&q<=0){o[0]=p[0];o[1]=p[1];o[2]=p[2];if(half)Ho[(y>>1)*hw+(x>>1)]=hb;continue;}
  float nz=n2(N,x*.09f,y*.09f),nf=n2(N,x*.6f,y*.6f),nl=n2(N,x*.013f,y*.013f);
  float g=hb*(1-ss(0,.25f,q))-3.2f*ss(.0f,1.f,m)*(.75f+.5f*nl)-Dc*q;
  float c[3];
  // ground: land, or wet mud with tracks of water
  float mu=.80f+.34f*nz+.18f*(nf-.5f);float mudc[3]={78*mu,104*mu,136*mu};float k=ss(.15f,.6f,m);if(q>.02f){float kk=ss(.02f,.10f,q);k=k>kk?k:kk;}
  for(int i=0;i<3;i++)c[i]=p[i]*(1-k)+mudc[i]*k;
  if(q>.02f){float la=.5f+.5f*sinf(g*.55f+nl*5);float d=1-.30f*q;c[0]*=d*(.86f+.2f*la);c[1]*=d*(.84f+.2f*la);c[2]*=d*(.84f+.22f*la);}
  float s=lv-sw*vd/(1+(r/r0)*(r/r0)*(.55f+.45f*r/(r0*3)));float wt=0;if(sw<=0&&q>.02f&&clv<lv)s=clv;if(film>0&&m>.3f){float fr=1-ss(Rc*1.2f,Rc*(1.3f+5.f*film),r);float gf=g+.55f*fr*film*(.6f+.8f*n2(N,x*.03f,y*.03f));if(gf>s)s=gf;}
  float in=m>.5f?1:ss(.35f,.5f,m);if(q>.25f)in=1;
  if(s>g&&in>0){wt=ss(0,.35f,s-g)*in;float dp=(s-g)/14.f;if(dp>1)dp=1;
   float w[3]={150-22*dp,112-26*dp,52-20*dp};w[0]=w[0]*(1-salt)+158*salt;w[1]=w[1]*(1-salt)+140*salt;w[2]=w[2]*(1-salt)+40*salt;
   float rp=n2(N,x*.05f+t*2.2f,y*.09f-t*1.3f)-.5f+.6f*(n2(N,x*.17f-t*3.f,y*.21f+t*2.f)-.5f);for(int i=0;i<3;i++)w[i]+=rp*26;
   if(sw>0){float a=atan2f(dy,dx),lr=logf(r/r0+.35f);float ph=a+lr*2.6f+spin/(.55f+r/r0*.5f);float u=ph*40.743665f;  // wraps at 256
     float f1=n2(N,u*2.f,lr*9.f+3),f2=n2(N,u*4.f+31,lr*22.f);float foam=ss(.50f,.86f,f1*.62f+f2*.42f);float am=sw*(1/(1+(r/(r0*3.6f))*(r/(r0*3.6f))));foam*=am;
     for(int i=0;i<3;i++)w[i]=w[i]*(1-foam*.8f)+(i==0?238:i==1?240:236)*foam*.8f;
     float br=am*.45f;w[0]=w[0]*(1-br)+96*br;w[1]=w[1]*(1-br)+112*br;w[2]=w[2]*(1-br)+112*br;
     float dk=1-sw*.93f*(1-ss(.10f,.95f,r/r0));for(int i=0;i<3;i++)w[i]*=dk*1.14f;}
   for(int i=0;i<3;i++)c[i]=c[i]*(1-wt*.94f)+w[i]*wt*.94f;g=g*(1-wt)+s*wt;}
  if(sw>0){float dk=1-sw*.94f*(1-ss(.10f,.95f,r/r0));if(wt<1)for(int i=0;i<3;i++)c[i]*=wt+(1-wt)*dk;}
  if(st>0){float al=(x-mx)*ex+(y-my)*ey,ac=-(x-mx)*ey+(y-my)*ex;ac+=(nl-.5f)*34;float wd=40+al*.06f+12*nz;float ed=1-ss(wd*.72f,wd,fabsf(ac));float end=el*st;if(al>-46&&al<end&&ed>0&&wt<.6f){float f=n2(N,al*.10f-t*21,ac*.16f),f3=n2(N,al*.31f-t*50,ac*.42f+9);float fo=ss(.45f,.85f,f*.6f+f3*.45f+(q>.05f?.22f:0));float a=ed*(.93f)*(1-wt);float cc[3]={168,128,62};for(int i=0;i<3;i++){cc[i]=cc[i]*(1-fo*.85f)+243*fo*.85f;c[i]=c[i]*(1-a)+cc[i]*a;}}}
  for(int i=0;i<3;i++)o[i]=c[i]<0?0:c[i]>255?255:c[i];if(half)Ho[(y>>1)*hw+(x>>1)]=g;}
 // light on slopes
 for(int y=y0+2;y<y1-2;y++)for(int x=x0+2;x<x1-2;x++){float m=M[y*W+x],dx=x-cx,dy=y-cy;if(m<.004f&&dx*dx+dy*dy>Rc*Rc*1.3f)continue;int i=(y>>1)*hw+(x>>1);float gx=Ho[i+1]-Ho[i-1],gy=Ho[i+hw]-Ho[i-hw];float s=1+.20f*(gx*.8f+gy*.6f);if(s<.45f)s=.45f;if(s>1.45f)s=1.45f;if(s>.985f&&s<1.015f)continue;u8*o=O+(y*W+x)*3;for(int k=0;k<3;k++){float v=o[k]*s;o[k]=v>255?255:v;}}
}
