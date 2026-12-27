// column renderer for a real height map: one perspective view, front to back, no holes
#include <math.h>
#include <string.h>
typedef unsigned char u8;
static inline float hs(const float*h,int w,int H,float x,float y){if(x<0)x=0;if(y<0)y=0;if(x>w-1.01f)x=w-1.01f;if(y>H-1.01f)y=H-1.01f;int i=x,j=y;float a=x-i,b=y-j;const float*p=h+j*w+i;return (p[0]*(1-a)+p[1]*a)*(1-b)+(p[w]*(1-a)+p[w+1]*a)*b;}
static inline void ts(const u8*t,int w,int H,float x,float y,float*c){if(x<0)x=0;if(y<0)y=0;if(x>w-1.01f)x=w-1.01f;if(y>H-1.01f)y=H-1.01f;int i=x,j=y;float a=x-i,b=y-j;const u8*p=t+(j*w+i)*3,*q=p+w*3;for(int k=0;k<3;k++)c[k]=(p[k]*(1-a)+p[k+3]*a)*(1-b)+(q[k]*(1-a)+q[k+3]*a)*b;}
#ifndef SHAL
#define SHAL 160.f
#endif
static inline float hh(int i,int j){unsigned n=(unsigned)i*374761393u+(unsigned)j*668265263u;n=(n^(n>>13))*1274126177u;return ((n^(n>>16))&0xffff)/65535.f;}
static inline float vn(float x,float y){float fx=floorf(x),fy=floorf(y);int i=(int)fx,j=(int)fy;float a=x-fx,b=y-fy;a=a*a*(3-2*a);b=b*b*(3-2*b);return (hh(i,j)*(1-a)+hh(i+1,j)*a)*(1-b)+(hh(i,j+1)*(1-a)+hh(i+1,j+1)*a)*b;}
static inline float ed0(float x,float y,int w,int H){return 0;}
void render(const float*h,int w,int H,const u8*t0,const u8*t1,const u8*t2,const float*mask,float level,
 float cx,float cy,float cz,float yaw,float f,float hor,float zs,float hz0,float hz1,const float*haze,u8*out,float*dep,int W,int HH,float tt){
 float fx=cosf(yaw),fy=sinf(yaw),rx=-fy,ry=fx;const u8*T[3]={t0,t1,t2};
 for(int X=0;X<W;X++){float s=(X-W*.5f)/f,dx=fx+rx*s,dy=fy+ry*s,d=1.5f;int yb=HH;float pc[3]={0},py=1e9f;int first=1;
  while(d<hz1&&yb>0){float x=cx+dx*d,y=cy+dy*d;float g=hs(h,w,H,x,y);int wat=0;if(level>-9000&&g<level&&x>0&&y>0&&x<w-1&&y<H-1&&mask[(int)y*w+(int)x]>.5f){g=level;wat=1;}
   float sy=hor-(g*zs-cz)*f/d;float c[3];
   float fp=d/f*2;int m=fp<1.4f?0:fp<2.8f?1:2;float sc=2.f/(1<<m);ts(T[m],(w*2)>>m,(H*2)>>m,x*sc,y*sc,c);
   if(wat){float gd=hs(h,w,H,x,y),dp=(level-gd)/SHAL;if(dp>1)dp=1;dp=1-(1-dp)*(1-dp);float n=0,wl=48.f,am=1.f;for(int k=0;k<8;k++){float v=wl/(fp*7.f);v=v<1?0:v>2?1:v-1;float a=.55f+k*1.13f,ca=cosf(a),sa=sinf(a),u1=(x*ca+y*sa)/wl*1.5f+tt*(.10f+.05f*k),v1=(-x*sa+y*ca)/wl*.62f+k*17.3f;n+=am*v*(vn(u1,v1)-.5f);wl*=.52f;am*=.86f;}
    float gz=(cz-level*zs)/d;gz=gz<0?0:gz;float fr=exp2f(-gz*5.2f);float big=vn(x/210.f+3,y/170.f+9)-.5f;float dk=1-dp;float g1=1-ed0(x,y,w,H);(void)g1;
    c[0]=118+58*fr+62*dk+12*big+20*n;c[1]=62+72*fr+92*dk+10*big+18*n;c[2]=16+66*fr+34*dk+5*big+13*n;float sp=n-.98f;if(sp>0){c[0]+=70*sp;c[1]+=70*sp;c[2]+=66*sp;}}
   float ed=x<y?x:y;if(w-x<ed)ed=w-x;if(H-y<ed)ed=H-y;ed=1-ed/150.f;if(ed<0)ed=0;if(ed>1)ed=1;float q=(d-hz0)/(hz1-hz0);if(q<0)q=0;q=q*q*(3-2*q);if(ed>q)q=ed;for(int k=0;k<3;k++){c[k]=c[k]*(1-q)+haze[k]*q;if(c[k]>255)c[k]=255;}
   int y0=(int)ceilf(sy);if(y0<yb){int a=y0<0?0:y0;float span=(first?1:py-sy);if(span<1)span=1;for(int yy=yb-1;yy>=a;yy--){float u=first?1:(py-yy)/span;if(u<0)u=0;if(u>1)u=1;u8*o=out+(yy*W+X)*4;for(int k=0;k<3;k++)o[k]=pc[k]*(1-u)+c[k]*u;if(first)for(int k=0;k<3;k++)o[k]=c[k];o[3]=255;dep[yy*W+X]=d;}yb=a;}
   py=sy;first=0;memcpy(pc,c,12);d+=.22f+d*.0021f;}
 }}
