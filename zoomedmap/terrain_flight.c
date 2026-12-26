// terrain ray caster: height field + picture pyramid. units: web mercator meters
#include <math.h>
#include <stdint.h>
typedef struct{const float*z;int w,h;double x0,y0,s;}Dem;          // y0 = top, s = meters per cell
typedef struct{const uint8_t*p[6];int w[6],h[6];double x0,y0,s;float fe;}Tex;
static Dem D[2];static Tex T[5];static int nT;
void dem(int i,const float*z,int w,int h,double x0,double y0,double s){D[i]=(Dem){z,w,h,x0,y0,s};}
void tex(int i,int l,const uint8_t*p,int w,int h,double x0,double y0,double s,float fe){T[i].p[l]=p;T[i].w[l]=w;T[i].h[l]=h;if(!l){T[i].x0=x0;T[i].y0=y0;T[i].s=s;T[i].fe=fe;}if(i+1>nT)nT=i+1;}
static inline float bil(const Dem*d,float u,float v){if(u<0)u=0;if(v<0)v=0;if(u>d->w-1.001f)u=d->w-1.001f;if(v>d->h-1.001f)v=d->h-1.001f;int i=(int)u,j=(int)v;float a=u-i,b=v-j;const float*q=d->z+(long)j*d->w+i;return(q[0]*(1-a)+q[1]*a)*(1-b)+(q[d->w]*(1-a)+q[d->w+1]*a)*b;}
static inline float H(double x,double y,float ex){float U0=(x-D[0].x0)/D[0].s,V0=(D[0].y0-y)/D[0].s;float c=bil(D,U0-.5f,V0-.5f);float e0=fminf(fminf(U0,D[0].w-U0),fminf(V0,D[0].h-V0));if(e0<110){float k0=e0<0?0:e0/110;c=1650*(1-k0)+c*k0;}if(D[1].z){float u=(x-D[1].x0)/D[1].s,v=(D[1].y0-y)/D[1].s;float e=fminf(fminf(u,D[1].w-u),fminf(v,D[1].h-v));if(e>0){float k=e>120?1:e/120,f=bil(D+1,u-.5f,v-.5f);c=c*(1-k)+f*k;}}return c*ex;}
static inline void smp(const Tex*t,int l,float u,float v,float*o){if(l>5)l=5;while(l>0&&!t->p[l])l--;float k=1.f/(1<<l);u=u*k-.5f;v=v*k-.5f;int w=t->w[l],h=t->h[l];if(u<0)u=0;if(v<0)v=0;if(u>w-1.001f)u=w-1.001f;if(v>h-1.001f)v=h-1.001f;int i=u,j=v;float a=u-i,b=v-j;const uint8_t*q=t->p[l]+3L*(j*(long)w+i),*r=q+3L*w;for(int c=0;c<3;c++)o[c]=(q[c]*(1-a)+q[c+3]*a)*(1-b)+(r[c]*(1-a)+r[c+3]*a)*b;}
static void col(double x,double y,float fp,float*o){float q[3],q2[3];for(int i=0;i<nT;i++){const Tex*t=T+i;float u=(x-t->x0)/t->s,v=(t->y0-y)/t->s;float e=fminf(fminf(u,t->w[0]-u),fminf(v,t->h[0]-v));if(i&&e<=0)continue;float k=i?(e>t->fe?1:e/t->fe):1;float lv=log2f(fmaxf(1,fp/(float)t->s));int l=lv;float f=lv-l;smp(t,l,u,v,q);if(f>.02f){smp(t,l+1,u,v,q2);for(int c=0;c<3;c++)q[c]+=(q2[c]-q[c])*f;}for(int c=0;c<3;c++)o[c]=i?o[c]*(1-k)+q[c]*k:q[c];}}
float height(double x,double y){return H(x,y,1);}
void render(uint8_t*out,float*dep,int W,int HH,int y0,int y1,const double*e,const double*R,const double*U,const double*F,double f,double cy,float ex,float fog,const float*sky){
 for(int j=y0;j<y1;j++)for(int i=0;i<W;i++){
  double a=(i+.5-W/2.)/f,b=(cy-(j+.5))/f,d[3];double n=0;for(int c=0;c<3;c++){d[c]=F[c]+R[c]*a+U[c]*b;n+=d[c]*d[c];}n=sqrt(n);for(int c=0;c<3;c++)d[c]/=n;
  double t=0,tp=0;float pf=1./f;int hit=0;double zt=3300.*ex;if(e[2]>zt){if(d[2]<0)t=(e[2]-zt)/-d[2];else t=1e9;}
  for(int k=0;k<900&&t<260000;k++){double z=e[2]+d[2]*t;if(d[2]>0&&z>zt)break;float g=z-H(e[0]+d[0]*t,e[1]+d[1]*t,ex);if(g<0){hit=1;break;}tp=t;double s=g*.36;double m=t*pf*1.6+4;t+=s>m?s:m;}
  uint8_t*o=out+4L*(j*(long)W+i);float c[3];float up=d[2]*6;if(up<0)up=0;if(up>1)up=1;float hz[3];for(int q=0;q<3;q++)hz[q]=sky[q]*(1-up)+sky[q+3]*up;
  if(hit){for(int k=0;k<9;k++){double m=(t+tp)/2;if(e[2]+d[2]*m<H(e[0]+d[0]*m,e[1]+d[1]*m,ex))t=m;else tp=m;}double x=e[0]+d[0]*t,y=e[1]+d[1]*t;col(x,y,t*pf*1.1f,c);
   float s=fmaxf(24,t*pf*2),dx=(H(x+s,y,ex)-H(x-s,y,ex))/(2*s),dy=(H(x,y+s,ex)-H(x,y-s,ex))/(2*s);float L=(-dx*-.62f+-dy*.25f+.74f)/sqrtf(1+dx*dx+dy*dy);L=.62f+.52f*L;if(L<.55f)L=.55f;if(L>1.28f)L=1.28f;
   float g=1-expf(-t/fog);for(int q=0;q<3;q++)c[q]=c[q]*L*(1-g)+sky[q]*g;}
  else{t=1e9;for(int q=0;q<3;q++)c[q]=hz[q];}
  for(int q=0;q<3;q++)o[q]=c[q]<0?0:c[q]>255?255:c[q];o[3]=255;if(dep)dep[j*(long)W+i]=t;}
}
