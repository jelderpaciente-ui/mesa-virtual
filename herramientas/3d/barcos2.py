import os
# Barcos como estructuras completas: casco, cubiertas a varios niveles, escaleras, barandas, proa, timon y (aparte) aparejo. 1 unidad = 1 casilla, proa a +x
from mar import *
import json
IRO=lambda:HIERRO();LA=lambda:LATON();NEG=lambda:mt('ngr',lambda:(lambda m:(m.base('050403',1),m.m)[1])(M('ngr')));JAR=lambda:CABO(ALQ)
for k,v in dict(MB=MB,LAT=LA,IR=IRO,CO=lambda:CABO(),WX=lambda t=0:MB(t,0,2),WY=lambda t=0:MB(t,1,2),rope=lambda p,r,m:soga(p,r,m,lados=8)).items():
    setattr(B0,k,v);globals()[k]=v
GEO={}
def normales(P,ce):
    """normales hacia afuera con inglete en las esquinas"""
    P=np.asarray(P,float);a=(P-np.roll(P,1,0));b=(np.roll(P,-1,0)-P)
    if not ce: a[0]=b[0];b[-1]=a[-1]
    u=lambda d:d/np.maximum(np.linalg.norm(d,axis=1,keepdims=True),1e-9)
    a,b=u(a),u(b);t=u(a+b);k=np.clip((t*a).sum(1,keepdims=True),.62,1);return np.c_[t[:,1],-t[:,0]]/k
B0.normales=normales
def ancho(L,W,t): f=forma_n(t);return lambda x:float(f(np.array(np.clip(x/L+.5,0,1))))*W/2
def contorno(L,W,t):
    P=linea(L,W,t)
    if t=='doble': return P[:-1]
    h=P[-1][1] if P[-1][1]>0 else W/2*.7;P=P[(P[:,0]<-L/2+1e-6)|(P[:,0]>-L/2+min(.6,L*.06))];y=np.linspace(h,-h,8)[1:-1];return np.r_[P,np.c_[np.full(len(y),-L/2),y]]
def corre_(P,d): return P+normales(P,True)*d
def region(P,xa,xb,h):
    """tramos abiertos (antihorario) del contorno entre xa y xb"""
    n=len(P);k=(P[:,0]>xa+1e-6)&(P[:,0]<xb-1e-6);c=np.nonzero(~k)[0]
    if len(c)==0: return [P]
    Q=np.roll(np.arange(n),-c[0]);r=[];a=[]
    for i in Q:
        if k[i]: a.append(i)
        elif a: r.append(P[a]);a=[]
    if a: r.append(P[a])
    o=[]
    for q in r:
        for e in(0,-1):
            xe=xa if abs(q[e][0]-xa)<abs(q[e][0]-xb) else xb;p=np.array([[xe,math.copysign(h(xe),q[e][1])]])
            if abs(q[e][0]-xe)<.5: q=np.r_[p,q] if e==0 else np.r_[q,p]
        o.append(q)
    return [q[np.r_[True,np.hypot(*np.diff(q,axis=0).T)>1e-3]] for q in o]
def corta_s(Q,s0,s1):
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];k=(s>s0)&(s<s1);p=lambda u:[np.interp(u,s,Q[:,0]),np.interp(u,s,Q[:,1])];return np.r_[[p(s0)],Q[k],[p(s1)]]
def largo(Q): return float(np.hypot(*np.diff(Q,axis=0).T).sum())
def costado(R,Q,al,ins,cal,pint=None,fondo=.30,ce=False):
    """tracas del casco por fuera, de la borda hacia abajo"""
    a=-ins+.05;z=al-.05;i=0
    while a<fondo:
        w=.062;ci=(i%4==2);g=.022 if ci else 0;m=MB(5+i,0,4) if ci else MB(3+i*2,0,1,pint if pint and i<(3 if ins>.05 else 1) else None);barrido(Q,[(a-.03,z),(a+w+g,z-.02),(a+w+g+.004,z-.13),(a-.03,z-.15)],m,ce);a+=w;z-=.12;i+=1
def borda2(R,Q,z,al,ins,cal,post=.55,portas=0,pint=None,ce=False):
    N=normales(Q,ce);I=Q-N*ins
    costado(R,Q,al,ins,cal,pint,ce=ce);L=largo(I);seg=[(0,L)];hu=[]
    if portas:
        n=max(1,int((L-.9)/portas));e=(L-(n-1)*portas)/2;hu=[e+i*portas for i in range(n)];b=[0]+[q for h in hu for q in(h-.29,h+.29)]+[L];seg=list(zip(b[::2],b[1::2]))
    for a,b in seg:
        q=corta_s(I,a,b) if not ce else I;barrido(q,[(-.05,z-.02),(-.05,al),(.05,al),(.05,z-.02)],MB(2,0,3),ce)
        barrido(q,[(-.10,al-.005),(-.105,al+.03),(-.085,al+.05),(.085,al+.05),(.105,al+.03),(.10,al-.005)],MB(1,0,2 if cal!=1 else 3),ce)
        if not ce:
            for e in(0,-1): d=q[1]-q[0] if e==0 else q[-1]-q[-2];box('ca',.05,.20,al-z+.03,(*(q[e]+(.025 if e==0 else -.025)*d/max(1e-6,np.linalg.norm(d))),(al+z)/2+.015),MB(4,2,3),(0,0,math.atan2(d[1],d[0])),.012)
        for x,y,t in en_linea(q,post,ce): c,s=math.sin(t),-math.cos(t);box('p',.085,.075,al-z,(x-c*.085,y-s*.085,(al+z)/2-.01),MB(4,2,3),(0,0,t),.012)
    for h in hu:
        q=corta_s(I,h-.29,h+.29);barrido(q,[(-.06,z),(-.06,z+.10),(.09,z+.10),(.09,z)],MB(5,0,3),False);x,y,t=en_linea(q,2,False)[0];nx,ny=math.sin(t),-math.cos(t);box('tp',.56,.36,.05,(x+nx*.27,y+ny*.27,z+.14),MB(1,0,1,'rojo'),(0,0,t),.012);[box('bi',.05,.34,.03,(x+nx*.24+s*.18*math.cos(t),y+ny*.24+s*.18*math.sin(t),z+.18),IRO(),(0,0,t),.006) for s in(-1,1)]
        for s in(-1,1): aro(x-nx*.09+s*.40*math.cos(t),y-ny*.09+s*.40*math.sin(t),z+.30,.045,.012,IRO(),(PI/2,0,t))
    barrido(I,[(-.24,z+.022),(-.24,z+.045),(-.05,z+.06)],MB(5,0,3),ce)
