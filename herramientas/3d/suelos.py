import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf
N=1200
def nz(s,seed): a=gf(np.random.default_rng(seed).normal(size=(N,N)).astype(np.float32),s,mode='wrap');return a/a.std()
def rgb(h): return np.array([int(h[i:i+2],16) for i in(0,2,4)],np.float32)
def ramp(t,cs):
    x=np.linspace(0,1,len(cs));t=t.clip(0,1);return np.stack([np.interp(t,x,[rgb(c)[k] for c in cs]) for k in range(3)],-1)
def suelo(nom,cs,oct_,seed,fz=1.,pied=0,cpied=('4a443c','8a8174'),grieta=0,rizo=0):
    H=sum(a*nz(s,seed+i) for i,(s,a) in enumerate(oct_));y,x=np.mgrid[0:N,0:N]/N*2*np.pi
    if rizo: w=nz(60,seed+20)*.9+nz(25,seed+21)*.35;q=np.sin(x*3+y*26+w*2.2);H=H+rizo*(q+.25*np.sin(2*(x*3+y*26+w*2.2)+.8))
    C=ramp(.5+.10*nz(90,seed+30)+.09*nz(22,seed+31)+.06*nz(4,seed+32)+.04*nz(1,seed+33)+.05*H/max(1e-3,H.std()),cs)
    if grieta: g=np.exp(-(np.abs(nz(34,seed+40))/.035))*(nz(70,seed+41)>.0);H=H-grieta*g;C=C*(1-.35*g[...,None])
    if pied:
        R=np.random.default_rng(seed+50);P=np.zeros((N,N),np.float32);K=np.zeros((N,N),np.float32)
        for _ in range(pied):
            r=R.uniform(3,6) if R.random()<.8 else R.uniform(7,17);cx,cy=R.uniform(0,N,2);m=int(r*1.6)+2;yy,xx=np.mgrid[-m:m+1,-m:m+1];an=R.uniform(0,3.14);u=(xx*np.cos(an)+yy*np.sin(an))/r;v=(-xx*np.sin(an)+yy*np.cos(an))/(r*R.uniform(.6,.95));t=np.arctan2(v,u);d=np.hypot(u,v)*(1+.10*np.sin(3*t+R.uniform(0,6))+.07*np.sin(5*t+R.uniform(0,6)));h=np.sqrt(np.clip(1-d**2.6,0,1))*r*.55;iy=(int(cy)+np.arange(-m,m+1))%N;ix=(int(cx)+np.arange(-m,m+1))%N;S=np.ix_(iy,ix);k=h>P[S];P[S]=np.where(k,h,P[S]);K[S]=np.where(k&(h>0),R.uniform(.15,.95),K[S])
        k=(P>0);H=np.where(k,H+P*.9+.35*nz(1.6,seed+60),H);C=np.where(k[...,None],ramp(K+.10*nz(3,seed+61),cpied),C)
        so=gf(np.roll(k.astype(np.float32)*np.minimum(P,6),(5,5),(0,1)),2.0,mode='wrap');C=np.where(k[...,None],C,C*(1-.10*so.clip(0,5))[...,None])
    H=H*fz;gx=(np.roll(H,-1,1)-np.roll(H,1,1))/2;gy=(np.roll(H,-1,0)-np.roll(H,1,0))/2;n=1/np.sqrt(1+gx**2+gy**2);L=np.array([-.46,-.46,.76]);l=((-gx*L[0]-gy*L[1]+L[2])*n).clip(0,2)/.76;ao=(1-.035*(gf(H,9,mode='wrap')-H).clip(0,9)).clip(.6,1);C=C*((.32+.68*l)*ao)[...,None];Image.fromarray(C.clip(0,255).astype(np.uint8)).save(f'out/suelo_{nom}.png')
suelo('cueva',('3a3129','5f5244','84745f','a08e74'),((45,5),(16,2.6),(5,1.2),(1.5,.35)),1,1,420,('3e372f','8b7e6b'),0)
suelo('cueva_oscura',('1e1c1d','343133','4d494a','67615f'),((45,5),(16,2.6),(5,1.2),(1.5,.35)),101,1,420,('27252a','666268'),0)
suelo('tierra',('4a3522','6f5236','927049','ab8a60'),((60,3),(14,1.2),(4,.8),(1.3,.4)),201,1,330,('5d5448','a39884'))
suelo('arena_desierto',('b08a56','c9a56e','dcbd88','ebd3a4'),((90,6),(20,.8),(1.1,.18)),301,1,40,('8f7a5c','c4b090'),0,1.5)
suelo('nieve',('b9c8d6','d5e0ea','ebf1f6','fbfdff'),((80,7),(22,2.2),(5,.45),(1.2,.10)),401,.9,26,('5b6168','98a0a8'))
suelo('volcanico',('120f0f','241e1d','3a302d','52443f'),((40,5),(12,2.6),(4,1.4),(1.4,.5)),501,1.1,520,('1a1615','4a3f3b'),0)
suelo('planeta_rojo',('6a2f1b','8f4526','b0623a','cb8558'),((60,5),(16,1.6),(4,.8),(1.3,.3)),601,1,380,('4f281b','a8694a'),0)
suelo('luna',('4a4a4d','6c6c6f','8f8f91','b2b1b0'),((60,5),(16,2),(4,.7),(1.3,.3)),701,1,300,('505053','a5a4a3'))
# espacio: fondo sin costura
def espacio(nom,seed,neb):
    R=np.random.default_rng(seed);C=np.zeros((N,N,3),np.float32)+rgb('04050b')
    for i,c in enumerate(neb): t=np.clip(.55*nz(110,seed+i)+.35*nz(45,seed+10+i)+.18*nz(18,seed+20+i)-.35,0,1.6)[...,None];C+=rgb(c)*t*.55
    for r,n,b in((.6,1500,190),(1.0,260,900),(1.8,46,4200)):
        a=np.zeros((N,N),np.float32);a[R.integers(0,N,n),R.integers(0,N,n)]=R.uniform(.3,1,n)*b;q=gf(a,r,mode='wrap');C+=q[...,None]*np.array([1,.97,.93])
    Image.fromarray(C.clip(0,255).astype(np.uint8)).save(f'out/suelo_{nom}.png')
