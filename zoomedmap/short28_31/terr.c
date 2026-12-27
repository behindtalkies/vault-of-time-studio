// column renderer for a real height map: one perspective view, front to back, no holes
#include <math.h>
#include <string.h>
typedef unsigned char u8;
static inline float hs(const float*h,int w,int H,float x,float y){if(x<0)x=0;if(y<0)y=0;if(x>w-1.01f)x=w-1.01f;if(y>H-1.01f)y=H-1.01f;int i=x,j=y;float a=x-i,b=y-j;const float*p=h+j*w+i;return (p[0]*(1-a)+p[1]*a)*(1-b)+(p[w]*(1-a)+p[w+1]*a)*b;}
static inline void ts(const u8*t,int w,int H,float x,float y,float*c){if(x<0)x=0;if(y<0)y=0;if(x>w-1.01f)x=w-1.01f;if(y>H-1.01f)y=H-1.01f;int i=x,j=y;float a=x-i,b=y-j;const u8*p=t+(j*w+i)*3,*q=p+w*3;for(int k=0;k<3;k++)c[k]=(p[k]*(1-a)+p[k+3]*a)*(1-b)+(q[k]*(1-a)+q[k+3]*a)*b;}
void render(const float*h,int w,int H,const u8*t0,const u8*t1,const u8*t2,const float*mask,float level,
 float cx,float cy,float cz,float yaw,float f,float hor,float zs,float hz0,float hz1,const float*haze,u8*out,float*dep,int W,int HH,float tt){
 float fx=cosf(yaw),fy=sinf(yaw),rx=-fy,ry=fx;const u8*T[3]={t0,t1,t2};
 for(int X=0;X<W;X++){float s=(X-W*.5f)/f,dx=fx+rx*s,dy=fy+ry*s,d=1.5f;int yb=HH;float pc[3]={0},py=1e9f;int first=1;
  while(d<hz1&&yb>0){float x=cx+dx*d,y=cy+dy*d;float g=hs(h,w,H,x,y);int wat=0;if(level>-9000&&g<level&&x>0&&y>0&&x<w-1&&y<H-1&&mask[(int)y*w+(int)x]>.5f){g=level;wat=1;}
   float sy=hor-(g*zs-cz)*f/d;float c[3];
   float fp=d/f*2;int m=fp<1.4f?0:fp<2.8f?1:2;float sc=2.f/(1<<m);ts(T[m],(w*2)>>m,(H*2)>>m,x*sc,y*sc,c);
   if(wat){float gd=hs(h,w,H,x,y),dp=(level-gd)/160.f;if(dp>1)dp=1;float wx=x+3*sinf(y*.071f+tt*.5f),wy=y+3*sinf(x*.053f-tt*.4f);float r=(sinf(wx*.093f+wy*.041f+tt*.9f)+sinf(wy*.127f-wx*.067f-tt*.7f)+sinf(wx*.171f+wy*.149f+tt))*.7f;float sk=(d-60)/500;sk=sk<0?0:sk>1?1:sk;c[0]=c[0]*.10f+178-52*dp+7*r+34*sk;c[1]=c[1]*.10f+132-52*dp+7*r+52*sk;c[2]=c[2]*.10f+58-38*dp+5*r+70*sk;}
   float ed=x<y?x:y;if(w-x<ed)ed=w-x;if(H-y<ed)ed=H-y;ed=1-ed/150.f;if(ed<0)ed=0;if(ed>1)ed=1;float q=(d-hz0)/(hz1-hz0);if(q<0)q=0;q=q*q*(3-2*q);if(ed>q)q=ed;for(int k=0;k<3;k++){c[k]=c[k]*(1-q)+haze[k]*q;if(c[k]>255)c[k]=255;}
   int y0=(int)ceilf(sy);if(y0<yb){int a=y0<0?0:y0;float span=(first?1:py-sy);if(span<1)span=1;for(int yy=yb-1;yy>=a;yy--){float u=first?1:(py-yy)/span;if(u<0)u=0;if(u>1)u=1;u8*o=out+(yy*W+X)*4;for(int k=0;k<3;k++)o[k]=pc[k]*(1-u)+c[k]*u;if(first)for(int k=0;k<3;k++)o[k]=c[k];o[3]=255;dep[yy*W+X]=d;}yb=a;}
   py=sy;first=0;memcpy(pc,c,12);d+=.22f+d*.0021f;}
 }}