@juntos
def cubierta(R,D,z,cal=0,a=.185):
    """tablazon larga calafateada"""
    D=np.asarray(D);relleno(D,z-.03,mt('cala',lambda:colmat2('0f0b08')));y0,y1=D[:,1].min()+.02,D[:,1].max()-.02;n=round((y1-y0)/a);n+=1-n%2;a=(y1-y0)/n
    for j in range(n):
        y=y0+(j+.5)*a;q=cruza_y(D,y)
        if q is None: continue
        q1=cruza_y(D,y-a*.45) or q;q2=cruza_y(D,y+a*.45) or q;xa,xb=max(q1[0],q2[0],q[0])-.05,min(q1[1],q2[1],q[1])+.05;x=xa-(1.1*((j*2)%5))%3.6;eje=j==n//2
        while x<xb:
            l=3.6+R.uniform(-.5,.5);p,r=max(x,xa),min(x+l,xb)
            if r-p>.06:
                k=int(R.integers(7));o=box('t',r-p-.008,a-.016,.05,((p+r)/2,y,z+R.uniform(-.003,.003)+(.004 if eje else 0)),MB(k,0,3 if eje else cal),(0,0,0),.007)
                for e in np.arange(p+.06,r-.05,.9): [clavo(e,y+s*a*.26,z+.018) for s in(-1,1)]
                clavo(r-.05,y+a*.2,z+.018);clavo(r-.05,y-a*.2,z+.018)
            x+=l
def baranda(R,x,ya,yb,z,h=.42):
    if yb-ya<.2: return
    box('pi',.13,yb-ya,.05,(x,(ya+yb)/2,z+h),MB(1,1,3),(0,0,0),.018);box('ps',.10,yb-ya,.05,(x,(ya+yb)/2,z+.04),MB(3,1,3),(0,0,0),.012);n=max(2,round((yb-ya)/.17))
    for i in range(n): y=ya+(i+.5)*(yb-ya)/n;ico(1,3,MB(3,2,2),(x,y,z+h*.45),None,(.04,.04,.15));cyl(.022,h,MB(3,2,2),(x,y,z+h/2),seg=10)
    for y in(ya,yb): box('po',.15,.15,h+.12,(x,y,z+h/2+.04),MB(4,2,3),(0,0,0),.025);ico(.075,4,LA(),(x,y,z+h+.15),None,(1,1,.9))
def escala(R,x,y,w,z0,z1,d=1,pas=1):
    """escalera de madera que baja hacia d desde x"""
    n=max(3,round((z1-z0)/.125));h=(z1-z0)/n;p=.215
    for i in range(n-1):
        zz=z1-(i+1)*h;xx=x+d*(.09+(i+.5)*p);box('e',p+.03,w-.10,.05,(xx,y,zz),MB(i+1,1,2 if 0 else 0),(R.normal(0,.004),0,0),.014);box('g',.03,w-.10,.006,(xx+d*(p/2-.005),y,zz+.025),MB(2,1,3),(0,0,0),.002)
    L=(n-1)*p+.12;a=math.atan2(z1-z0,L)
    for s in(-1,1): box('z',math.hypot(L,z1-z0)-.05,.055,.17,(x+d*(L/2+.03),y+s*(w/2-.03),(z0+z1)/2-.03),MB(3,0,3),(0,d*a,0),.012)
    if pas:
        for s in(pas if isinstance(pas,tuple) else(-1,1)):
            yy=y+s*(w/2-.03);A,B=(x+d*.05,z1+.40),(x+d*(L+.0),z0+.46);cyl(.036,math.hypot(B[0]-A[0],B[1]-A[1]),MB(1,2,2),((A[0]+B[0])/2,yy,(A[1]+B[1])/2),(0,PI/2+math.atan2(A[1]-B[1],abs(B[0]-A[0]))*1 if d>0 else PI/2-math.atan2(A[1]-B[1],abs(B[0]-A[0])),0),seg=14);box('pz',.10,.10,.52,(B[0],yy,z0+.26),MB(4,2,3),(0,0,0),.02);ico(.055,3,LA(),(B[0],yy,z0+.56))
    return L
def cabilla(R,x,y,z,s,n=4,rollos=1):
    """cabillero pegado a la borda con cabos adujados"""
    box('cb',n*.24+.1,.13,.05,(x,y,z),MB(4,0,3),(0,0,0),.012)
    for i in range(n): xx=x+(i-(n-1)/2)*.24;cyl(.02,.24,MB(1,2,2),(xx,y,z+.04),seg=10);ico(.028,3,MB(1,2,2),(xx,y,z+.16));rollos and soga([(xx+.05*math.cos(b)*(1+.2*math.sin(b*3)),y-s*.02-s*.07*(b/(TA*3))+.045*math.sin(b),z+.06+.012*b/TA) for b in np.linspace(0,TA*3,40)],.014,CABO(),lados=6,suave=0)
def cornam(x,y,z,g): box('co',.16,.08,.04,(x,y,z+.02),MB(4,0,3),(0,0,g),.01);cyl(.02,.30,IRO(),(x,y,z+.09),(0,PI/2,g),seg=10);[cyl(.022,.07,IRO(),(x+s*.045*math.cos(g),y+s*.045*math.sin(g),z+.055),seg=8) for s in(-1,1)]
def farola(x,y,z,s=1.):
    def g(): 
        vi=mt('vid',lambda:(lambda m:(m.base(m.ramp(m.noise(m.coord(),7,4),[(.35,'7a4f1c'),(.65,'d39a45')]),.12),m.p.inputs['Emission Color'].__setattr__('default_value',(1,.5,.14,1)),m.p.inputs['Emission Strength'].__setattr__('default_value',.18),m.m)[3])(M('vid')))
        cyl(.17,.05,LA(),(0,0,.02),seg=8,smooth=False);cyl(.215,.05,LA(),(0,0,.03),seg=8,smooth=False);cyl(.200,.34,vi,(0,0,.21),r2=.105,seg=8,smooth=False);[box('n',.022,.022,.37,(.155*math.cos(a),.155*math.sin(a),.21),LA(),(0,-.275,a),.005) for a in np.arange(8)*PI/4];aro(0,0,.20,.158,.008,LA());cyl(.118,.03,LA(),(0,0,.39),seg=8,smooth=False);cyl(.108,.12,LA(),(0,0,.46),r2=.05,seg=8,smooth=False);cyl(.05,.07,LA(),(0,0,.56),r2=.035,seg=16);ico(.042,3,LA(),(0,0,.62))
    e=grupo_r(g,(x,y,z),(0,0,0));e.scale=(s,)*3