espacio('espacio_estrellas',11,());espacio('espacio_nebulosa_azul',12,('1a3a8a','5a2a8a'));espacio('espacio_nebulosa_roja',13,('8a2a2a','8a5a1a'))
def madera(nom,cs,seed,w=40):
    R=np.random.default_rng(seed);C=np.zeros((N,N,3),np.float32);H=np.zeros((N,N),np.float32);f=gf(R.normal(size=(N,N)).astype(np.float32),(1.1,34),mode='wrap');f/=f.std();g=gf(R.normal(size=(N,N)).astype(np.float32),(5,90),mode='wrap');g/=g.std();h=gf(R.normal(size=(N,N)).astype(np.float32),(.6,9),mode='wrap');h/=h.std()
    for j in range(N//w):
        L=[];
        while sum(L)<N-150: L.append(int(R.uniform(200,470)))
        L=[int(l*N/sum(L)) for l in L];L[-1]=N-sum(L[:-1]);a=int(R.integers(0,N));dy=int(R.integers(N))
        for l in L:
            ix=(a+np.arange(l))%N;iy=np.arange(j*w,(j+1)*w);sx=int(R.integers(N));F=np.ix_((iy+dy)%N,(ix+sx)%N);t=.5+R.normal(0,.10)+.13*f[F]+.10*g[F]+.04*h[F];c=ramp(t,cs)*R.uniform(.82,1.14)
            u=np.minimum(np.arange(l),np.arange(l)[::-1]);v=np.minimum(np.arange(w),np.arange(w)[::-1]);e=np.minimum(np.minimum.outer(v,u)*1.0,4)/4;c=c*(.28+.72*e**.6)[...,None];S=np.ix_(iy,ix);C[S]=c;H[S]=1.6*e+.22*f[F]+R.uniform(0,.5);a+=l
    gx=(np.roll(H,-1,1)-np.roll(H,1,1))/2;gy=(np.roll(H,-1,0)-np.roll(H,1,0))/2;l=(1-.45*gx*-1*-1-.45*gy*-1*-1);l=1+.30*(gx+gy);Image.fromarray((C*l.clip(.6,1.4)[...,None]).clip(0,255).astype(np.uint8)).save(f'out/suelo_{nom}.png')
madera('madera',('3f2b1a','6b4a2e','8f6841','ad8558'),1);madera('madera_oscura',('24150d','44291a','5f3b26','7a5036'),2);madera('madera_gris',('3b3733','5f5a53','827b71','a09889'),3)
def ajedrez(nom,a,b,seed,c=100):
    y,x=np.mgrid[0:N,0:N];k=((x//c+y//c)%2)[...,None];V=np.exp(-np.abs(nz(40,seed)+.4*nz(12,seed+1))/.06)*.5+np.exp(-np.abs(nz(26,seed+2)+.5*nz(7,seed+3))/.04)*.3;n=(.5+.13*nz(30,seed+4)+.05*nz(5,seed+5));C=np.where(k,ramp(n+.5*V*.6,a),ramp(n-.5*V*.5,b));u=np.minimum(x%c,c-1-x%c);v=np.minimum(y%c,c-1-y%c);e=np.minimum(np.minimum(u,v),3)/3;h=((x%c<3)|(y%c<3))*.10-((x%c>c-4)|(y%c>c-4))*.10;Image.fromarray((C*(.45+.55*e+h)[...,None]).clip(0,255).astype(np.uint8)).save(f'out/suelo_{nom}.png')
ajedrez('marmol_ajedrez',('1a1a1e','2b2b31','6a6a72'),('b5aea2','d8d2c6','efeae0'),5);ajedrez('marmol_blanco',('b5aea2','d8d2c6','efeae0'),('bdb6aa','dcd6ca','f2ede4'),8,150);ajedrez('marmol_rojo',('3a0f0c','6a1f18','9a4a3a'),('b5aea2','d8d2c6','efeae0'),9)
