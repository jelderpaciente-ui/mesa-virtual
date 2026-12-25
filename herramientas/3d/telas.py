# Simula telas con viento (banderas, velas, lona caida) con tela.c y guarda su forma en sim/*.npy (filas, columnas, xyz)
import numpy as np,subprocess,sys,math,os
if not os.path.exists('tela'): subprocess.run('gcc -O3 -march=native -ffast-math tela.c -o tela -lm',shell=True,check=True)
PI=math.pi;os.makedirs('sim',exist_ok=True)
def sim(nombre,P,pin,viento,rafaga=.5,pasos=900,g=9.8,dobla=.05,kv=2.,holgura=1.,cil=(),piso=0,sem=1):
    n,m=P.shape[:2];open('/tmp/t.in','wb').write(P.astype('<f4').tobytes()+(~pin).astype('<f4').tobytes());subprocess.run(['./tela',*map(str,(n,m,pasos,g,*viento,rafaga,dobla,kv,holgura,sem,len(cil),piso)),'/tmp/t.in','/tmp/t.out'],input='\n'.join(' '.join(map(str,c)) for c in cil),text=True,check=True);a=np.fromfile('/tmp/t.out','<f4').reshape(n,m,3);np.save(f'sim/{nombre}.npy',a);print('tela',nombre,a.min((0,1)).round(2),a.max((0,1)).round(2),flush=True)
def bandera(nombre,L,H,seed,pasos,pico=0,v=13,raf=.75):
    """asta inclinada hacia popa (-x), la tela vuela hacia +y"""
    m,n=int(L*46),int(H*46);u,w=np.meshgrid(np.linspace(0,1,m),np.linspace(0,1,n));a=np.array([-.16,0,.62]);b=np.array([-.16-H*.72,0,.62+H*.69]);q=(1-pico*u) if pico else 1.;t=.5+(.5-w)*q;P=a+(b-a)*t[...,None]+np.array([0,1,0])*(u*L)[...,None];P[...,0]+=.03*np.sin(u*9+seed);sim(nombre,P,u<1e-6,(1.5,v,2.),raf,pasos,6.,.03,2.6,sem=seed)
def vela(nombre,W,H,z,seed=1,v=11):
    n,m=int(H*24),int(W*24);s,t=np.meshgrid(np.linspace(-1,1,m),np.linspace(0,1,n));P=np.stack([.08+.10*t+.12*np.sin(PI*t)*(1-s**2),s*W/2*(1-.02*t),z-t*H],-1);pin=(t<1e-6)|((t>1-1e-6)&(np.abs(s)>1-3.1/m));Q=P.copy();Q[...,0]+=.02*np.sin(s*7+t*5+seed);sim(nombre,Q,pin,(v,.8,1.),.28,1300,7,.05,2.4,1.16,sem=seed)
def foque():
    n,m=52,110;u,v=np.meshgrid(np.linspace(0,1,m),np.linspace(0,1,n));A,B,C=map(np.array,([-1.7,0,3.2],[1.9,0,.9],[-1.55,-.55,.9]));L=A+(B-A)*u[...,None];K=C+(B-C)*u[...,None];P=L+(K-L)*(v*.985+.0)[...,None];P[...,1]-=.06*np.sin(PI*v);sim('foque',P,(v<1e-6)|((u<1e-6)&(v>1-1e-6)),(2.5,-11,1),.25,1200,7,.05,2.2,1.12,sem=2)
def caida():
    n,m=96,96;u,v=np.meshgrid(np.linspace(-1.35,1.35,m),np.linspace(-1.35,1.35,n));P=np.stack([u*.86-.45+.10*np.sin(v*3),v*.9+.10*np.sin(u*4),.75+.12*np.sin(u*3+1)*np.cos(v*4)],-1);c,s=math.cos(.35),math.sin(.35);sim('caida',P,np.zeros(u.shape,bool),(1.5,1,-2),.6,900,9.8,.03,1.5,1.22,[(-2.4,0,.17,1.2,0,.17,.185),(-.75+1.3*s,.15-1.3*c,.42,-.75-1.3*s,.15+1.3*c,.42,.09)],1,4)
def ondas(*a):
    """bandera con viento a rafagas: la onda viaja a lo largo de la tela"""
    os.environ.update(KY='4.6',OM='14',AX='1.15');bandera(*a);[os.environ.pop(k) for k in('KY','OM','AX')]
J=dict(ban1=lambda:ondas('ban1',1.7,1.0,3,760,0,14,.8),ban2=lambda:ondas('ban2',1.7,1.0,3,850,0,14,.8),ban3=lambda:ondas('ban3',1.7,1.0,5,940,0,14,.8),gal=lambda:bandera('gal',2.7,.55,4,1180,.86,14,.9),vela1=lambda:vela('vela1',3.8,2.9,3.6),vela2=lambda:vela('vela2',5.6,3.7,4.3,3),vela3=lambda:vela('vela3',4.2,3.1,3.8,5),vela4=lambda:vela('vela4',4.2,3.1,3.8,8),foque=foque,caida=caida)
if __name__=='__main__':
    for k in sys.argv[1:] or J: J[k]()
