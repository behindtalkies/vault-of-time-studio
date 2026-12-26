// 1) city(): real aerial ground, a pit cut into it at true scale, or glass ground with the mine's roads glowing below
// 2) mine(): room-and-pillar salt mine with simple solid objects
#include <math.h>
#include <stdlib.h>
#include <string.h>
typedef float F;typedef unsigned char U;
static inline F cl(F x,F a,F b){return x<a?a:x>b?b:x;}
static inline F ss(F a,F b,F x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
static inline unsigned hs(int x,int y,int z){unsigned h=x*374761393u+y*668265263u+z*2147483647u;h=(h^(h>>13))*1274126177u;return h^(h>>16);}
static inline F rn(int x,int y,int z){return (hs(x,y,z)&65535)/65535.f;}
static inline F L(F a,F b,F t){return a+(b-a)*t;}
static F ns(F x,F y,F z){int i=floorf(x),j=floorf(y),k=floorf(z);x-=i;y-=j;z-=k;x=x*x*(3-2*x);y=y*y*(3-2*y);z=z*z*(3-2*z);
F a=L(L(rn(i,j,k),rn(i+1,j,k),x),L(rn(i,j+1,k),rn(i+1,j+1,k),x),y),b=L(L(rn(i,j,k+1),rn(i+1,j,k+1),x),L(rn(i,j+1,k+1),rn(i+1,j+1,k+1),x),y);return L(a,b,z);}
static F fb(F x,F y,F z){return .5f*ns(x,y,z)+.27f*ns(x*2.1f,y*2.1f,z*2.1f)+.15f*ns(x*4.3f,y*4.3f,z*4.3f)+.08f*ns(x*8.7f,y*8.7f,z*8.7f);}
typedef struct{U*p[4];int w,h;F cx,cy,r;}T;static T tx[3];
void settex(int k,U*a,U*b,U*c,U*d,int w,int h,F cx,F cy,F r){tx[k]=(T){{a,b,c,d},w,h,cx,cy,r};}
static int smp(int k,F x,F y,F fp,F*o,F*al){T*t=&tx[k];F u=(x-t->cx)/t->r+t->w/2.f,v=(y-t->cy)/t->r+t->h/2.f;F e=fminf(fminf(u,t->w-u),fminf(v,t->h-v));if(e<2)return 0;*al=cl(e/60,0,1);F q=log2f(fmaxf(fp/t->r,1));int l=(int)(q+.35f);if(l>3)l=3;int w=t->w>>l,h=t->h>>l;u=u/(1<<l)-.5f;v=v/(1<<l)-.5f;int i=cl(floorf(u),0,w-2),j=cl(floorf(v),0,h-2);u=cl(u-i,0,1);v=cl(v-j,0,1);U*p=t->p[l]+3*(j*w+i);for(int c=0;c<3;c++)o[c]=L(L(p[c],p[c+3],u),L(p[c+3*w],p[c+3*w+3],u),v);return 1;}
static void gnd(F x,F y,F fp,F*o){F a,q[3];o[0]=60;o[1]=70;o[2]=66;for(int k=0;k<3;k++){if(k==2&&fp>2.6f)continue;if(smp(k,x,y,fp,q,&a))for(int c=0;c<3;c++)o[c]=L(o[c],q[c],a);}}
static const F Z=1.35177f;
static void rock(F x,F y,F d,F salt,F*o){ // d = real metres below ground
 F w=d+7*ns(x*.012f,y*.012f,1)+2.0f*ns(x*.06f,y*.06f,d*.05f);static const F S[9][4]={{9,62,74,96},{34,84,112,146},{70,112,132,150},{104,78,96,116},{142,124,142,156},{186,92,112,136},{226,132,146,158},{268,84,100,122},{311,116,130,146}};
 int i=0;while(i<8&&w>S[i][0])i++;F g=.80f+.42f*fb(x*.05f,y*.05f,d*.35f);F ln=.86f+.14f*ss(0,1.6f,fabsf(fmodf(w,11.3f)-5));for(int c=0;c<3;c++)o[c]=S[i][1+c]*g*ln;
 F s1=ss(314,316,w)*(1-ss(329,331,w)),s2=fmaxf(ss(337,339,w)*(1-ss(357,359,w)),ss(371,373,w)*(1-ss(394,396,w)));F s=fmaxf(s1,s2)*salt;F b=(.86f+.26f*fb(x*.09f,y*.09f,d*.9f));o[0]=L(o[0],252*b,s);o[1]=L(o[1],244*b,s);o[2]=L(o[2],236*b,s);}
static U*msk;static int mw;static F mx0,my0,mr;void setmask(U*m,int w,F x0,F y0,F r){msk=m;mw=w;mx0=x0;my0=y0;mr=r;}
static F road(F x,F y,F fp,F grow,F sx,F sy,F*g2){F ca=.906f,sa=.4226f,s=101.f;F u=((x-sx)*ca+(y-sy)*sa)/s,v=(-(x-sx)*sa+(y-sy)*ca)/s;F a=fabsf(u-roundf(u))*s,b=fabsf(v-roundf(v))*s,d=fminf(a,b);
 F in=1;if(msk){int i=(x-mx0)/mr,j=(y-my0)/mr;in=(i>=0&&j>=0&&i<mw&&j<mw)?msk[j*mw+i]/255.f:0;}F r=hypotf(x-sx,y-sy);in*=1-ss(grow-90,grow+10,r);F w=7.5f+fp*.55f;*g2=in*expf(-d*d/(2*20*20));return in*(1-ss(w-fp,w+fp+1,d));}
void city(const F*C,const F*Q,U*out,F*dep,int W,int H){ // C: x y z yaw pitch f ; Q: x0 x1 y0 y1 depth glass grow sx sy salt lit t ex
 F cy=cosf(C[3]),sy=sinf(C[3]),cp=cosf(C[4]),sp=sinf(C[4]),f=C[5];
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){F a=(i-W/2.f+.5f)/f,b=(j-H*.46f+.5f)/f;F dx=cy*(cp-b*sp)-sy*a,dy=sy*(cp-b*sp)+cy*a,dz=-sp-b*cp;U*p=out+4*(j*W+i);F o[3];F tt=1e9;
  if(Q[12]>0){F t=dy<-1e-5f?(Q[2]-C[1])/dy:-1;F z=t>0?C[2]+dz*t:1e9;if(t>0&&z<=0){F x=C[0]+dx*t,d=-z/Z;rock(x,Q[2],d,Q[9],o);F k=1.06f-.22f*d/360;k*=.75f+.25f*ss(0,14,d);for(int c=0;c<3;c++)o[c]*=k;if(d<4){o[0]=52;o[1]=96;o[2]=66;}if(d>353){for(int c=0;c<3;c++)o[c]*=.92f;}for(int c=0;c<3;c++)p[c]=cl(o[c],0,255);p[3]=255;continue;}}
  if(dz>=-1e-4f||(Q[12]>0&&C[2]<=0)){for(int c=0;c<3;c++)o[c]=(F[]){214,196,176}[c];}
  else{F t=C[2]/-dz;tt=t;F x=C[0]+dx*t,y=C[1]+dy*t,fp=t/f/fmaxf(.25f,-dz/sqrtf(1+a*a+b*b))*.75f;F D=Q[4]*Z;
   if(D>1&&x>Q[0]&&x<Q[1]&&y>Q[2]&&y<Q[3]){F tx_=dx>0?(Q[1]-C[0])/dx:dx<0?(Q[0]-C[0])/dx:1e9,ty_=dy>0?(Q[3]-C[1])/dy:dy<0?(Q[2]-C[1])/dy:1e9,tf=(C[2]+D)/-dz;F tw=fminf(tx_,ty_);
     if(tf<tw){tt=tf;x=C[0]+dx*tf;y=C[1]+dy*tf;F e=fminf(fminf(x-Q[0],Q[1]-x),fminf(y-Q[2],Q[3]-y));rock(x,y,Q[4]-.01f,Q[9],o);F k=.62f+.38f*ss(0,120,e);for(int c=0;c<3;c++)o[c]*=k;F g2;F r=road(x,y,tf/f,Q[6],Q[7],Q[8],&g2);r*=Q[10];g2*=Q[10];F Y[3]={40,200,255};for(int c=0;c<3;c++)o[c]=L(o[c]*(1-.35f*g2)+Y[c]*g2*.5f,Y[c]*1.05f,r*.9f);}
     else{tt=tw;x=C[0]+dx*tw;y=C[1]+dy*tw;F z=C[2]+dz*tw,d=-z/Z;rock(x,y,d,Q[9],o);F k=(tx_<ty_?1.05f:.76f)*(1.08f-.34f*d/360);k*=.75f+.25f*ss(0,14,d);for(int c=0;c<3;c++)o[c]*=k;if(d<3.2f){o[0]=52;o[1]=92;o[2]=66;}}}
   else{gnd(x,y,fp,o);if(D>1){F e=fmaxf(fmaxf(Q[0]-x,x-Q[1]),fmaxf(Q[2]-y,y-Q[3]));if(e>0&&e<fp*3.2f+3){o[0]=o[1]=o[2]=250;}}
    if(Q[5]>0){F tm=(C[2]+353*Z)/-dz;F X=C[0]+dx*tm,Y_=C[1]+dy*tm,g2,r=road(X,Y_,tm/f,Q[6],Q[7],Q[8],&g2);F r0=hypotf(X-Q[7],Y_-Q[8]);F gl=Q[5]*(1-ss(Q[6]-200,Q[6]+500,r0));F gr=.3f*(o[0]+o[1]+o[2]);F Y[3]={40,205,255};F pl=.82f+.18f*sinf(r0*.012f-Q[11]*5);
      for(int c=0;c<3;c++){F dk=L(o[c],gr,.35f)*L(1,.36f,gl);dk+=(c==0?20:c==1?10:2)*gl;o[c]=dk+Y[c]*g2*.62f*Q[5]*pl;o[c]=L(o[c],Y[c]*1.1f+(c==0?70:10),r*.92f*Q[5]);}}}
   F hz=ss(9000,26000,tt)*.7f;for(int c=0;c<3;c++)o[c]=L(o[c],(F[]){214,196,176}[c],hz);}
  if(dep)dep[j*W+i]=tt;for(int c=0;c<3;c++)p[c]=cl(o[c],0,255);p[3]=255;}}