def proa(R,L,W,z,cal,s=1.,mascaron=1):
    """tajamar con enjaretado, barandillas curvas, mascaron y baupres"""
    x=L/2;b=lambda u:np.array([x-1.0*s+3.0*s*u,(.98*s)*(1-u)**1.35])
    for q in(-1,1):
        for r,zz,m in((1.0,z+.42,MB(1,0,3)),(.80,z+.18,MB(2,0,1)),(1.12,z-.02,MB(6,0,4))):
            P=np.array([[b(u)[0],q*b(u)[1]*r] for u in np.linspace(0,1,26)]);P=P if q<0 else P[::-1];barrido(P,[(-.055,zz-.05),(-.055,zz+.05),(.055,zz+.05),(.055,zz-.05)],m,False)
        for u in(.18,.36,.54,.72): p=b(u);box('cu',.07,.07,.42,(p[0],q*p[1]*.95,z+.2),MB(4,2,3),(0,0,0),.015)
    relleno([(b(u)[0],-b(u)[1]*.8) for u in np.linspace(0,.97,14)]+[(b(u)[0],b(u)[1]*.8) for u in np.linspace(.97,0,14)],z+.02,NEG())
    for u in np.linspace(.02,.9,round(17*s)): p=b(u);box('j',.05,1.6*p[1]+.02,.05,(p[0],0,z+.10),MB(int(u*40),1,0),(0,0,0),.008)
    for y in np.arange(-.8,.81,.13)*s:
        u=1-min(1,(abs(y)/.8/.98/s))**(1/1.35);x1=b(u*.93)[0];x1>x-.9*s and box('j',x1-x+1.0*s,.05,.05,((x1+x-1.0*s)/2,y,z+.115),MB(int(y*50)%7,0,0),(0,0,0),.008)
    box('ta',2.5*s,.15,.4,(x+.75*s,0,z-.0),MB(5,0,1),(0,-.10,0),.04)
    if mascaron:
        def g():
            o=LA();ico(1,5,o,(0,0,0),lambda v:1+.10*math.sin(v.x*9)*max(0,1-abs(v.z)),(.34,.15,.16),(0,-.4,0));ico(.12,4,o,(.30,0,.16),None,(1.1,.9,1));[soga([(-.1,q*.10,.02),(-.30,q*.26,.10),(-.52,q*.30,.05),(-.62,q*.22,.0),(-.50,q*.17,.02),(-.42,q*.22,.05)],.035,o,lados=10) for q in(-1,1)];[ico(1,3,o,(-.02-.09*i,0,.17-.02*i),None,(.06,.05-.004*i,.05)) for i in range(6)]
        e=grupo_r(g,(x+2.15*s,0,z+.18),(0,0,0));e.scale=(s,)*3
def bau(R,x0,x1,z0,z1,r=.17,red=1):
    L=math.hypot(x1-x0,z1-z0);cyl(r,L,MB(1,2,2),((x0+x1)/2,0,(z0+z1)/2),(0,PI/2-math.atan2(z1-z0,x1-x0),0),r2=r*.55,seg=28);at=lambda u:(x0+(x1-x0)*u,z0+(z1-z0)*u,r*(1-.45*u))
    for u in(.10,.42,.70,.96): x,z,q=at(u);cyl(q+.012,.07,IRO(),(x,0,z),(0,PI/2-math.atan2(z1-z0,x1-x0),0),seg=26)
    for i in range(6): x,z,q=at(.26+i*.011);aro(x,0,z,q+.012,.022,CABO(),(0,PI/2,0))
def palo(R,x,z0,H,r=.20,cofa=0,zc=2.7):
    cyl(r+.10,.12,MB(4,0,3),(x,0,z0+.05),seg=28);aro(x,0,z0+.13,r+.05,.03,IRO());cyl(r,H-z0,MB(1,2,2),(x,0,(H+z0)/2),r2=r*.72,seg=32);[cyl(r*(1-.28*(q-z0)/(H-z0))+.012,.07,IRO(),(x,0,q),seg=30) for q in np.linspace(z0+.7,H-.15,5)];cyl(r*.74,.03,MB(2,0,3),(x,0,H+.01),seg=28);ico(r*.55,4,MB(4,0,3),(x,0,H+.06),None,(1,1,.7))
    if cofa:
        n=14;rc=cofa
        for i in range(n): a=(i+.5)*TA/n;sector(r*1.02,rc,a-TA/n/2+.012,a+TA/n/2-.012,zc-.05,zc,MB(i,0,0),x,0,n=6)
        aro(x,0,zc+.03,rc,.035,MB(4,0,3));aro(x,0,zc+.34,rc+.03,.028,MB(1,0,3));[cyl(.02,.34,MB(3,2,3),(x+(rc+.015)*math.cos(a),(rc+.015)*math.sin(a),zc+.17),seg=10) for a in np.arange(12)*TA/12]
def obenques(R,xm,h,zm,zb=.7,n=5,paso=.27,sal=.34):
    for s in(-1,1):
        Y=s*(h+sal);box('mg',n*paso+.25,.30,.06,(xm-.1-(n-1)*paso/2,s*(h+sal-.13),zb-.12),MB(3,0,1),(0,0,0),.015);A=[np.array([xm-.1-i*paso,Y,zb]) for i in range(n)];B=[np.array([xm-.02*i,s*.16,zm]) for i in range(n)]
        for a,b in zip(A,B): soga([a,b],.017,JAR(),lados=6);cyl(.042,.05,MB(4,2,4),(*(a+(b-a)*.04),),(.9*s,0,0),seg=12);cyl(.042,.05,MB(4,2,4),(*(a+(b-a)*.11),),(.9*s,0,0),seg=12)
        for u in np.arange(.17,.90,.085): soga([a+(b-a)*u+np.array([0,0,-.012*(i%2)]) for i,(a,b) in enumerate(zip(A,B))],.009,JAR(),lados=5,suave=0)
def recogida(R,x,z,W,seed=1,col='b5a587',r0=.10):
    """verga con la vela aferrada encima"""
    k=max(3,round(W/.52));n=int(W*130);y,a=np.meshgrid(np.linspace(-W/2,W/2,n),np.linspace(0,TA,150));u=y/W+.5;g=np.random.default_rng(seed);fa=np.sin(u*PI*k+.25*nz(u.shape,(60,90),seed+8));f=np.abs(np.sin(u*PI*k))**.55;pan=1-.42*(2*np.abs(u-.5))**2;n1,n2,n3=(nz(y.shape,q,seed+i) for i,q in enumerate(((12,60),(4,34),(2.2,12))));plie=np.sin(a*9+n1*2.2+u*W*3.1)
    r=(.074+(r0*.62+.020*n1)*(.55+.45*f)+.013*n2+.013*plie*(.4+.6*f)+.004*n3)*pan;X=x+.03+.035*nz(y.shape,(400,55),seed+5)*0+1.30*r*np.cos(a)+.02*n1;Z=z+.06+r*np.sin(a)*.92;C=np.broadcast_to(c_(col),(*y.shape,3))*(.74+.09*n1+.10*n2+.04*n3-.30*(1-f)**2+.10*plie)[...,None].clip(.12,1.1);grid(X,y,Z,C.clip(0,1),TELA(.10))
    for i in range(k+1): yy=-W/2+i*W/k;q=(.07+r0*.34)*(1-.42*(2*abs(i/k-.5))**2);[soga([(x+.02+(q+.03)*1.25*math.cos(b),yy+d,z+.07+(q+.02)*math.sin(b)) for b in np.linspace(-.6,PI+.6,14)],.013,CABO(),lados=6) for d in(-.02,.02)]
