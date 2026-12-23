// gcc -O3 -march=native -ffast-math -fopenmp mao.c -lm ; a mao dela como corpo solido (medida no desenho dos 8 lados): mao saida W H S n escala
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
typedef struct{float a[3],b[3],ra,rb,k;int id;}Cap;
#define N 17
static Cap C[N]={
 {{0,0,0},{0,1,0},36,36,1,0},{{0,10,0},{2,62,0},31,30,10,0},
 {{2,55,12},{12,150,42},25,19,18,1},{{2,55,4},{16,154,13},27,21,18,1},{{2,55,-6},{13,150,-17},26,20,18,1},{{1,55,-14},{7,142,-43},24,17,18,1},
 {{12,150,42},{13,196,46},14.5,13,5,2},{{13,196,46},{6,226,47},13,12,3,2},{{6,226,47},{-4,250,47},12,10,3,2},
 {{16,154,13},{17,203,13},15,13.5,5,3},{{17,203,13},{4,262,12},13.5,10.3,3,3},
 {{13,150,-17},{13,197,-20},14.5,13,5,4},{{13,197,-20},{-3,250,-21},13,10,3,4},
 {{7,142,-43},{5,180,-51},13,11.5,5,5},{{5,180,-51},{-9,218,-56},11.5,9,3,5},
 {{2,62,18},{-8,112,48},24,18,16,6},{{-8,112,48},{-7,172,84},16.5,10.5,4,6}};
static float cap(const Cap*c,const float*p){float d[3],q[3],dd=0,qd=0;for(int i=0;i<3;i++){d[i]=c->b[i]-c->a[i];q[i]=p[i]-c->a[i];dd+=d[i]*d[i];qd+=d[i]*q[i];}float t=qd/dd;t=t<0?0:t>1?1:t;float s=0;for(int i=0;i<3;i++){float e=q[i]-d[i]*t;s+=e*e;}return sqrtf(s)-(c->ra+(c->rb-c->ra)*t);}
static float sm(float a,float b,float k){float h=k-fabsf(a-b);if(h<0)h=0;return (a<b?a:b)-h*h/(4*k);}
static float sdf(const float*p,int*id){ // dedos vizinhos nao se fundem: cada dedo entra na palma, e entre si so o menor
 float g[7];for(int i=0;i<7;i++)g[i]=1e9;for(int i=0;i<N;i++){float d=cap(&C[i],p);int j=C[i].id;g[j]=g[j]>1e8?d:sm(g[j],d,C[i].k);}
 float b=sm(g[1],g[0],14),m=1e9;int w=1;for(int j=2;j<7;j++){float e=sm(b,g[j],j==6?14:7);if(e<m){m=e;w=g[j]<b?j:1;}}if(id)*id=w;return m;}
int main(int c,char**v){int W=atoi(v[2]),H=atoi(v[3]),S=atoi(v[4]),n=atoi(v[5]);float esc=atof(v[6]);FILE*f=fopen(v[1],"wb");int w=W*S,h=H*S;float*o=malloc(sizeof(float)*w*h*5);
 for(int q=0;q<n;q++){float t=2*M_PI*q/n,co=cosf(t),si=sinf(t);
  #pragma omp parallel for schedule(dynamic)
  for(int y=0;y<h;y++)for(int x=0;x<w;x++){float X=((x+.5f)/S-W*.5f)/esc,Y=((y+.5f)/S)/esc-38,z=150;float*r=o+5*(y*w+x);r[0]=-1e3;r[1]=r[2]=r[3]=r[4]=0;
   for(int s=0;s<70;s++){float p[3]={X*co+z*si,Y,-X*si+z*co};float d=sdf(p,0);if(d<.25f){int id;float e=.6f,g[3];for(int k=0;k<3;k++){float a[3]={p[0],p[1],p[2]},b[3]={p[0],p[1],p[2]};a[k]+=e;b[k]-=e;g[k]=sdf(a,0)-sdf(b,0);}sdf(p,&id);float l=sqrtf(g[0]*g[0]+g[1]*g[1]+g[2]*g[2])+1e-9;float nx=(g[0]*co-g[2]*si)/l,nz=(g[0]*si+g[2]*co)/l;r[0]=z;r[1]=nx;r[2]=g[1]/l;r[3]=nz;r[4]=id;break;}z-=d*.95f;if(z<-150)break;}}
  fwrite(o,4,(size_t)w*h*5,f);}fclose(f);return 0;}