// prim: type(0 box 1 sphere 2 wheel 3 post) x y z hx hy hz r g b cosyaw sinyaw emit
#define NP 14
static F hit(const F*q,const F*o,const F*d,F tm,F*n){F ox=o[0]-q[1],oy=o[1]-q[2],oz=o[2]-q[3],c=q[10],s=q[11];F a[3]={ox*c+oy*s,-ox*s+oy*c,oz},b[3]={d[0]*c+d[1]*s,-d[0]*s+d[1]*c,d[2]},m[3]={0,0,0};F t=-1;
 if(q[0]==0){F t0=-1e9,t1=1e9;int ax=0;for(int k=0;k<3;k++){F iv=1/(fabsf(b[k])<1e-7f?1e-7f:b[k]),u=(-q[4+k]-a[k])*iv,v=(q[4+k]-a[k])*iv;if(u>v){F w=u;u=v;v=w;}if(u>t0){t0=u;ax=k;}if(v<t1)t1=v;}if(t0>t1||t0<.01f||t0>tm)return -1;t=t0;m[ax]=b[ax]>0?-1:1;}
 else if(q[0]==1){F B=a[0]*b[0]+a[1]*b[1]+a[2]*b[2],A=b[0]*b[0]+b[1]*b[1]+b[2]*b[2],Cc=a[0]*a[0]+a[1]*a[1]+a[2]*a[2]-q[4]*q[4],D=B*B-A*Cc;if(D<0)return -1;t=(-B-sqrtf(D))/A;if(t<.01f||t>tm)return -1;for(int k=0;k<3;k++)m[k]=(a[k]+b[k]*t)/q[4];}
 else{int ax=q[0]==2?1:2,u=0,v=q[0]==2?2:1;F r=q[4],h=q[5];F A=b[u]*b[u]+b[v]*b[v],B=a[u]*b[u]+a[v]*b[v],Cc=a[u]*a[u]+a[v]*a[v]-r*r,D=B*B-A*Cc;if(D<0)return -1;t=(-B-sqrtf(D))/A;F y=a[ax]+b[ax]*t;if(t>.01f&&fabsf(y)<=h){if(t>tm)return -1;m[u]=(a[u]+b[u]*t)/r;m[v]=(a[v]+b[v]*t)/r;}else{F sg=b[ax]>0?-1:1;t=(sg*h-a[ax])/b[ax];F X=a[u]+b[u]*t,Y=a[v]+b[v]*t;if(t<.01f||t>tm||X*X+Y*Y>r*r)return -1;m[ax]=sg;}}
 n[0]=m[0]*c-m[1]*s;n[1]=m[0]*s+m[1]*c;n[2]=m[2];return t;}