def verga(R,x,z,W,r=.075):
    y=np.linspace(0,1,3)
    for s in(-1,1): cyl(r,W/2+.02,MB(1,1,2),(x,s*W/4,z),(-s*PI/2,0,0),r2=r*.55,seg=22);cyl(r*.55+.012,.05,IRO(),(x,s*(W/2-.12),z),(PI/2,0,0),seg=18)
    [aro(x,q,z,r+.008,.016,JAR(),(PI/2,0,0)) for q in(-.10,-.06,-.02,.02,.06,.10)]
def lona(col='b5a587',pan=.42,W=4.,ray=None,seed=1,f=.55,riz=(.30,.42)):
    """color de vela: panos cosidos, bandas de rizos y mugre"""
    def g(u,v):
        C=np.broadcast_to(c_(col),(*u.shape,3)).copy();q=u*W/pan
        if ray: C=np.where(((q/1.5)%2<1)[...,None],c_(ray),C)
        C=C*(1-.30*np.exp(-(((q+.5)%1-.5)/.035)**2)+.05*np.sin(np.floor(q)*2.4))[...,None]
        for r in riz: C=C*(1-.22*np.exp(-((v-r)/.006)**2)-.5*((np.abs(v-r-.006)<.012)&(np.abs(((q*2)%1)-.5)<.05)))[...,None]
        C=C*(1-.35*np.exp(-np.minimum.reduce([u*W,(1-u)*W,v*3,(1-v)*3])/.03))[...,None];return sucio(C,u,v,seed,f)
    return g
def plena(R,x,z,nombre,W0,esc=1.,**k):
    """vela llena de viento con su verga; W0,z0 de la simulacion"""
    z0=dict(vela1=3.6,vela2=4.3,vela3=3.8,vela4=3.8)[nombre];o=pano(nombre,lona(W=W0*esc,**k),esc=esc);o.location=(x-.02,0,z-z0*esc);verga(R,x,z,W0*esc+.55)
    for y in np.arange(-W0*esc/2+.06,W0*esc/2,.30): soga([(x+.09,y,z-.05),(x+.06,y+.015,z+.075),(x-.03,y+.02,z+.085),(x-.09,y+.03,z)],.011,CABO(),lados=5)
    soga([(x-.05,-W0*esc/2-.1,z+.05),(x-.18,-.1,z+1.1)],.012,JAR(),lados=5);soga([(x-.05,W0*esc/2+.1,z+.05),(x-.18,.1,z+1.1)],.012,JAR(),lados=5)
def estay(P,r=.018): soga(P,r,JAR(),lados=6)
def ondea(x,y,z,k,esc=1.,rot=-PI/2,col='4c1812',palo_=1):
    """bandera simulada en lo alto; el viento va hacia la proa"""
    def g():
        pano(k,lambda u,v:sucio(np.broadcast_to(c_(col),(*u.shape,3))*(1-.3*np.exp(-np.minimum.reduce([u,1-u,v,1-v])/.015))[...,None],u,v,3,.6));a=np.array([-.16,0,.62]);b=np.array([-.86,0,1.31]);d=b-a
        if palo_: soga([a-d*.9,b+d*.12],.032,MB(1,0,2),suave=0);ico(.05,3,LA(),b+d*.16)
    e=grupo_r(g,(x,y,z),(0,0,rot));e.scale=(esc,)*3
