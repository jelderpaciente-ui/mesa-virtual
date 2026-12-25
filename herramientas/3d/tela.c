/* tela por restricciones de posicion: gravedad, viento con rafagas, choque con piso y cilindros */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef struct{float x,y,z;}V;
static V sub(V a,V b){return(V){a.x-b.x,a.y-b.y,a.z-b.z};}static float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static V cr(V a,V b){return(V){a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
int main(int c,char**v){int n=atoi(v[1]),m=atoi(v[2]),pasos=atoi(v[3]);float g=atof(v[4]),wx=atof(v[5]),wy=atof(v[6]),wz=atof(v[7]),raf=atof(v[8]),dob=atof(v[9]),kv=atof(v[10]),hol=atof(v[11]);int sem=atoi(v[12]),nc=atoi(v[13]);float cil[8][7];for(int i=0;i<nc;i++)for(int j=0;j<7;j++)scanf("%f",&cil[i][j]);int piso=atoi(v[14]);
 FILE*f=fopen(v[15],"rb");int N=n*m;V*p=malloc(N*sizeof(V)),*q=malloc(N*sizeof(V)),*nr=malloc(N*sizeof(V));float*w=malloc(N*4);fread(p,sizeof(V),N,f);fread(w,4,N,f);fclose(f);for(int i=0;i<N;i++)q[i]=p[i];
 int nk=0,cap=N*6;int*A=malloc(cap*4),*B=malloc(cap*4);float*L=malloc(cap*4),*S=malloc(cap*4);
#define K(a,b,s) {A[nk]=a;B[nk]=b;V d=sub(p[a],p[b]);L[nk]=sqrtf(dot(d,d))*(s>=.9f?hol:hol);S[nk++]=s;}
 for(int i=0;i<n;i++)for(int j=0;j<m;j++){int k=i*m+j;if(j+1<m)K(k,k+1,1.f)if(i+1<n)K(k,k+m,1.f)if(i+1<n&&j+1<m){K(k,k+m+1,.35f)K(k+1,k+m,.35f)}if(j+4<m&&dob>0)K(k,k+4,dob)if(i+4<n&&dob>0)K(k,k+4*m,dob)}
 float KY=getenv("KY")?atof(getenv("KY")):2.9f,OM=getenv("OM")?atof(getenv("OM")):4.1f,AX=getenv("AX")?atof(getenv("AX")):.45f;
 srand(sem);float f1=rand()%628*.01f,f2=rand()%628*.01f,f3=rand()%628*.01f,dt=1.f/240;
 for(int t=0;t<pasos;t++){float T=t*dt,am=fminf(1,T*2);
  for(int i=0;i<n;i++)for(int j=0;j<m;j++){int k=i*m+j;V a=sub(p[i*m+(j+1<m?j+1:j)],p[i*m+(j?j-1:0)]),b=sub(p[(i+1<n?i+1:i)*m+j],p[(i?i-1:0)*m+j]);V c=cr(a,b);float l=sqrtf(dot(c,c))+1e-9f;nr[k]=(V){c.x/l,c.y/l,c.z/l};}
  for(int k=0;k<N;k++){if(w[k]==0)continue;V e=p[k];V vel={(p[k].x-q[k].x)/dt,(p[k].y-q[k].y)/dt,(p[k].z-q[k].z)/dt};
   float s1=sinf(2.3f*T+1.7f*e.y+1.3f*e.x+f1),s2=sinf(OM*T-KY*e.y+2.1f*e.z+f2),s3=sinf(6.7f*T+4.3f*e.x+3.7f*e.z-3.1f*e.y+f3),s4=sinf(11.f*T-6.1f*e.y+5.3f*e.z+f1);float wm=sqrtf(wx*wx+wy*wy+wz*wz);
   V u={(wx+raf*wm*(AX*s2+.25f*s4))*am,(wy+raf*wm*(.35f*s1+.2f*s3))*am,(wz+raf*wm*(.40f*s3+.25f*s2))*am};V r={u.x-vel.x,u.y-vel.y,u.z-vel.z};float d=dot(r,nr[k])*kv;V ac={nr[k].x*d+r.x*.12f,nr[k].y*d+r.y*.12f,nr[k].z*d+r.z*.12f-g};
   V nu={p[k].x+(p[k].x-q[k].x)*.996f+ac.x*dt*dt,p[k].y+(p[k].y-q[k].y)*.996f+ac.y*dt*dt,p[k].z+(p[k].z-q[k].z)*.996f+ac.z*dt*dt};q[k]=p[k];p[k]=nu;}
  for(int it=0;it<18;it++){int ini=it&1?nk-1:0,pa=it&1?-1:1;for(int x=0,k=ini;x<nk;x++,k+=pa){int a=A[k],b=B[k];float wa=w[a],wb=w[b],ws=wa+wb;if(ws==0)continue;V d=sub(p[a],p[b]);float l=sqrtf(dot(d,d))+1e-9f,e=(l-L[k])/l*S[k]/ws;if(S[k]<.3f&&l>L[k])continue;p[a].x-=d.x*e*wa;p[a].y-=d.y*e*wa;p[a].z-=d.z*e*wa;p[b].x+=d.x*e*wb;p[b].y+=d.y*e*wb;p[b].z+=d.z*e*wb;}
   for(int k=0;k<N;k++){if(w[k]==0)continue;if(piso&&p[k].z<.012f){p[k].z=.012f;p[k].x+=(q[k].x-p[k].x)*.3f;p[k].y+=(q[k].y-p[k].y)*.3f;}for(int i=0;i<nc;i++){float*C=cil[i];V a={C[0],C[1],C[2]},d={C[3]-C[0],C[4]-C[1],C[5]-C[2]},e=sub(p[k],a);float u=dot(e,d)/dot(d,d);if(u<0||u>1)continue;V o={e.x-d.x*u,e.y-d.y*u,e.z-d.z*u};float l=sqrtf(dot(o,o));if(l<C[6]&&l>1e-6f){float s=C[6]/l-1;p[k].x+=o.x*s;p[k].y+=o.y*s;p[k].z+=o.z*s;p[k].x+=(q[k].x-p[k].x)*.25f;p[k].y+=(q[k].y-p[k].y)*.25f;}}}}
 }
 f=fopen(v[16],"wb");fwrite(p,sizeof(V),N,f);fclose(f);return 0;}