void mine(const F*C,const F*LT,int nl,const F*P,int np,const F*bb,const F*Q,U*out,int W,int H){ // Q: spacing room height hole(x,y,half) amb
 F cy=cosf(C[3]),sy=sinf(C[3]),cp=cosf(C[4]),sp=sinf(C[4]),f=C[5],s=Q[0],w=Q[1],hh=Q[2],O[3]={C[0],C[1],C[2]};
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){F a=(i-W/2.f+.5f)/f,b=(j-H*.46f+.5f)/f,l=1/sqrtf(1+a*a+b*b);F d[3]={(cy*(cp-b*sp)-sy*a)*l,(sy*(cp-b*sp)+cy*a)*l,(-sp-b*cp)*l};F n[3]={0,0,1},m[3],t=1e9;int kd=0;F emit=0,col[3];
  if(d[2]<0){t=-O[2]/d[2];n[2]=1;}else if(d[2]>1e-6f&&Q[8]<.5f){t=(hh-O[2])/d[2];n[2]=-1;kd=1;F X=O[0]+d[0]*t,Y=O[1]+d[1]*t;if(Q[5]>0&&fabsf(X-Q[3])<Q[5]&&fabsf(Y-Q[4])<Q[5]){t=1e9;kd=3;}}
  if(Q[8]<.5f&&kd!=3){int ix=floorf(O[0]/s),iy=floorf(O[1]/s);for(int k=0;k<26;k++){F bx0=ix*s+w/2,bx1=(ix+1)*s-w/2,by0=iy*s+w/2,by1=(iy+1)*s-w/2;F ux=1/(fabsf(d[0])<1e-7f?1e-7f:d[0]),uy=1/(fabsf(d[1])<1e-7f?1e-7f:d[1]);F x0=(bx0-O[0])*ux,x1=(bx1-O[0])*ux,y0=(by0-O[1])*uy,y1=(by1-O[1])*uy;if(x0>x1){F q=x0;x0=x1;x1=q;}if(y0>y1){F q=y0;y0=y1;y1=q;}F tn=fmaxf(x0,y0),tf=fminf(x1,y1);if(tn<tf&&tn>.01f){if(tn<t){t=tn;kd=2;n[0]=n[1]=n[2]=0;if(x0>y0)n[0]=d[0]>0?-1:1;else n[1]=d[1]>0?-1:1;}break;}
    F ex=((d[0]>0?ix+1:ix)*s-O[0])*ux,ey=((d[1]>0?iy+1:iy)*s-O[1])*uy;if(fminf(ex,ey)>t)break;if(ex<ey)ix+=d[0]>0?1:-1;else iy+=d[1]>0?1:-1;}}
  int hp=-1;if(np){F t0=-1e9,t1=1e9;for(int k=0;k<3;k++){F iv=1/(fabsf(d[k])<1e-7f?1e-7f:d[k]),u=(bb[k]-O[k])*iv,v=(bb[3+k]-O[k])*iv;if(u>v){F q=u;u=v;v=q;}t0=fmaxf(t0,u);t1=fminf(t1,v);}if(t0<t1&&t1>0)for(int k=0;k<np;k++){F q=hit(P+k*NP,O,d,t,m);if(q>0){t=q;hp=k;n[0]=m[0];n[1]=m[1];n[2]=m[2];}}}
  F x=O[0]+d[0]*t,y=O[1]+d[1]*t,z=O[2]+d[2]*t;
  if(t>1e8f){F k=cl(d[2]*2.2f,0,1);U*p=out+4*(j*W+i);F a0[3]={226,214,200},b0[3]={190,150,104};for(int c=0;c<3;c++)p[c]=kd==3?(c==0?22:c==1?20:18):(U)L(a0[c],b0[c],k);p[3]=255;continue;}
  if(hp>=0){const F*q=P+hp*NP;col[0]=q[9]*255;col[1]=q[8]*255;col[2]=q[7]*255;emit=q[12];}
  else{F g=fb(x*1.7f,y*1.7f,z*3.4f),h2=ns(x*17,y*17,z*17)*.5f+.5f*ns(x*41,y*41,z*41),bd=.5f+.5f*sinf((z+.35f*ns(x*.2f,y*.2f,0))*5.2f);F k=.70f+.46f*g+.20f*h2;if(kd==2)k*=.80f+.24f*bd;if(kd==0){F tr=fabsf(fabsf(y+.5f+.3f*sinf(x*.09f))-1.15f);k*=.86f*(1-.26f*(1-ss(.22f,.42f,tr))*(.7f+.3f*sinf(x*16)));k*=.9f+.2f*ns(x*11,y*11,2);}F gr=ss(.62f,.8f,fb(x*.3f+9,y*.3f,z*1.2f));col[0]=L(238,176,gr*.45f)*k;col[1]=L(236,184,gr*.45f)*k;col[2]=L(232,190,gr*.45f)*k;if(Q[8]>.5f){F q=Q[8]>1.5f?1-ss(4.4f,5.2f,fabsf(y+.25f*ns(x*.8f,y,0))):0;F sn=.93f+.10f*g+.05f*h2;F ic=ss(.45f,.62f,fb(x*.22f,y*.5f,3));if(Q[8]>1.5f){F st=(fabsf(y)<.09f)?1:0;for(int c=0;c<3;c++){F rd=L(74,150+c*-6,ic*.7f)*(0.9f+.2f*h2);if(st>0)rd=c==0?60:c==1?190:225;F u=(x-Q[9])/14;F sl=ss(0,1,-u)*L(.35f,.95f,ss(.35f,.6f,h2)*expf(-t/26));rd=L(rd,236,sl*(1-ss(3.2f,4.2f,fabsf(y))));col[c]=L((c==0?246:c==1?240:234)*sn,rd,q);}}else{F jt=fminf(fabsf(x-6*roundf(x/6)),fabsf(y-6*roundf(y/6)));for(int c=0;c<3;c++)col[c]=(c==0?150:c==1?156:160)*(0.82f+.24f*g+.08f*h2)*(1-.35f*(1-ss(.02f,.07f,jt)));}}
    F e=Q[8]>.5f?.12f:.55f;n[0]+=e*(ns(x*2.3f+5,y*2.3f,z*2.3f)-.5f);n[1]+=e*(ns(x*2.3f,y*2.3f+7,z*2.3f)-.5f);n[2]+=e*(ns(x*2.3f,y*2.3f,z*2.3f+9)-.5f);F q=1/sqrtf(n[0]*n[0]+n[1]*n[1]+n[2]*n[2]);n[0]*=q;n[1]*=q;n[2]*=q;
    if(kd==0&&np){F ex=fmaxf(fmaxf(bb[0]-x,x-bb[3]),fmaxf(bb[1]-y,y-bb[4]));F sh=(1-ss(-.6f,1.1f,ex))*Q[7];for(int c=0;c<3;c++)col[c]*=1-.72f*sh;}
    F ao=kd==2?ss(0,1.6f,z)*.35f+.65f:1;for(int c=0;c<3;c++)col[c]*=ao;if(kd==1&&Q[5]>0&&fabsf(x-Q[3])<Q[5]&&fabsf(y-Q[4])<Q[5]){col[0]=col[1]=col[2]=0;emit=0;}}
  F r[3]={Q[6]*1.15f,Q[6],Q[6]*.85f};for(int k=0;k<nl;k++){const F*q=LT+k*8;F lx=q[0]-x,ly=q[1]-y,lz=q[2]-z,D=lx*lx+ly*ly+lz*lz,iv=1/sqrtf(D);F nd=fmaxf(0,(n[0]*lx+n[1]*ly+n[2]*lz)*iv)*.85f+.15f;F at=nd/(1+D/(q[3]*q[3]));r[0]+=q[6]*at;r[1]+=q[5]*at;r[2]+=q[4]*at;}
  F fg=expf(-t/95);if(Q[8]>.5f){F nd=fmaxf(0,n[0]*-.45f+n[1]*-.45f+n[2]*.77f);U*p=out+4*(j*W+i);F hz=ss(60,420,t);for(int c=0;c<3;c++)p[c]=cl(L(col[c]*(.42f+.72f*nd+emit),(c==0?226:c==1?214:200),hz),0,255);p[3]=255;continue;}U*p=out+4*(j*W+i);for(int c=0;c<3;c++){F v=col[c]*L(r[c],1.25f,emit)*fg+(c==0?26:c==1?20:14)*(1-fg);v=255*(1-expf(-v/255*1.25f))*1.12f;p[c]=cl(v,0,255);}p[3]=255;}}