def pol(P): return [[float(a),float(b)] for a,b in P]
def cuad(x,y,r=.3): return [[x-r,y-r],[x+r,y-r],[x+r,y+r],[x-r,y+r],[x-r,y-r]]
def casco2(nom,L,W,niv,cal=0,pint=None,portas=0,esc_=1.0,bal=0,s=1.,far=1,lados=(-1,1),dx=0,extra=None,mascaron=1,bor=.55,cen=0):
    """niv: [(u0,u1,z)] de popa a proa; extra(R,h) aparejo"""
    def f(R):
        P0=contorno(L,W,'nave');h0=ancho(L,W,'nave');X=lambda u:(u-.5)*L;zb=min(z for _,_,z in niv);LI=[];med=[i for i,q in enumerate(niv) if q[2]==zb][0]
        for i,(a,b,z) in enumerate(niv):
            xa,xb=X(a),X(b);ins=(z-zb)*.17;h=lambda x:h0(x);xa_=xa if a>0 else xa-1;xb_=xb if b<1 else xb+1;T=region(P0,xa_,xb_,h)
            for Q in T: borda2(R,Q,z,z+bor*(1 if z==zb else .82),ins,cal,portas=portas if z==zb else 0,pint=pint)
            I=[Q-normales(Q,False)*(ins+.04) for Q in T];D=np.concatenate(I) if len(I)>1 else I[0];cubierta(R,D,z,cal)
            if i!=med: # frente de la cubierta alta con baranda y escaleras
                popa=i<med;xf=xb if popa else xa;d=1 if popa else -1;zl=niv[i+1][2] if popa else niv[i-1][2];hh=h0(xf)-ins;insl=(zl-zb)*.17;box('fr',.10,2*hh,z-zl,(xf,0,(z+zl)/2-.02),MB(3,1,1),(0,0,0),.012);box('nz',.16,2*hh-.02,.05,(xf+d*.0,0,z+.012),MB(2,1,3),(0,0,0),.012);w=esc_
                if cen and len(lados)==1: ys=[0.]
                else: ys=[q*(min(h0(xf+d*.9)-insl-.16,hh-.07)-w/2) for q in lados]
                for y in ys: escala(R,xf,y,w,zl,z,d,(-1,1) if len(ys)==1 and cen else ((-1,) if y>0 else (1,)))
                hu=[(-hh+.05,)*2]+sorted((y-w/2,y+w/2) for y in ys)+[(hh-.05,)*2]
                for (a0,a1),(b0,b1) in zip(hu,hu[1:]): baranda(R,xf,a1+.05,b0-.05,z);LI.append([[xf,a1],[xf,b0]]) if b0-a1>.12 else 0
        xs=-L/2;hs=h0(xs);zt=niv[0][2];box('co',.12,2*hs-.1,.30,(xs-.03,0,zt+.55),MB(2,1,3,pint and None),(0,0,0),.03);box('rm',.62*s,.13,.6,(xs-.62*s,0,.1),MB(3,0,1),(0,0,0),.03);[box('hr',.66*s,.16,.05,(xs-.55*s,0,z),IRO(),(0,0,0),.01) for z in(.22,.40)]
        if bal: # balcon de popa
            b=.62;box('bp',b,2*hs-.5,.08,(xs-b/2-.12,0,zt-.55),MB(1,1,0),(0,0,0),.012);[box('bt',.10,2*hs-.52,.02,(xs-.2-i*.125,0,zt-.505),MB(i,1,0),(0,0,0),.006) for i in range(5)];baranda(R,xs-b-.10,-hs+.28,hs-.28,zt-.5,.34);[box('bl',b,.09,.30,(xs-b/2-.12,q*(hs-.27),zt-.36),MB(2,0,3,'ocre'),(0,0,0),.02) for q in(-1,1)]
            for y in np.linspace(-hs+.35,hs-.35,7): ico(1,4,LA(),(xs-.13,y,zt+.70),None,(.05,.10,.05))
        for y in((0,) if far==1 else (-hs*.72,0,hs*.72) if far else ()): farola(xs-.20,y,zt+.62,1.15 if y==0 else .9)
        zp=niv[-1][2];proa(R,L,W,min(zp,.45),cal,s) if mascaron else box('ta',1.2,.13,.36,(L/2+.25,0,.35),MB(5,0,1),(0,-.12,0),.04);bau(R,L/2-1.9*s,L/2+4.0*s,zp+.55,zp+1.15,.17*s)
        for q in(-1,1): # cabillas, cornamusas y argollas
            for u in((niv[med][0]+niv[med][1])/2,): x=X(u);W>4 and cabilla(R,x+.0,q*(h0(x)-.20),zb+.44,q,5)
            for u,zz in((niv[0][1]*.55,niv[0][2]),(niv[-1][0]+.06,niv[-1][2])): x=X(u);cornam(x,q*(h0(x)-(zz-zb)*.17-.45),zz+.02,0)
        ob=extra(R,X,h0) if extra else []
        P=contorno(L,W,'nave');F=P[::3];GEO[nom]=dict(borde=[pol(np.r_[F,F[:1]])]+[l for l in LI]+[cuad(x,0,r) for x,r in ob or []],piso=pol(F),dx=dx)
    return lambda R:grupo(lambda:f(R),(dx,0,0))

# ---- aparejos ----
def ap_galeon(modo):
    def g(R,X,h):
        P=[(X(.165),1.0,5.2,.17),(X(.47),.3,7.4,.24),(X(.845),.95,6.4,.21)]
        for (x,z,H,r),zc,c in zip(P,(0,4.2,3.9),(0,.78,.66)): palo(R,x,z,H,r,c,zc)
        (xm,_,_,_),(xg,_,Hg,_),(xt,_,Ht,_)=P
        obenques(R,xm,h(xm)-.15,4.2,1.7,3);obenques(R,xg,h(xg),4.2,.8,6);obenques(R,xt,h(xt)-.1,3.9,1.4,5)
        estay([(xg,0,Hg-.3),(xt+.1,0,4.2)]);estay([(xt,0,Ht-.3),(X(1)+3.6,0,2.0)]);estay([(xt,0,4.0),(X(1)+1.6,0,1.8)]);estay([(xm,0,4.6),(xg,0,4.4)])
        if modo=='palos':
            verga(R,xg+.30,3.5,6.6,.095);recogida(R,xg+.30,3.5,5.7,3,r0=.13);verga(R,xg+.24,5.7,4.6,.075);recogida(R,xg+.24,5.7,3.9,4);verga(R,xt+.27,3.3,5.4,.085);recogida(R,xt+.27,3.3,4.7,5,r0=.12);verga(R,xt+.22,5.2,3.8,.07);recogida(R,xt+.22,5.2,3.2,6)
            verga(R,xm+.22,3.6,4.4,.07);recogida(R,xm+.22,3.6,3.7,7)
        else:
            plena(R,xg+.30,4.4,'vela2',5.6,1.06,seed=3);plena(R,xg+.26,6.7,'vela3',4.2,.95,seed=4);plena(R,xt+.28,4.2,'vela3',4.2,1.12,seed=5);plena(R,xt+.24,6.0,'vela1',3.8,.84,seed=6);plena(R,xm+.22,4.6,'vela1',3.8,.95,seed=7)
            o=pano('foque',lona(W=3.8,pan=.45,riz=()),esc=1.15);o.location=(X(1)+1.35,.02,1.1)
        ondea(xg+.05,0,Hg-.2,'gal',1.1,palo_=0);ondea(X(0)-.05,0,2.3,'ban1',1.25,-PI/2-.25)
        return [(xm,.28),(xg,.34),(xt,.3)]
    return g
def ap_carab(modo):
    def g(R,X,h):
        P=[(X(.15),.95,4.2,.13),(X(.47),.3,6.2,.19),(X(.84),.9,5.0,.16)]
        for (x,z,H,r),zc,c in zip(P,(0,3.7,0),(0,.62,0)): palo(R,x,z,H,r,c,zc)
        (xm,_,_,_),(xg,_,Hg,_),(xt,_,Ht,_)=P
        obenques(R,xg,h(xg),3.7,.8,5,.24,.26);obenques(R,xt,h(xt)-.1,3.8,1.3,4,.22,.26);obenques(R,xm,h(xm)-.12,3.4,1.4,3,.22,.24)
        estay([(xg,0,Hg-.3),(xt+.1,0,3.8)]);estay([(xt,0,Ht-.2),(X(1)+2.6,0,1.9)]);estay([(xm,0,3.8),(xg,0,3.8)])
        if modo=='palos':
            verga(R,xg+.25,3.2,4.9,.085);recogida(R,xg+.25,3.2,4.2,13,r0=.12);verga(R,xg+.2,4.9,3.4,.065);recogida(R,xg+.2,4.9,2.8,14,r0=.085);verga(R,xt+.22,3.4,3.7,.07);recogida(R,xt+.22,3.4,3.1,15);verga(R,xm+.18,3.0,3.0,.06);recogida(R,xm+.18,3.0,2.5,16,r0=.085)
        else:
            plena(R,xg+.25,4.0,'vela3',4.2,1.,seed=13);plena(R,xg+.2,5.7,'vela3',4.2,.70,seed=14);plena(R,xt+.22,3.9,'vela1',3.8,.86,seed=15);plena(R,xm+.18,3.6,'vela4',4.2,.62,seed=16);o=pano('foque',lona(W=3.8,pan=.45,riz=()),esc=.9);o.location=(X(1)+.95,.02,1.0)
        ondea(xg+.05,0,Hg-.2,'gal',.9,palo_=0,col='6b5126');ondea(X(0)-.05,0,1.5,'ban2',1.0,-PI/2-.25)
        return [(xm,.24),(xg,.3),(xt,.27)]
    return g
def ap_velero(modo):
    def g(R,X,h):
        xg=X(.60);palo(R,xg,.3,5.0,.15);obenques(R,xg,h(xg),3.9,.8,4,.22,.22);estay([(xg,0,4.8),(X(1)+1.9,0,1.3)]);estay([(xg,0,4.8),(X(0)+.1,0,.9)])
        L=xg-X(0)-.55
        if modo=='palos': cyl(.075,L,MB(1,0,2),(xg-L/2-.1,.0,1.5),(0,PI/2,0),seg=20);e=grupo_r(lambda:recogida(R,0,0,L-.5,23,r0=.11),(xg-L/2-.1,0,1.5),(0,0,PI/2));[cyl(.03,.8,MB(4,2,3),(X(0)+.55,q*.25,.9),(q*.5,0,0),seg=10) for q in(-1,1)]
        else:
            e=grupo_r(lambda:(pano('foque',lona(W=4,pan=.5,riz=(.2,.33)),esc=1.18),cyl(.07,4.4,MB(1,0,2),(-.1,-.72,1.0),(0,PI/2,.20),seg=20)),(xg-2.05,0,.6),(0,0,PI));e.scale=(1,-1,1);o=pano('foque',lona(W=3.8,pan=.45,riz=()),esc=.98);o.location=(xg+1.95,.02,.5)
        ondea(xg,0,4.7,'gal',.7,palo_=0);return [(xg,.26)]
    return g
# ---- barcos abiertos ----
def abierto2(nom,L,W,t,cal=0,cua=.42,al=.5,bancos=(),dx=0,extra=None):
    def f(R):
        P=contorno(L,W,t);zf=.10;ins=min(.30,W*.17);n=4
        for i in range(n): a,b=-ins*i/n,-ins*(i+1)/n;z=al-(al-zf)*i/n;zz=al-(al-zf)*(i+1)/n;barrido(P,[(a,z),(b-.012,zz+.012),(b-.012,zz-.02)],MB(i*2+1,0,cal))
        I=P+normales(P,True)*-ins;cubierta(R,P+normales(P,True)*-ins*.62,zf-.012,cal,.15);costado(R,P,al,.02,cal,None,.20,True)
        barrido(P,[(-.075,al-.01),(-.08,al+.03),(-.055,al+.045),(.05,al+.045),(.07,al+.03),(.07,al-.01)],MB(6,0,3))
        h=ancho(L,W,t);x=-L/2+cua*.8;box('qi',L-1.0*ins-.5,.13,.045,(0,0,zf+.04),MB(3,0,3),(0,0,0),.012)
        while x<L/2-cua*.6:
            w=h(x)
            if w>ins*1.25:
                yi=w-ins;box('c',.075,2*yi,.05,(x,0,zf+.05),MB(4,1,3),(0,0,0),.012);H=al-zf;g=math.atan2(H,ins)
                for s in(-1,1): box('c',.075,math.hypot(H,ins)-.02,.045,(x,s*(yi+w)/2,(al+zf)/2+.03),MB(4,1,3),(s*g,0,0),.012);clavo(x,s*yi*.8,zf+.08);clavo(x,s*yi*.4,zf+.08)
            x+=cua
        for x in bancos: w=h(x)-.09;[box('ba',.14,2*w,.05,(x+q*.075,0,al-.10),MB(int(R.integers(7)),1,0),(0,0,0),.012) for q in(-1,1)];[box('es',.12,.05,.2,(x,q*(w-.03),al-.16),MB(4,2,3),(0,0,0),.012) for q in(-1,1)]
        for e in((1,-1) if t=='doble' else (1,)): box('q',.30,.13,.34,(e*(L/2+.03),0,al-.02),MB(4,0,3),(0,0,0),.04)
        if t!='doble': w=h(-L/2);box('ep',.11,2*w-.02,.14,(-L/2+.02,0,al+.0),MB(3,1,3),(0,0,0),.02);box('rm',.42,.09,.4,(-L/2-.24,0,.2),MB(3,0,1),(0,0,0),.02)
        else: pass
        if L<7: aro(L/2-.32,0,al+.04,.07,.014,IRO(),(0,0,0))
        ob=extra(R,h) if extra else []
        F=P[::4];GEO[nom]=dict(borde=[pol(np.r_[F,F[:1]])]+[cuad(x,0,r) for x,r in ob or []],piso=pol(F),dx=dx)
    return lambda R:grupo(lambda:f(R),(dx,0,0))
def rodela(x,y,z,c1,c2,k,g,modo=0,esc=1.):
    """escudo de tablas pintadas, gastado, con umbo de hierro"""
    def f():
        n=170;gr=np.linspace(-.34,.34,n);X,Y=np.meshgrid(gr,gr);r=np.hypot(X,Y);t=np.arctan2(Y,X)+.3;a,b=nz(X.shape,(2,22),k),nz(X.shape,(4,4),k+9);q=((t/(PI/4)).astype(int)+(t<0))%2==0 if modo==0 else (np.abs(X)<.09)|(np.abs(Y)<.09) if modo==1 else X>0 if modo==2 else r<.2
        C=np.where(q[...,None],c_(c1),c_(c2))*(1+.16*a+.12*b)[...,None];ma=lerp(c_('4a3826'),c_('8a6f4e'),(.5+.2*a).clip(0,1));C=np.where(((b+.5*a>1.55)|(np.exp(-((r-.30)/.015)**2)*(1+b)>1.5))[...,None],ma,C);C=np.where((np.abs((Y/.095)%1-.5)>.455)[...,None],C*.4,C);grid(X,Y,.05-.22*r**2,C.clip(0,1),mt('esc2',lambda:colmat(.72,.35,40,.3)),r<.325)
        aro(0,0,.026,.328,.020,mt('cu2',lambda:colmat2('4a3524')));[ico(.011,2,IRO(),(.328*math.cos(a),.328*math.sin(a),.046)) for a in np.arange(14)*TA/14];cyl(.115,.012,IRO(),(0,0,.052),seg=28);ico(.085,4,IRO(),(0,0,.055),None,(1,1,.75));[ico(.010,2,IRO(),(.10*math.cos(a),.10*math.sin(a),.062)) for a in np.arange(5)*TA/5]
    e=grupo_r(f,(x,y,z),g);e.scale=(esc,)*3
ESC=[('6a211a','a8926a'),('a8926a','2e4250'),('2b2a28','8f6a2c'),('3f4a2c','a8926a'),('7a5a24','4a1814')]
def remo2(x,y,z,s,l=3.0):
    def f(): cyl(.036,l,MB(1,0,2),(l/2-.7,0,0),(0,PI/2,0),r2=.030,seg=14);ico(1,4,MB(2,0,2),(l-.55,0,0),lambda v:(abs(v.x)**3+abs(v.y)**3+abs(v.z)**3)**(-1/3),(.42,.085,.018))
    grupo_r(f,(x,y,z),(0,.10,s*PI/2-s*.22))
def dragon2(x,z,s=1,esc=1.,d=1):
    """cabeza tallada de dragon mirando a proa"""
    def f():
        m=MB(1,0,3);m2=MB(5,0,0);P=[(-1.1,.0),(-.8,.16),(-.5,.40),(-.22,.60),(.0,.68)];p=np.array(P);u=np.linspace(0,1,44);px,pz=(np.interp(u,np.linspace(0,1,5),p[:,i]) for i in(0,1));ph,a=np.meshgrid(u,np.linspace(0,TA,40),indexing='ij');rr=(.135-.045*ph**.7);es=np.abs(np.sin(ph*52+np.where(np.sin(a*7)>0,0,PI/2)))*np.abs(np.sin(a*7))**.5;rr=rr*(1+.07*es);C=lerp(c_('1c120b'),c_('6a4d33'),(.30+.10*nz(ph.shape,(1.2,3),3)+.55*es).clip(0,1));grid(np.interp(ph,u,px)-.35*rr*np.sin(a),rr*np.cos(a),np.interp(ph,u,pz)+rr*np.sin(a),C,mt('tall',lambda:colmat(.6,.4,30,.35)))
        for i in range(9): q=i/8;cyl(.050-.018*q,.20,m2,(np.interp(q,u,px)-.05,0,np.interp(q,u,pz)+.17),(0,-.9,0),r2=.004,seg=8)
        ta=lambda v:1+.05*math.sin(v.x*16)*max(0,v.z)
        ico(1,5,m,(.10,0,.74),ta,(.23,.165,.14));ico(1,5,m,(.40,0,.70),ta,(.24,.098,.082));ico(1,4,m,(.58,0,.715),None,(.075,.09,.07));ico(1,4,MB(4,0,3),(.38,0,.60),None,(.22,.085,.04),(0,.16,0));ico(1,3,mt('len',lambda:colmat2('4a1512')),(.62,0,.63),None,(.13,.03,.012),(0,.1,0))
        for q in(-1,1):
            soga([(.02,q*.11,.84),(-.12,q*.19,.90),(-.30,q*.22,.90),(-.46,q*.17,.86)],.030,m2,lados=10);ico(1,3,m,(.20,q*.125,.82),None,(.10,.045,.035),(0,0,-q*.25));ico(.032,3,LA(),(.235,q*.128,.795));ico(.014,2,NEG(),(.252,q*.142,.805));ico(.017,2,NEG(),(.625,q*.042,.755));soga([(.60,q*.09,.70),(.50,q*.17,.68),(.36,q*.20,.67)],.012,m2,lados=8);ico(1,3,m,(.0,q*.18,.76),None,(.10,.03,.05),(0,0,-q*.6))
            for j in range(5): cyl(.013,.055,hueso(),(.36+.05*j,q*.082,.645),(PI,0,0),r2=.002,seg=6)
        [aro(np.interp(q,u,px),0,np.interp(q,u,pz),.165-.03*q,.016,LA(),(0,PI/2-.5,0)) for q in(.06,.14)]
    e=grupo_r(f,(x,0,z),(0,0,0 if d>0 else PI));e.scale=(esc,)*3
def ap_drak(modo):
    def g(R,h):
        L=11.2;dragon2(L/2+.75,.42,esc=.95);P=[(-L/2-.0,0,.5),(-L/2-.35,0,.95),(-L/2-.45,0,1.5),(-L/2-.2,0,1.85),(-L/2+.05,0,1.75),(-L/2+.0,0,1.55)];soga(P,.09,MB(1,0,3),lados=14)
        if modo:
            for i,x in enumerate(np.arange(-3.6,3.7,.72)):
                for s in(-1,1): a,b=ESC[(i+(s>0)*2)%5];rodela(x,s*(h(x)+.20),.47,a,b,i*3+(s>0),(s*-1.02,0,.2*i),i%4,.98);
                if i%1==0:
                    for s in(-1,1): remo2(x+.36,s*(h(x)-.05),.56,s)
            palo(R,.2,.12,4.6,.14);box('cr',1.5,.5,.16,(.2,0,.17),MB(2,0,3),(0,0,0),.05)
            for s in(-1,1): [estay([(xx,s*h(xx),.55),(.2,s*.08,4.2)]) for xx in(-1.7,-1.1,1.4)]
            estay([(L/2-.2,0,.7),(.2,0,4.4)]);estay([(-L/2+.3,0,.7),(.2,0,4.4)])
            if modo=='vela': plena(R,.42,3.8,'vela3',4.2,1.0,seed=33,ray='5a1d16')
            else: e=grupo_r(lambda:(verga(R,0,0,4.6),recogida(R,0,0,4.1,31,'a8926a',.11)),(.40,0,3.2),(0,0,.0))
            return [(.2,.24)]
        dragon_=0
    return g
def naufragio2(proa):
    """medio barco partido: tablas astilladas, cuadernas rotas y borda quebrada"""
    L,W=11.,4.3;d=1 if proa else -1
    def f(R):
        P=contorno(L,W,'nave');h=ancho(L,W,'nave');des=-2.75*d;lim=lambda y:(.15+.55*math.sin(y*2.3+1)+.35*math.sin(y*5.1))*d-.1;I=P+normales(P,True)*-.05
        def fin(x,y,a,ax,k,cal,z,w=.18): # punta astillada
            for i in range(4): q=(i-1.5)*w/4;l=R.uniform(.08,.34);cyl(.026,l,MB(k,ax,cal),(x+a*l/2 if ax==0 else x+q,y+q if ax==0 else y+a*l/2,z),(0,a*PI/2,0) if ax==0 else (-a*PI/2,0,0),r2=.003,seg=5)
        n=22;aa=(W-.16)/n
        for j in range(n):
            y=-W/2+.08+(j+.5)*aa;q=cruza_y(I,y)
            if q is None: continue
            c=lim(y)+R.uniform(-.4,.4);xa,xb=(max(q[0],c),q[1]) if proa else (q[0],min(q[1],c))
            if xb-xa<.1: continue
            roto=xa if proa else xb;x=xa-R.uniform(0,1.);ng=R.uniform(.10,.45);na,nb=(xa+ng,xb) if proa else (xa,xb-ng);nb-na>.1 and box('ng',nb-na,aa+.02,.01,((na+nb)/2+des,y,.02),NEG(),(0,0,0),.001)
            while x<xb:
                l=R.uniform(1.4,3.);p,r=max(x,xa),min(x+l,xb);x+=l;k=int(R.integers(7))
                if r-p<.08 or(R.random()<.13 and abs((p+r)/2)<3.6): continue
                hu=R.random()<.10;box('t',r-p-.012,aa-.016,.05,((p+r)/2+des,y,.3+R.uniform(-.004,.004)),MB(k,0,0),(R.normal(0,.05) if hu else 0,R.normal(0,.03) if hu else 0,R.normal(0,.02) if hu else 0),.008,.003,R);[clavo(e+des,y+s*.05,.325) for e in(p+.06,r-.06) for s in(-1,1)]
                if abs((p if proa else r)-roto)<.01: fin(roto+des,y,-d,0,k,0,.3,aa)
        for x in np.arange(.45,L/2-.5,.60) if proa else -np.arange(.45,L/2-.3,.60):
            w=h(x)-.12
            for s in(-1,1): q=w*R.uniform(.72,.98) if x*d>1.2 else w*R.uniform(.25,.6);y1=w;y0=w-q;box('c',.13,q,.13,(x+des,s*(y0+y1)/2,.17),MB(4,1,1),(0,0,R.normal(0,.03)),.02,.008,R);fin(x+des,s*y0,-s,1,4,1,.19,.12)
        a1,a2=.75,-.05;Q=region(P,-L/2-1 if not proa else -.05,L/2+1 if proa else .05,h)[0];Q=np.array([p for p in Q if p[0]*d>=(a1 if p[1]<0 else a2)]);Q=Q+np.array([des,0]);borda2(R,Q,.3,.80,0,0)
        for e in(Q[0],Q[-1]): s=math.copysign(1,e[1]);[fin(e[0],e[1]-s*a,-d,0,2,3,z_,.1) for a,z_ in((0,.80),(.05,.6),(-.08,.6),(-.14,.45),(-.20,.35))]
        if not proa: hs=h(-L/2);box('co',.13,2*hs,.32,(-L/2+des-.02,0,.70),MB(2,1,3),(0,0,0),.03);box('rm',.6,.12,.5,(-L/2+des-.4,.1,.15),MB(3,0,1),(0,0,.35),.03)
        else: bau(R,L/2+des-1.2,L/2+des+.75,.95,1.15,.14)
        for i in range(12):
            x,y,a=R.uniform(-1.5,1.1)*1.+des,R.uniform(-1.6,1.6),R.normal(0,.6);l=R.uniform(.5,1.3);box('q',l,R.uniform(.12,.2),.045,(x,y,.38+i*.012),MB(i,0,(0,1,3)[i%3]),(R.normal(0,.07),R.normal(0,.05),a),.008,.004,R)
        x=1.4*d+des;[soga([(x,.4,.35),(x+.4,.9,.34),(x+.1,1.3,.34),(x-.7,1.1,.34),(x-1.6*d,1.4,.2)],.03,CABO())]
    return f
G=[(0,.15,1.70),(.15,.34,1.0),(.34,.79,.3),(.79,1,.95)];C3=[(0,.31,.95),(.31,.79,.3),(.79,1,.9)];V2=[(0,.24,.72),(.24,1,.3)]
gal=lambda n,e=None:casco2(n,19,6.6,G,0,'ocre',1.75,1.0,1,1.,3,dx=-1.2,extra=e)
car=lambda n,e=None:casco2(n,13.2,4.8,C3,0,'verde',1.6,.92,0,.72,1,dx=-.75,extra=e)
vel=lambda n,e=None:casco2(n,8.4,3.0,V2,0,'azul',0,.85,0,.50,0,(1,),dx=-.5,extra=e,mascaron=0,bor=.42)
dra=lambda n,m=None:abierto2(n,11.2,2.7,'doble',0,.62,.55,tuple(np.arange(-3.24,3.4,.72)) if m else (),0 ,extra=ap_drak(m))
S1=[('barco_galeon',25.6,8.2,gal('barco_galeon'))];S2=[('barco_galeon_palos',25.6,8.6,gal('barco_galeon_palos',ap_galeon('palos')))];S3=[('barco_galeon_velas',26.4,8.8,gal('barco_galeon_velas',ap_galeon('velas')))]
S4=[('barco_carabela',18.2,6.,car('barco_carabela')),('barco_carabela_palos',18.2,6.4,car('barco_carabela_palos',ap_carab('palos'))),('barco_carabela_velas',18.8,6.8,car('barco_carabela_velas',ap_carab('velas')))]
S5=[('barco_velero',12.,4.0,vel('barco_velero')),('barco_velero_palos',12.,4.4,vel('barco_velero_palos',ap_velero('palos'))),('barco_velero_velas',12.4,4.6,vel('barco_velero_velas',ap_velero('velas'))),('barco_drakkar',14.4,3.5,dra('barco_drakkar')),('barco_drakkar_remos',14.4,9.,dra('barco_drakkar_remos','remos')),('barco_drakkar_velas',14.4,9.,dra('barco_drakkar_velas','vela'))]
S6=[('barco_canoa',4.0,1.4,abierto2('barco_canoa',3.3,.9,'doble',0,.6,.38,(-.7,.7))),('barco_bote',4.4,2.2,abierto2('barco_bote',3.5,1.55,'bote',0,.40,.5,(-.95,0,.85))),('barco_barca',7.2,3.2,abierto2('barco_barca',6.1,2.5,'bote',0,.5,.6,(-1.9,-.4,1.2))),('barco_balsa',2.6,2.5,B0.balsa(8,2.2)),('barco_balsa_grande',4.4,3.9,B0.balsa(13,4)),('barco_naufragio_proa',8.6,5.2,naufragio2(1)),('barco_naufragio_popa',8.6,5.2,naufragio2(0))]
HOJ=dict(S1=(S1,26),S2=(S2,26),S3=(S3,27),S4=(S4,19),S5=(S5,29),S6=(S6,17))
if __name__=='__main__':
    q,spp,ppu=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]);so=set(sys.argv[4:]);l,an=HOJ[q];l=[x for x in l if not so or x[0].replace('barco_','') in so];hoja(l,spp,ppu,an,.4,sum(map(ord,q)))
    p='out/cascos.json';J=json.load(open(p)) if os.path.exists(p) else {};J.update(GEO);json.dump(J,open(p,'w'))
