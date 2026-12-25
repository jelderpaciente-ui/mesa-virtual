from mina import *
# Astillero: cascos vacios, castillos, mastiles y velas, cosas de cubierta y de puerto. 1 unidad = 1 casilla. La proa mira a +x
def MB(k=0,ax=0,cal=0):
    """madera de barco: el tono depende solo de k, asi un tablon partido entre dos tramos no cambia de color"""
    def f():
        a,b,c=[('3f2a19','76532f','a98050'),('2a1b12','573a24','80593a')][cal];t=(.80,1.0,.90,1.14,.72,1.06,.95)[k%7];m=M('mb');s=[8.]*3;s[ax]=.8;v=m.coord(s)
        q=m.n('ShaderNodeVectorMath');q.operation='ADD';q.inputs[1].default_value=(k*3.7,k*1.9,k*5.3);m.l(v,q.inputs[0]);v=q.outputs[0]
        f1=m.noise(v,2.0,10,.65,.5);g=m.noise(v,8,6,.7);tn=lambda h:tuple(min(1,x*t) for x in S(h));col=m.ramp(f1,[(.28,tn(a)),(.5,tn(b)),(.74,tn(c))]);col=m.mix(.5,col,m.ramp(g,[(.33,(.3,.3,.3)),(.6,(1,1,1))]),'MULTIPLY')
        w=m.noise(m.coord((1,1,1)),1.3,5,.6);col=m.mix(m.ramp(w,[(.45,(0,0,0)),(.75,(.35,.35,.35))]),col,'8d8371');m.base(col,.8).bump(g,.5,.02);return m.m
    return mt('mb%d%d%d'%(k%7,ax,cal),f)
def clavo(x,y,z):
    def f():
        a=np.arange(8)*TA/8;v=[(.017*math.cos(t),.017*math.sin(t),q) for q in(-.01,.01) for t in a];me=bpy.data.meshes.new('cl');me.from_pydata(v,[],[tuple(range(8,16))]+[(i,(i+1)%8,8+(i+1)%8,8+i) for i in range(8)]);me.materials.append(NE());return me
    o=bpy.data.objects.new('cl',mt('clm',f));bpy.context.scene.collection.objects.link(o);o.location=(x,y,z)
BREA=lambda:mt('brea',lambda:colmat2('120d09'));LAT=lambda:mt('lat',lambda:metal('a8812f',.32,.95));IR=lambda:mt('ir',lambda:metal('26262a',.5))
# ---- lineas del casco ----
def forma_n(t):
    """media manga (0..1) segun u: 0 popa, 1 proa"""
    if t=='nave': return lambda u:np.where(u<.34,.70+.30*np.sin(np.clip(u/.34,0,1)*PI/2),np.where(u<.60,1,(1-(np.clip((u-.60)/.40,0,1))**2.15)**.72))
    if t=='bote': return lambda u:np.where(u<.40,.66+.34*np.sin(np.clip(u/.40,0,1)*PI/2),(1-(np.clip((u-.40)/.60,0,1))**2.2)**.78)
    if t=='doble': return lambda u:(1-np.abs(2*np.clip(u,0,1)-1)**2.5)**.80
def linea(L,W,t,n=150):
    """contorno cerrado, antihorario desde la popa por estribor (y<0)"""
    u=1-(1-np.linspace(0,1,n)**1.0)**1.0;u=.5-.5*np.cos(PI*np.linspace(0,1,n)) if t!='nave' else np.r_[np.linspace(0,.9,n-60),1-.1*(1-np.linspace(0,1,61)[1:])**2.2];h=forma_n(t)(u)*W/2;x=(u-.5)*L
    return np.r_[np.c_[x,-h],np.c_[x[::-1],h[::-1]][1:]]
def normales(P,ce):
    P=np.asarray(P,float);d=(np.roll(P,-1,0)-np.roll(P,1,0)) if ce else np.gradient(P,axis=0);d/=np.maximum(np.linalg.norm(d,axis=1,keepdims=True),1e-9);return np.c_[d[:,1],-d[:,0]] # hacia afuera si va antihorario
def barrido(P,perf,mat,ce=True,vel=1):
    """perfil [(hacia afuera,z)] a lo largo de una linea"""
    P=np.asarray(P,float)
    if ce and np.hypot(*(P[0]-P[-1]))<1e-6: P=P[:-1]
    N=normales(P,ce);n,k=len(P),len(perf);v=[(*(P[i]+N[i]*a),z) for i in range(n) for a,z in perf];f=[(i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+j+1,i*k+j+1) for i in range(n if ce else n-1) for j in range(k-1)]
    me=bpy.data.meshes.new('b');me.from_pydata(v,[],f);me.update();import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free();return link(me,mat)
def en_linea(P,paso,ce=True):
    P=np.asarray(P,float);Q=np.r_[P,P[:1]] if ce else P;s=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];n=max(1,round(s[-1]/paso));u=(np.arange(n)+.5)*s[-1]/n;x,y=np.interp(u,s,Q[:,0]),np.interp(u,s,Q[:,1]);e=1e-3*s[-1];dx=np.interp(u+e,s,Q[:,0])-np.interp(u-e,s,Q[:,0]);dy=np.interp(u+e,s,Q[:,1])-np.interp(u-e,s,Q[:,1]);return list(zip(x,y,np.arctan2(dy,dx)))
def entablado(R,dentro,x0,x1,y0,y1,z=.3,a=.2,cal=0,falta=0):
    """tablones a lo largo de x; dentro(y)->(xa,xb) o None"""
    n=max(1,round((y1-y0)/a));a=(y1-y0)/n
    for j in range(n):
        y=y0+(j+.5)*a;q=dentro(y)
        if q is None: continue
        xa,xb=q;x=xa-R.uniform(0,1.2)
        while x<xb:
            l=R.uniform(1.3,2.6);p,r=max(x,xa),min(x+l,xb)
            if r-p>.05 and R.random()>=falta: box('t',r-p-.012,a-.014,.05,((p+r)/2,y,z+R.uniform(-.003,.003)),MB(int(R.integers(7)),0,cal),(0,0,0),.006,.0015,R);[clavo(e,y+s*a*.25,z+.025) for e in(p+.05,r-.05) for s in(-1,1) if r-p>.3]
            x+=l
def cruza_y(P,y):
    x=[]
    for (ax,ay),(bx,by) in zip(P,np.roll(P,-1,0)):
        if (ay>y)!=(by>y): x.append(ax+(bx-ax)*(y-ay)/(by-ay))
    return (min(x),max(x)) if len(x)>1 else None
def relleno(P,z,mat): me=bpy.data.meshes.new('f');me.from_pydata([(x,y,z) for x,y in P],[],[tuple(range(len(P)))]);me.update();return link(me,mat)
def borda(R,P,ce,cal,al=.62,zc=.3,g=1.,fuera=1,post=.62):
    """borda con tapa, puntales por dentro y tracas del casco por fuera"""
    if fuera:
        for i in range(4): a,b=i*.055*g,(i+1)*.055*g+.012;z=al-.07-i*.13;barrido(P,[(a,z),(b,z-.03),(b,z-.16),(a,z-.16)],MB(3+i*2,0,1),ce)
        barrido(P,[(.05*g,al-.08),(.10*g,al-.09),(.10*g,al-.14),(.05*g,al-.14)],MB(4,0,1),ce)
    barrido(P,[(-.04,zc),(-.04,al),(.04,al),(.04,zc)],MB(2,0,cal),ce);barrido(P,[(-.085*g,al),(-.085*g,al+.035),(-.06*g,al+.05),(.06*g,al+.05),(.085*g,al+.035),(.085*g,al)],MB(1,0,cal),ce)
    barrido(P,[(-.19*g,zc+.03),(-.19*g,zc+.06),(-.03,zc+.075)],MB(5,0,cal),ce)
    for x,y,t in en_linea(P,post,ce): c,s=math.sin(t),-math.cos(t);box('p',.075,.07,al-zc,(x-c*.09*g,y-s*.09*g,(al+zc)/2),MB(4,0,cal),(0,0,t),.008)
def nave(L,W,t='nave',cal=0,al=.62):
    def f(R):
        P=linea(L,W,t)[:-1];relleno(P,.24,BREA());dent=linea(L-.12,W-.12,t)[:-1];entablado(R,lambda y:cruza_y(dent,y),-L/2,L/2,-W/2+.08,W/2-.08,.3,.2,cal);borda(R,P,True,cal,al)
        x=L/2;box('r',.34,.12,.30,(x+.06,0,al-.05),MB(4,0,1),(0,.0,0),.03);w=float(forma_n(t)(np.array(0.)))*W/2 if t!='doble' else 0
        if w: box('es',.10,2*w+.1,.16,(-L/2-.05,0,al-.02),MB(3,1,1),(0,0,0),.02)
    return f
def abierto_(L,W,t,cal=0,fondo=.62,cua=.42,al=.5):
    """bote abierto: fondo, costados inclinados y cuadernas a la vista"""
    def f(R):
        P=linea(L,W,t)[:-1];zf=.10;ins=min(.26,W*.17);barrido(P,[(0,al),(-ins*.42,al-.13),(-ins*.44,al-.135),(-ins*.78,al-.27),(-ins*.80,al-.275),(-ins,zf)],MB(1,0,cal));I=P+normales(P,True)*-ins*.92;relleno(I,zf-.03,BREA());entablado(R,lambda y:cruza_y(I,y),-L/2,L/2,I[:,1].min()+.01,I[:,1].max()-.01,zf,.16,cal)
        for i in range(3): a,b=i*.05,(i+1)*.05+.01;z=al-.04-i*.12;barrido(P,[(a,z),(b,z-.03),(b,z-.15),(a,z-.15)],MB(3+i*2,0,1))
        barrido(P,[(-.055,al-.01),(-.055,al+.03),(-.035,al+.045),(.045,al+.045),(.06,al+.03),(.06,al-.01)],MB(6,0,cal))
        fn=forma_n(t);x=-L/2+cua*.8
        while x<L/2-cua*.6:
            w=float(fn(np.array(x/L+.5)))*W/2
            if w>ins*1.3:
                yi=w-ins*.95;box('c',.06,2*yi,.05,(x,0,zf+.05),MB(4,1,cal),(0,0,0),.01)
                for s in(-1,1): h=al-zf;g=math.atan2(h,ins*.9);box('c',.06,math.hypot(h,ins*.9),.045,(x,s*(yi+w-.03)/2,(al+zf)/2+.02),MB(4,1,cal),(s*g,0,0),.01)
            x+=cua
        box('q',.22,.10,.24,(L/2+.03,0,al-.04),MB(4,0,1),(0,0,0),.03)
        if t=='doble': box('q',.22,.10,.24,(-L/2-.03,0,al-.04),MB(4,0,1),(0,0,0),.03)
        else: w=float(fn(np.array(0.)))*W/2;box('es',.09,2*w+.06,.12,(-L/2-.02,0,al-.0),MB(3,1,cal),(0,0,0),.015)
    return f
def corta(P,x0,x1): return [p for p in P if x0<=p[0]<=x1]
def castillo(L,W,u0,u1,cal,popa,hueco=.95):
    """cubierta alta con la misma linea del casco, baranda al frente y paso para la escalera"""
    def f(R):
        P=linea(L,W,'nave')[:-1];xa,xb=(u0-.5)*L,(u1-.5)*L;cx=(xa+xb)/2;P=P-np.array([cx,0]);xa-=cx;xb-=cx;xf=xb if popa else xa;h=np.interp(xf,*zip(*sorted((p[0],abs(p[1])) for p in P if p[1]<=0)))
        C=[p for p in P if (p[0]<xb-1e-3 if popa else p[0]>xa+1e-3)];
        i=int(np.argmin([p[0] if not popa else -p[0] for p in C])) if 0 else 0;C=np.array(C)
        D=np.array([(xf,h)]+[tuple(p) for p in C[C[:,1]>0]]+[tuple(p) for p in C[C[:,1]<=0]]+[(xf,-h)]) if popa else np.array([(xf,-h)]+[tuple(p) for p in C]+[(xf,h)])
        z=1.0;relleno(D,z-.06,BREA());box('fr',.10,2*h,.30,(xf,0,z-.13),MB(3,1,1),(0,0,0),.015);Dc=D
        entablado(R,lambda y:cruza_y(Dc,y),xa,xb,-W/2+.05,W/2-.05,z,.2,cal);borda(R,D,False,cal,z+.32,z,1,1,.6)
        y0=-h+.12;lado=h-.12-hueco;ys=[(-h+.02,h-hueco-.1)];a,b=ys[0]
        for zz in(z+.32,): viga(R,xf,a,xf,b,.13,.06,zz,1)
        for y in np.arange(a+.12,b,.24): cyl(.035,.3,MB(3,2,cal),(xf,y,z+.16),seg=12)
        for y in(a+.02,b): box('po',.14,.14,.46,(xf,y,z+.23),MB(4,2,cal),(0,0,0),.02);ico(.075,3,LAT(),(xf,y,z+.49))
    return f
def naufragio(proa):
    L,W=11.,4.2
    def f(R):
        P=linea(L,W,'nave')[:-1];lim=lambda y:(-.1+.55*math.sin(y*2.3+1)+.35*math.sin(y*5.1));dn=linea(L-.12,W-.12,'nave')[:-1];des=-2.7 if proa else 2.7
        def d(y):
            q=cruza_y(dn,y)
            if q is None: return None
            a,b=q;c=lim(y)+R.uniform(-.35,.35);return ((max(a,c)+des,b+des) if proa else (a+des,min(b,c)+des)) if (b>c if proa else a<c) else None
        relleno([(p[0]+des,p[1]) for p in P if (p[0]>.6 if proa else p[0]<-.7)],.1,BREA());entablado(R,d,-9,9,-W/2+.08,W/2-.08,.3,.2,0,.17)
        for x in np.arange(-.8,L/2-.4,.62) if proa else np.arange(-L/2+.4,.9,.62):
            w=float(forma_n('nave')(np.array(x/L+.5)))*W/2-.08
            if R.random()<.86: box('c',.12,2*w*R.uniform(.86,1),.12,(x+des,R.uniform(-.1,.1),.18),MB(4,1,1),(0,0,R.normal(0,.02)),.02,.01,R)
        for s in(-1,1):
            Q=np.array([p for p in P if p[1]*s>0 and ((p[0]>(.1 if s>0 else .9)) if proa else (p[0]<(-.2 if s>0 else .7)))]);Q=Q[np.argsort(Q[:,0])];Q=Q+np.array([des,0]);Q=Q if s<0 else Q[::-1];borda(R,Q,False,0,.6)
        if not proa: w=float(forma_n('nave')(np.array(0.)))*W/2;box('es',.12,2*w+.1,.3,(-L/2+des,0,.5),MB(3,1,1),(0,0,0),.02)
        for i in range(9): x,y=R.uniform(-1.2,1.0)+(des*.95 if 0 else des)+(.0),R.uniform(-1.7,1.7);viga(R,x-.4,y,x+.4,y+R.normal(0,.3),.16,.045,.42+i*.01,i%2,i%3==0)
    return f
def balsa(n,L):
    def f(R):
        a=.27
        for i in range(n): y=(i-(n-1)/2)*a;l=L+R.uniform(-.22,.12);x=R.uniform(-.06,.06);cyl(.135*R.uniform(.9,1.05),l,mt('tr%d'%(i%3),lambda:wood(*[('3a2a1a','6b4f33','94744d'),('43301e','785a3a','a28258'),('33251a','5f4831','86694a')][len(C_)%3],0,1.6)),(x,y,.14),(0,PI/2,R.normal(0,.008)),seg=20);[cyl(.125,.012,CORTE(),(x+s*l/2,y,.14),(0,PI/2,0),seg=20) for s in(-1,1)]
        for x in(-L/2+.4,0,L/2-.4) if L>2.5 else(-L/2+.4,L/2-.4):
            cyl(.075,n*a+.15,WY(1),(x,0,.32),(PI/2,0,0),seg=14)
            for i in range(n): y=(i-(n-1)/2)*a;[rope([(x-.1,y-.07+s,.27),(x,y+s,.40),(x+.1,y+.07+s,.27)],.02,CO()) for s in(-.03,.03)]
    return f
# ---- arboladura ----
def lona_m(k):
    return mt('lona%d'%k,lambda:colmat(.95,.35,60,.1))
def vela(W,B,k=0,rota=0,z=3.4):
    """vela cuadra inflada por el viento hacia la proa, vista desde arriba"""
    def f(R):
        ny,nt=520,200;s,t=np.meshgrid(np.linspace(-1,1,ny),np.linspace(0,1,nt));am=(1-.62*np.abs(s)**2.2);bo=np.sin(np.clip(t*PI*.62,0,PI/2));n1,n2=nz(s.shape,(40,30),5+k),nz(s.shape,(9,14),6+k);X=.10+B*am*bo+.035*n1*bo+.010*n2;Y=s*W/2*(1-.05*t);Z=z-t*(z-.9)
        pl=np.abs(((s+1)/2*W/.42)%1-.5);cost=np.exp(-((pl-.5)/.035)**2);riz=np.exp(-((t-.42)/.012)**2)*.6
        base={0:('9a8f76','e6dcc3'),1:('9a8f76','e6dcc3'),2:('0e0e11','34343a')}[k];C=lerp(c_(base[0]),c_(base[1]),(.70+.10*n1+.06*n2-.30*cost-.25*riz).clip(0,1))
        if k==1: ro=(((s+1)/2*W/.62)%1)<.5;C=np.where(ro[...,None],lerp(c_('4a0f0c'),c_('9c2a20'),(.68+.10*n1+.06*n2-.25*cost).clip(0,1)),C)
        kp=np.ones(s.shape,bool)
        if rota: h=nz(s.shape,(26,20),41);kp=~((h>1.35)|((t>.80)&(nz(s.shape,(10,18),42)>.3)))
        grid(X,Y,Z,C,lona_m(k),kp)
        cyl(.085,W+.55,WY(1),(0,0,z+.02),(PI/2,0,0),seg=22);[cyl(.095,.10,IR(),(0,q*(W/2+.12),z+.02),(PI/2,0,0),seg=20) for q in(-1,1)]
        for y in np.linspace(-W/2+.08,W/2-.08,round(W/.42)+1): aro2(0,0,0,.1,.013,CO(),0) if 0 else rope([(.07,y,z-.04),(.03,y+.02,z+.115),(-.08,y+.03,z+.02)],.016,CO())
        rope([(-.05,-W/2-.1,z+.1),(-.35,-W/4,z+.25),(-.42,0,z+.3),(-.35,W/4,z+.25),(-.05,W/2+.1,z+.1)],.018,CO())
    return f
def vela_rec(W):
    def f(R):
        n=420;y,a=np.meshgrid(np.linspace(-W/2,W/2,n),np.linspace(0,TA,90));am=np.abs(np.sin((y/W+.5)*PI*round(W/.55)))**.45;r=.085+.095*am+.018*nz(y.shape,(14,22),7)+.008*nz(y.shape,(5,6),8);X=.05+r*np.cos(a);Z=3+r*np.sin(a)*.9;C=lerp(c_('857b64'),c_('e0d6bd'),(.62+.12*nz(y.shape,(10,24),9)-.35*(1-am)).clip(0,1));grid(X,y,Z,C,lona_m(0))
        cyl(.075,W+.5,WY(1),(-.07,0,3.12),(PI/2,0,0),seg=22)
        for i in range(round(W/.55)+1): q=-W/2+i*W/round(W/.55);rope([(.16*math.cos(b)+.02,q,3.03+.17*math.sin(b)) for b in np.linspace(-.3,PI+.3,12)],.02,CO())
    return f
def foque(R):
    n=360;u,v=np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,n));n1,n2=nz(u.shape,(30,34),3),nz(u.shape,(8,12),4);esc=np.sin(PI*u**.72)**.85;X=-1.9+3.8*u;Y=-(.02+v*.98*esc);Z=.9+2.2*(1-u)*(1-v*.5)+.18*np.sin(PI*v)*esc;co=np.exp(-((((u*9)%1)-.5)/.03)**2);C=lerp(c_('94896f'),c_('e6dcc3'),(.72+.10*n1+.05*n2-.28*co-.30*np.exp(-(v/.05)**2)).clip(0,1));grid(X,Y,Z,C,lona_m(0));rope([(-1.95,0,3.2),(0,0.01,2.1),(1.95,0,.95)],.025,CO());rope([(-1.2,-.80,1.9),(-1.7,-.95,1.2),(-2.2,-.9,.5)],.02,CO())
def mastil(cofa):
    def f(R):
        if not cofa:
            for a in np.arange(8)*PI/4: box('c',.20,.16,.12,(.36*math.cos(a),.36*math.sin(a),.08),MB(int(a*3),1,1),(0,0,a),.02)
            aro(0,0,.16,.30,.03,IR());[rope([(.30*math.cos(a+b*.1),.30*math.sin(a+b*.1),.20+.02*b) for b in range(6)],.018,CO()) for a in np.arange(5)*TA/5]
            cyl(.21,2.6,MB(1,2),(0,0,1.3),r2=.185,seg=36);[aro(0,0,q,.205,.02,IR()) for q in(1.4,2.4)];cyl(.18,.014,CORTE(),(0,0,2.61),seg=36);return
        z=2.6;n=16
        for i in range(n): a=(i+.5)*TA/n;sector(.13,.62,a-TA/n/2+.012,a+TA/n/2-.012,z-.05,z,MB(i),n=6)
        aro(0,0,z+.03,.62,.035,MB(4));aro(0,0,z+.34,.66,.032,MB(1));[cyl(.022,.34,MB(3,2),(.645*math.cos(a),.645*math.sin(a),z+.17),seg=10) for a in np.arange(12)*TA/12];cyl(.15,1.2,MB(1,2),(0,0,z+.4),r2=.12,seg=32);cyl(.115,.014,CORTE(),(0,0,z+1.0),seg=32);aro(0,0,z+.25,.155,.018,IR())
        for a in np.arange(4)*PI/2+PI/4: rope([(.13*math.cos(a),.13*math.sin(a),z+.8),(.62*math.cos(a),.62*math.sin(a),z+.42),(1.05*math.cos(a),1.05*math.sin(a),z-.3)],.018,CO())
        rope([(.66*math.cos(a),.66*math.sin(a),z+.36+.03*math.sin(a*5)) for a in np.linspace(.2,1.6,14)],.03,CO())
    return f
def bauprés(R): pass
def baupres(R):
    cyl(.15,3.6,MB(1,0),(0,0,.5),(0,PI/2,0),r2=.085,seg=28);cyl(.082,.012,CORTE(),(1.805,0,.5),(0,PI/2,0),seg=24);[aro2(x,0,.5,.15-.018*(x+1.8),.022,IR(),PI/2) for x in(-1.5,-.4,.8)]
    for s in(-1,1): rope([(-1.6,s*.62,.35),(0,s*.33,.42),(1.6,s*.07,.5)],.022,CO())
    for i in range(9): x=-1.35+i*.33;w=.60-.17*(x+1.6);rope([(x,-w,.38),(x+.05,-w*.5,.33),(x+.05,w*.5,.33),(x,w,.38)],.013,CO())
    for q in(-.5,.5): rope([(-1.6,q*.62,.34),(0,q*.33,.34),(1.3,q*.1,.42)],.013,CO())
def jarcia(R): # escala de cuerda de la borda al palo
    for y in(-.55,-.18,.18,.55): rope([(-1.05,y,.5),(0,y*.58,1.6),(1.05,y*.14,2.8)],.022,CO());cyl(.055,.10,MB(4,2),(-1.05,y,.5),seg=14)
    box('m',.14,1.35,.08,(-1.10,0,.42),MB(3,1),(0,0,0),.015)
    for i in range(11): u=(i+.6)/11.6;x=-1.05+2.1*u;w=.55*(1-.86*u);rope([(x,-w-.02,.5+2.3*u+.02),(x+.012*(-1)**i,0,.5+2.3*u-.02),(x,w+.02,.5+2.3*u+.02)],.014,CO())
def palo_roto(R):
    cyl(.17,3.2,MB(1,0),(-.5,0,.2),(0,PI/2,0),r2=.14,seg=28)
    for i in range(12): a=R.uniform(0,TA);q=.10*math.sqrt(R.random());cyl(.03,R.uniform(.15,.42),mt('ast',lambda:colmat2('c9a26a')),(1.12+R.uniform(0,.1),q*math.cos(a),.2+q*math.sin(a)),(0,PI/2,0),r2=.006,seg=6)
    cyl(.07,2.6,WY(1),(-.9,.25,.32),(PI/2,0,.35),seg=18);n=300;X,Y=np.meshgrid(np.linspace(-1.9,.5,n),np.linspace(-1.35,1.25,n));h=nz(X.shape,(30,24),12);k=np.hypot((X+.75)/1.05,(Y+.1)/1.15)+.13*nz(X.shape,(22,22),13);Z=.10+.06*h+.03*nz(X.shape,(8,14),14)+.22*np.exp(-(Y/.25)**2);pl=np.exp(-((((X*2.4)%1)-.5)/.04)**2);grid(X,Y,Z,lerp(c_('7a705a'),c_('d2c8ae'),(.58+.14*h-.25*pl).clip(0,1)),lona_m(0),k<1);rope([(1.0,.1,.4),(1.4,.5,.05),(1.2,.9,.03),(.5,1.0,.03),(.2,1.3,.03)],.022,CO());[aro2(x,0,.2,.175,.02,IR(),PI/2) for x in(-1.7,.2)]
# ---- cubierta ----
def timon(R):
    box('p',.34,.30,.5,(-.05,0,.25),MB(4,1,1),(0,0,0),.03);cyl(.05,.36,LAT(),(.08,0,.66),(0,PI/2-.7,0),seg=18)
    def g():
        aro(0,0,0,.40,.038,MB(1,0));aro(0,0,.012,.40,.014,LAT());aro(0,0,0,.17,.028,MB(4,0));cyl(.085,.10,MB(4,2),(0,0,0),seg=24);cyl(.045,.13,LAT(),(0,0,.01),seg=20)
        for i in range(8): a=i*PI/4;c,s=math.cos(a),math.sin(a);cyl(.021,.50,MB(3,2),(.27*c,.27*s,0),(PI/2,0,a+PI/2),seg=12);cyl(.034,.15,MB(1,2),(.545*c,.545*s,0),(PI/2,0,a+PI/2),r2=.022,seg=12)
    grupo_r(g,(.16,0,.78),(0,.52,0))
def cana(R):
    cyl(.05,1.5,MB(1,0),(.35,0,.62),(0,PI/2,.05),r2=.035,seg=18);ico(.055,3,MB(4),(1.1,.04,.62));box('ca',.26,.20,.24,(-.42,0,.58),MB(4,0,1),(0,0,0),.03);box('pa',.62,.09,.5,(-.82,0,.2),MB(3,0,1),(0,0,-.05),.02);[box('h',.5,.12,.05,(-.74,0,z),IR(),(0,0,-.05),.01) for z in(.40,.12)]
def bitacora(R):
    box('c',.46,.46,.62,(0,0,.31),MB(4,0,1),(0,0,0),.03);box('t',.52,.52,.05,(0,0,.64),MB(1,0),(0,0,0),.015);cyl(.19,.04,LAT(),(0,0,.68),seg=48);cyl(.165,.006,mt('esf',lambda:colmat2('e3d8b8')),(0,0,.703),seg=48);ne=mt('tin',lambda:colmat2('1a1410'));ro=mt('ag',lambda:colmat2('9a1c14'))
    for i in range(16): a=i*PI/8;l=.05 if i%4==0 else .025;box('r',l,.008,.002,((.155-l/2)*math.cos(a),(.155-l/2)*math.sin(a),.708),ne,(0,0,a),.0005)
    cyl(.022,.13,ro,(.05,.035,.712),(PI/2,0,PI/2+.6),r2=.002,seg=4);cyl(.022,.13,ne,(-.055,-.038,.712),(PI/2,0,-PI/2+.6),r2=.002,seg=4);ico(.016,3,LAT(),(0,0,.716));[ico(.06,3,IR(),(0,s*.33,.52)) for s in(-1,1)]
def cabrest(R):
    cyl(.44,.10,MB(4,0,1),(0,0,.05),seg=40);cyl(.26,.62,MB(1,2),(0,0,.4),r2=.22,seg=36);[box('w',.07,.05,.5,(.245*math.cos(a),.245*math.sin(a),.38),MB(4,2),(0,0,a),.01) for a in np.arange(8)*PI/4];cyl(.33,.16,MB(3,0),(0,0,.78),seg=40);aro(0,0,.80,.335,.018,IR());cyl(.10,.03,LAT(),(0,0,.875),seg=24)
    for i in range(6): a=i*PI/3+.2;cyl(.035,.80,MB(6,2),(.68*math.cos(a),.68*math.sin(a),.79),(PI/2,0,a+PI/2),r2=.03,seg=14)
    [aro(0,0,.24+.05*i,.27,.026,CO()) for i in range(4)];rope([(.27,-.05,.25),(.5,-.38,.12),(.95,-.52,.03),(1.3,-.42,.03)],.026,CO())
def marco_e(W,H,z=.12):
    for s in(-1,1): box('m',W+.24,.13,.2,(0,s*(H/2+.05),z),MB(3,0,1),(0,0,0),.02);box('m',.13,H,.2,(s*(W/2+.05),0,z),MB(5,1,1),(0,0,0),.02)
def hoyo_n(W,H,z=.01): ne=mt('neg2',lambda:(lambda m:(m.base('020202',1),setattr(m.p.inputs['Specular IOR Level'],'default_value',0),m.m)[2])(M('neg2')));box('n',W,H,.01,(0,0,z),ne,(0,0,0),.001)
def esc_reja(R):
    W,H=1.5,1.2;hoyo_n(W,H);marco_e(W,H);[box('b',W,.055,.05,(0,y,.17),MB(i,0),(0,0,0),.008) for i,y in enumerate(np.linspace(-H/2+.1,H/2-.1,7))];[box('b',.055,H,.05,(x,0,.178),MB(i+2,1),(0,0,0),.008) for i,x in enumerate(np.linspace(-W/2+.1,W/2-.1,9))]
def esc_ab(R):
    W,H=1.5,1.1;hoyo_n(W,H,-1.6);marco_e(W,H)
    for i in range(6): box('e',.215,H-.16,.05,(W/2-.14-i*.24,0,-.02-i*.05),mt('esc%d'%i,lambda:colmat2(('6b4c30','533a24','3c2919','281b10','170f09','0a0705')[i])),(0,0,0),.012);box('s',.035,H-.16,.05,(W/2-.255-i*.24,0,-.01-i*.05),BREA(),(0,0,0),.004)
    for s in(-1,1): box('l',W*1.05,.07,.14,(-.02,s*(H/2-.06),-.55),MB(4,0,1),(0,-math.atan2(.26,.235)*0-.80,0),.01) if 0 else None
    def t(): [box('t',.24,H+.06,.06,(-.36+i*.245,0,.05),MB(i+1,1),(0,0,0),.012) for i in range(4)];[box('h',.92,.07,.025,(0,y,.095),IR(),(0,0,0),.008) for y in(-.36,.36)];aro(.3,0,.11,.07,.014,IR())
    grupo_r(t,(-W/2-.66,0,.05),(0,0,0))
def esc_ce(R):
    W,H=1.5,1.2;marco_e(W,H);[box('t',W/6-.012,H,.07,(-W/2+(i+.5)*W/6,0,.17),MB(i*2+1,1),(0,0,0),.012) for i in range(6)];box('j',.02,H,.075,(0,0,.172),BREA(),(0,0,0),.001);[box('h',.56,.075,.025,(s*.40,y,.215),IR(),(0,0,0),.008) for s in(-1,1) for y in(-.38,.38)];[aro(s*.14,0,.225,.075,.016,IR()) for s in(-1,1)]
def ancla(R):
    fe=IR();cyl(.05,1.35,fe,(0,0,.12),(0,PI/2,0),r2=.065,seg=20);aro(-.76,0,.12,.10,.024,fe);cyl(.06,1.0,MB(4,1,1),(-.55,0,.17),(PI/2,0,0),seg=18);[aro2(-.55,y,.17,.063,.014,fe,0) for y in(-.3,-.08,.08,.3)]
    P=[(.68-.42*(1-math.cos(a))*1.0,.62*math.sin(a),.12) for a in np.linspace(-1.35,1.35,22)];rope(P,.062,fe);ico(.09,3,fe,(.70,0,.12))
    for s in(-1,1): x,y,_=P[0 if s<0 else -1];me=bpy.data.meshes.new('u');g=.95*s;q=[(-.24,0),(-.02,.15),(.10,0),(-.02,-.15)];v=[(x-.02+a*math.cos(-g)*1+b*math.sin(g),y+s*.02+(-a)*math.sin(g)*1+b*math.cos(g),z) for z in(.09,.17) for a,b in q];me.from_pydata(v,[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]);link(me,fe)
    rope([(-.80,.08,.12),(-1.05,.30,.05),(-.95,.62,.03),(-.5,.66,.03),(-.2,.45,.03),(-.05,.75,.03)],.032,CO())
def canon(br):
    def f(R):
        m=LAT() if br else mt('hc',lambda:metal('2c2d30',.42))
        for s in(-1,1): box('g',1.05,.10,.30,(-.18,s*.21,.27),MB(1,0,1),(0,0,0),.02);[cyl(.12,.09,MB(4,0,1),(x,s*.31,.12),(PI/2,0,0),seg=24) for x in(-.52,.16)];[cyl(.035,.12,IR(),(x,s*.33,.12),(PI/2,0,0),seg=12) for x in(-.52,.16)]
        [box('t',.12,.44,.10,(x,0,.2),MB(3,1,1),(0,0,0),.015) for x in(-.55,.18)];cyl(.17,1.5,m,(.18,0,.50),(0,PI/2,0),r2=.115,seg=36);[aro2(x,0,.50,r,.022,m,PI/2) for x,r in((-.50,.175),(-.15,.162),(.35,.142),(.86,.122))];cyl(.145,.09,m,(.93,0,.5),(0,PI/2,0),r2=.125,seg=32);cyl(.075,.012,mt('neg3',lambda:colmat2('040404')),(.98,0,.5),(0,PI/2,0),seg=24);ico(.14,4,m,(-.58,0,.50),None,(.7,1,1));ico(.055,3,m,(-.73,0,.5));cyl(.05,.52,m,(.02,0,.50),(PI/2,0,0),seg=16)
        cyl(.018,.03,BREA(),(-.40,0,.675),seg=10);rope([(.0,-.42,.12),(-.45,-.46,.2),(-.80,-.16,.42),(-.83,.0,.46),(-.80,.16,.42),(-.45,.46,.2),(.0,.42,.12)],.026,CO())
    return f
def falconete(R): m=LAT();cyl(.08,.75,m,(.08,0,.62),(0,PI/2,0),r2=.055,seg=28);[aro2(x,0,.62,r,.014,m,PI/2) for x,r in((-.27,.083),(.05,.072),(.44,.06))];cyl(.034,.01,mt('neg3',lambda:colmat2('040404')),(.458,0,.62),(0,PI/2,0),seg=16);ico(.07,3,m,(-.30,0,.62));cyl(.022,.34,IR(),(-.5,0,.62),(0,PI/2,0),r2=.03,seg=12);box('h',.09,.24,.05,(.06,0,.56),IR(),(0,0,0),.015);cyl(.10,.5,MB(4,2,1),(.06,0,.25),seg=20)
def balas(R):
    m=mt('hc',lambda:metal('2c2d30',.42));[box('m',.92,.07,.09,(0,s*.30,.045),MB(3,0,1),(0,0,0),.012) for s in(-1,1)];[box('m',.07,.62,.09,(s*.43,0,.045),MB(3,1,1),(0,0,0),.012) for s in(-1,1)]
    [ico(.095,4,m,((i-1.5)*.2,(j-1)*.2,.095)) for i in range(4) for j in range(3)];[ico(.095,4,m,((i-1)*.2,(j-.5)*.2,.235)) for i in range(3) for j in range(2)];[ico(.095,4,m,((i-.5)*.2,0,.375)) for i in range(2)]
def cornamusa(R): box('b',.18,.10,.05,(0,0,.03),MB(4,0,1),(0,0,0),.01);cyl(.032,.46,IR(),(0,0,.11),(0,PI/2,0),seg=14);[cyl(.035,.09,IR(),(s*.055,0,.07),seg=12) for s in(-1,1)];rope([(-.42,-.25,.02),(-.12,-.07,.06),(.13,.06,.13),(.16,-.06,.13),(-.14,.07,.145),(-.16,-.06,.145),(.12,.055,.16),(.05,.10,.10),(.02,.0,.17)],.022,CO())
def cabo(R):
    for k in range(3): [aro(R.normal(0,.008),R.normal(0,.008),.035+.05*k,.11+.055*i,.026,CO()) for i in range(6-k)]
    rope([(.38,0,.04),(.55,-.16,.03),(.52,-.40,.03),(.72,-.52,.03)],.026,CO())
def remo(R): cyl(.03,1.75,WY(1),(-.28,0,.06),(0,PI/2,0),seg=16);ico(1,4,WX(0),(.88,0,.06),lambda v:(abs(v.x)**3+abs(v.y)**3+abs(v.z)**3)**(-1/3),(.38,.095,.018));cyl(.038,.18,mt('cue',lambda:colmat2('3a2416')),(-.45,0,.06),(0,PI/2,0),seg=16);cyl(.036,.14,WX(1),(-1.12,0,.06),(0,PI/2,0),seg=14)
def banco_b(R): [box('t',.13,1.15,.05,(x,R.uniform(-.01,.01),.32),MB(i+1,1),(0,0,0),.012,.003,R) for i,x in enumerate((-.07,.07))];[clavo(x,y,.35) for x in(-.07,.07) for y in(-.5,.5)];[box('p',.2,.06,.28,(0,s*.42,.15),MB(4,1,1),(0,0,0),.012) for s in(-1,1)]
def banco_r(R):
    banco_b(R)
    for s in(-1,1): grupo_r(lambda:remo(R),(.10,s*1.45,.42),(0,0,s*PI/2))
def dragon(R):
    m=MB(1,0,1);m2=MB(5,0,0);P=[(-1.25,.42),(-.85,.60),(-.45,.86),(-.05,1.0)]
    for i,(x,z) in enumerate(P[:-1]): x2,z2=P[i+1];n=5;[ico(.17-.012*(i*n+j),4,m,(x+(x2-x)*j/n,0,z+(z2-z)*j/n),None,(1,.9,1)) for j in range(n)]
    for i in range(11): u=i/10;x=-1.2+1.15*u;z=.62+.52*u;cyl(.055,.17,m2,(x-.02,0,z+.10),(0,-.6,0),r2=.004,seg=8)
    ico(.20,5,m,(.10,0,1.05),None,(1.25,.92,.85));ico(.15,5,m,(.42,0,1.0),None,(1.5,.78,.62));ico(.10,4,m,(.62,0,1.0),None,(1,.9,.7))
    for s in(-1,1): cyl(.055,.42,m2,(-.12,s*.20,1.14),(s*1.0,-1.15,0),r2=.006,seg=10);ico(.045,3,LAT(),(.22,s*.135,1.13));ico(.022,3,BREA(),(.245,s*.145,1.165));ico(.022,3,BREA(),(.68,s*.04,1.055));cyl(.035,.16,m2,(.02,s*.24,1.05),(s*1.4,0,0),r2=.004,seg=8);[cyl(.016,.07,hueso(),(.40+.075*j,s*.11,.94),(PI,0,0),r2=.002,seg=6) for j in range(4)]
    aro2(-.95,0,.55,.175,.02,LAT(),PI/2)
def farol(R):
    cyl(.20,.05,LAT(),(0,0,.10),seg=6,smooth=False);aro(0,0,.53,.14,.018,LAT())
    def g(): k=M('fg');k.base('f0a030',.3);k.p.inputs['Emission Color'].default_value=(1,.45,.08,1);k.p.inputs['Emission Strength'].default_value=2.2;return k.m
    cyl(.16,.40,mt('fg',g),(0,0,.31),r2=.115,seg=6,smooth=False);[cyl(.014,.42,LAT(),(.15*math.cos(a),.15*math.sin(a),.31),seg=8) for a in np.arange(6)*PI/3];cyl(.075,.10,LAT(),(0,0,.59),r2=.03,seg=6,smooth=False);aro2(0,0,.70,.045,.011,LAT(),0);box('b',.36,.05,.05,(-.28,0,.09),IR(),(0,0,0),.01)
def bote_tap(R):
    abierto_(3.1,1.35,'bote')(R);n=420;X,Y=np.meshgrid(np.linspace(-1.6,1.6,n),np.linspace(-.8,.8,260));h=np.interp(X/3.1+.5,np.linspace(0,1,200),forma_n('bote')(np.linspace(0,1,200)))*1.35/2+.045;q=np.abs(Y)/np.maximum(h,.01);f1,f2=nz(X.shape,(9,40),4),nz(X.shape,(5,9),5);Z=.56+.22*(1-q.clip(0,1)**1.7)+.012*f1*q+.006*f2;grid(X,Y,Z,lerp(c_('4f5a45'),c_('a3a98c'),(.55+.11*f1+.07*f2).clip(0,1)),lona_m(0),(q<1)&(np.abs(X)<1.57))
    for x in(-1.1,-.4,.35,1.0): w=float(forma_n('bote')(np.array(x/3.1+.5)))*.675;rope([(x,-w-.08,.4)]+[(x+.02*math.sin(y*5),y*w,.60+.21*(1-abs(y)**1.7)) for y in np.linspace(-1,1,9)]+[(x,w+.08,.4)],.018,CO())
def red(R):
    n=17;f=nz((60,60),9,3);pt=lambda u,v:(-1.15+2.3*u+.10*math.sin(v*6+1)+.05*math.sin(v*13),-.85+1.7*v+.10*math.sin(u*5)+.05*math.sin(u*11+2),.03+.05*max(0,float(f[int(u*59),int(v*59)])));m=mt('re',lambda:colmat2('6d6a55'))
    for i in range(n): u=i/(n-1);rope([pt(min(1,max(0,u+.02*(-1)**j)),j/24) for j in range(25)],.0085,m);rope([pt(j/24,min(1,max(0,u+.02*(-1)**j))) for j in range(25)],.0085,m)
    B=[pt(u,0) for u in np.linspace(0,1,14)]+[pt(1,v) for v in np.linspace(0,1,10)[1:]]+[pt(u,1) for u in np.linspace(1,0,14)[1:]]+[pt(0,v) for v in np.linspace(1,0,10)[1:]];rope(B,.022,CO());[ico(.055,3,mt('corch',lambda:colmat2('b5702f')),(x,y,.06),None,(1.2,1,.8)) for x,y,_ in B[::3]]
def pez(R,x,y,a,s=1,z=.05):
    c=int(R.integers(3));m=mt('pz%d'%c,lambda:metal(('8f9aa3','6f8088','a08d78')[len(C_)%3],.35,.45))
    def g(): ico(1,4,m,(0,0,0),None,(.17*s,.05*s,.04*s));me=bpy.data.meshes.new('c');me.from_pydata([(-.15*s,0,0),(-.25*s,.06*s,.004),(-.225*s,0,.004),(-.25*s,-.06*s,.004)],[],[(0,1,2),(0,2,3)]);link(me,m);[ico(.008*s,2,BREA(),(.125*s,q*.022*s,.027*s)) for q in(-1,1)]
    grupo_r(g,(x,y,z),(R.normal(0,.3),0,a))
def caja_p(R): caja_(R);[pez(R,R.uniform(-.2,.2),R.uniform(-.24,.24),R.choice((0,PI))+R.normal(0,.45),R.uniform(.9,1.2),.2+.012*i) for i in range(26)]
def arpones(R):
    for i,y in enumerate((-.16,.02,.18)): cyl(.022,1.7,WX(i%2),(R.uniform(-.06,.06)-.15,y,.05),(0,PI/2,R.normal(0,.035)),seg=12);cyl(.012,.35,IR(),(.85,y,.05),(0,PI/2,0),seg=8);cyl(.045,.15,IR(),(1.05,y,.05),(0,PI/2,0),r2=.002,seg=4);aro2(.62,y,.05,.03,.014,CO(),PI/2)
    rope([(-1.0,-.16,.05),(-1.2,.0,.03),(-1.1,.25,.03),(-.6,.38,.03),(-.2,.33,.03)],.016,CO())
def mesa_m(R):
    mesa_h(R,1.7,1.05);grupo(lambda:pergamino(R,1),(-.08,.02,.76),.06,2.3);cyl(.055,.012,LAT(),(.62,-.30,.77),seg=28);cyl(.044,.004,mt('esf',lambda:colmat2('e3d8b8')),(.62,-.30,.779),seg=28);[cyl(.007,.22,LAT(),(.55+.02*s,.20,.775),(0,PI/2,1.1+s*.28),seg=8) for s in(-1,1)];cyl(.05,.02,LAT(),(-.70,.36,.76),seg=24);cyl(.028,.12,mt('cera',lambda:colmat2('e6dcc0')),(-.70,.36,.82),seg=16);catal(R,(.35,-.40,.79),.2,.8)
def catal(R,loc=(0,0,.06),rot=.3,s=1):
    def g(): cyl(.05*s,.24*s,mt('cue',lambda:colmat2('3a2416')),(.14*s,0,0),(0,PI/2,0),seg=24);cyl(.042*s,.20*s,LAT(),(-.07*s,0,0),(0,PI/2,0),seg=24);cyl(.034*s,.16*s,LAT(),(-.24*s,0,0),(0,PI/2,0),seg=24);[aro2(x*s,0,0,r*s,.008*s,LAT(),PI/2) for x,r in((.26,.052),(.025,.05),(-.165,.042),(-.32,.036))]
    grupo_r(g,loc,(0,0,rot))
def bandera(k):
    def f(R):
        n,m=420,280;u,v=np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,m));on=.055*np.sin(u*8.5+v*1.1)*(.25+u);X=.05+1.25*u;Y=.42-.84*v+.05*np.sin(u*5+.6)*u;Z=1.4+on+.008*nz(u.shape,(9,9),3);cu=(np.gradient(on,axis=1)*n/8.5)
        if k=='pirata':
            import cairo;s=cairo.ImageSurface(cairo.FORMAT_A8,n,m);g=cairo.Context(s);g.translate(n*.5,m*.46);z=m/2.;g.scale(z,z)
            for q in(-1,1): g.save();g.translate(0,.38);g.rotate(q*.42);g.rectangle(-.62,-.055,1.24,.11);[(g.new_sub_path(),g.arc(a*.62,b*.06,.085,0,7)) for a in(-1,1) for b in(-1,1)];g.fill();g.restore()
            g.arc(0,-.12,.36,0,7);g.fill();g.rectangle(-.20,.10,.40,.24);g.fill();g.set_operator(cairo.OPERATOR_CLEAR);[(g.arc(q*.145,-.08,.095,0,7),g.fill()) for q in(-1,1)];g.move_to(0,.04);g.line_to(-.05,.13);g.line_to(.05,.13);g.fill();[(g.rectangle(q-.010,.20,.02,.15),g.fill()) for q in(-.1,0,.1)]
            s.flush();a=np.frombuffer(bytes(s.get_data()),np.uint8).reshape(m,s.get_stride())[:,:n]/255.;C=lerp(c_('131316'),c_('dcd6c4'),a)
        else: C=np.broadcast_to(c_('74190f'),(*u.shape,3)).copy();b=((v<.09)|(v>.91)|(u>.94));C[b]=c_('b98f45')
        C=C*(1+.22*cu.clip(-1,1))[...,None];kp=~((u>.93-.05*np.sin(v*16)*(k=='pirata')-.03*(nz(u.shape,(8,12),6)>.6)));grid(X,Y,Z,C.clip(0,1),lona_m(0),kp);cyl(.045,1.6,MB(1,2),(0,0,.8),seg=20);ico(.06,3,LAT(),(0,0,1.62))
    return f
def escudos(R):
    cs=[('7d1d18','c8a657'),('c9b98f','7d1d18'),('23405e','c9b98f'),('3b4a26','c8a657')]
    for i in range(5):
        x=(i-2)*.52;a,b=cs[i%4]
        def g():
            n=200;gr=np.linspace(-.33,.33,n);X,Y=np.meshgrid(gr,gr);r=np.hypot(X,Y);t=np.arctan2(Y,X);k=((t/(PI/4)).astype(int)+(t<0))%2==0;C=np.where(k[...,None],c_(a),c_(b))*(.85+.10*nz(X.shape,(3,16),i)[...,None]);C=np.where(((np.abs((X/.09)%1-.5)>.46))[...,None],C*.55,C);grid(X,Y,.045-.18*r**2,C.clip(0,1),mt('esm',lambda:colmat(.8,.3,40,.2)),r<.31);aro(0,0,.028,.315,.018,IR());ico(.075,4,IR(),(0,0,.05),None,(1,1,.6))
        grupo_r(g,(x,0,.3+.02*(i%2)),(-.75,0,0))
    viga(R,-1.35,.16,1.35,.16,.07,.06,.50,1)
def plancha(R): [viga(R,-1.6,y,1.6,y,.225,.05,.45,i%2) for i,y in enumerate((-.24,0,.24))];[viga(R,x,-.36,x,.36,.07,.045,.495,1) for x in np.linspace(-1.35,1.35,8)]
# ---- agua y puerto ----
def boya(R):
    for i in range(6): r0=.40;ro=mt('br%d'%(i%2),lambda:colmat2('a3241a') if len(C_)%2 else colmat2('e4dcc8'))
    A=mt('bya',lambda:colmat2('a3241a'));B=mt('byb',lambda:colmat2('e4dcc8'));[sector(.10,.40,i*PI/3,(i+1)*PI/3,.0,.26,A if i%2 else B,n=20) for i in range(6)];aro(0,0,.13,.40,.045,IR());cyl(.11,.36,IR(),(0,0,.2),seg=24);cyl(.035,.6,IR(),(0,0,.6),seg=12);ico(.09,4,A,(0,0,.92));[rope([(.42*math.cos(a+b),.42*math.sin(a+b),.16-.05*math.sin(b/.7*PI)) for b in np.linspace(0,.7,8)],.02,CO()) for a in np.arange(6)*PI/3+.15]
def pilotes(R):
    for x,y,h in((-.17,-.1,.9),(.17,-.09,1.0),(0,.18,1.1)): cyl(.165,h,mt('pil',lambda:wood('241a13','4a3827','6d563c',2,1.6)),(x,y,h/2),seg=26);cyl(.155,.014,mt('pit',lambda:colmat2('8d7a5a')),(x,y,h+.004),seg=26)
    [rope([(.36*math.cos(a)*(1+.05*math.sin(3*a)),.02+.35*math.sin(a),z+.012*math.sin(4*a)) for a in np.linspace(0,TA,28)],.03,CO()) for z in(.70,.76,.82)]
def bolardo(R): cyl(.21,.05,IR(),(0,0,.03),seg=32);cyl(.12,.34,IR(),(0,0,.2),r2=.10,seg=28);ico(.155,4,IR(),(0,0,.38),None,(1,1,.55));[aro(0,0,.13+.045*i,.135,.024,CO()) for i in range(3)];rope([(.13,-.02,.14),(.32,-.20,.05),(.62,-.22,.03),(.85,-.05,.03)],.026,CO())
def flotan(R):
    for i in range(9): a=R.normal(0,.8);x,y=R.normal(0,.75),R.normal(0,.5);l=R.uniform(.5,1.35);viga(R,x-l/2*math.cos(a),y-l/2*math.sin(a),x+l/2*math.cos(a),y+l/2*math.sin(a),R.uniform(.13,.22),.05,.03+i*.03,int(R.integers(2)),R.random()<.5)
    barrilr(R,.95,.55,.95,.4,1,0);grupo_r(lambda:caja_(R,s=.8),(-1.0,-.45,.05),(.12,.1,.5))
# ---- para las lineas dibujadas y el suelo ----
def suelo_b(cal,L=4.,H=4.,z=.0):
    def f(R):
        n=round(H/.2);box('bb',L+1.4,H+1.4,.01,(0,0,z-.03),BREA(),(0,0,0),.001)
        for j in range(-3,n+3):
            q=np.random.default_rng(700+j%n);y=-H/2+(j+.5)*.2;w=q.uniform(1.0,1.9,3 if L==4 else 5);w=w/w.sum()*L;x=-L/2+q.uniform(0,1.6)
            for l in w:
                c=x+l/2;k=int(q.integers(7));dz=q.uniform(-.003,.003);x+=l
                for d in(-2*L,-L,0,L):
                    if abs(c+d)-l/2<L/2+.6: box('t',l-.012,.186,.04,(c+d,y,z+dz),MB(k,0,cal),(0,0,0),.006);[clavo(c+d+e*(l/2-.06),y+s*.05,z+.02) for e in(-1,1) for s in(-1,1)]
    return f
def t_borda(R):
    P=np.c_[np.linspace(2.6,-2.6,60),np.zeros(60)];borda(R,P,False,0,.62,.3,1,1,.5)
def s_tabm(R): box('t',.215,2.1+R.uniform(-.05,.05),.07,(0,0,.3),MB(int(R.integers(7)),1,int(R.random()<.35)),(R.normal(0,.006),R.normal(0,.01),0),.01,.004,R);[clavo(R.uniform(-.04,.04),y,.34) for y in(-.85,0,.85)]
def s_pil(R): cyl(.15,.75,mt('pil',lambda:wood('241a13','4a3827','6d563c',2,1.6)),(0,0,.375),seg=26);cyl(.14,.014,mt('pit',lambda:colmat2('8d7a5a')),(0,0,.755),seg=26);aro(0,0,.66,.155,.022,CO())
H1=[('barco_canoa',3.7,1.2,abierto_(3.2,.86,'doble',0,.6,.36,.42)),('barco_bote',3.9,1.9,abierto_(3.4,1.5,'bote')),('barco_barca',6.6,2.9,abierto_(6.0,2.4,'bote',0,.62,.5,.55)),('barco_drakkar',11.8,3.1,abierto_(11.2,2.6,'doble',1,.62,.55,.55)),('barco_balsa',2.6,2.4,balsa(8,2.2)),('barco_balsa_grande',4.4,3.8,balsa(13,4))]
H2=[('barco_velero',9.0,3.6,nave(8.4,3.0)),('barco_carabela',14.,5.2,nave(13.2,4.6)),('barco_carabela_popa',4.8,5.2,castillo(13.2,4.6,0,.30,0,1)),('barco_carabela_proa',4.2,5.2,castillo(13.2,4.6,.76,1,0,0,.9)),('barco_naufragio_proa',7.4,5.0,naufragio(1)),('barco_naufragio_popa',7.4,5.0,naufragio(0))]
H3=[('barco_galeon',20.,7.2,nave(19.,6.6,'nave',1,.68)),('barco_galeon_popa',7.2,7.2,castillo(19.,6.6,0,.32,1,1,1.05)),('barco_galeon_proa',6.0,7.2,castillo(19.,6.6,.76,1,1,0,1.05))]
V=[('barco_vela',3.4,4.8,vela(3.8,1.15)),('barco_vela_grande',4.2,6.6,vela(5.6,1.5)),('barco_vela_rayada',3.7,5.2,vela(4.2,1.3,1)),('barco_vela_negra',3.7,5.2,vela(4.2,1.3,2,1)),('barco_vela_recogida',1.0,4.8,vela_rec(3.8)),('barco_foque',5.2,2.5,foque),('barco_mastil',1.2,1.2,mastil(0)),('barco_mastil_cofa',2.4,2.4,mastil(1)),('barco_baupres',4.4,1.9,baupres),('barco_jarcia',2.6,1.6,jarcia),('barco_mastil_caido',4.4,3.2,palo_roto)]
D_=[('barco_timon',1.7,1.6,timon),('barco_cana_de_timon',2.8,.7,cana),('barco_bitacora',.9,1.0,bitacora),('barco_cabrestante',3.0,2.6,cabrest),('barco_escotilla_reja',2.0,1.7,esc_reja),('barco_escotilla_abierta',4.3,1.7,esc_ab),('barco_escotilla_cerrada',2.0,1.7,esc_ce),('barco_ancla_grande',2.6,1.9,ancla),('barco_canon',2.4,1.3,canon(0)),('barco_canon_bronce',2.4,1.3,canon(1)),('barco_falconete',1.5,.6,falconete),('barco_balas',1.2,.9,balas),('barco_cornamusa',1.1,.7,cornamusa),('barco_cabo',1.9,1.5,cabo),('barco_remo',2.8,.5,remo),('barco_banco',.6,1.4,banco_b),('barco_banco_con_remos',.8,5.8,banco_r),('barco_cabeza_dragon',2.7,1.1,dragon),('barco_farol',1.1,.6,farol),('barco_bote_tapado',3.8,1.8,bote_tap),('barco_red',2.9,2.3,red),('barco_caja_pescado',1.1,1.1,caja_p),('barco_arpones',2.8,1.0,arpones),('barco_mesa_mapas',2.1,1.4,mesa_m),('barco_catalejo',.9,.5,catal),('barco_bandera_pirata',3.0,1.6,bandera('pirata')),('barco_bandera_roja',3.0,1.6,bandera('roja')),('barco_escudos',3.0,1.0,escudos),('barco_plancha',3.5,1.0,plancha),('barco_boya',1.2,1.2,boya),('barco_pilotes',1.0,1.0,pilotes),('barco_bolardo',2.3,.8,bolardo),('barco_tablas_flotando',4.0,3.0,flotan)]
T_=[('t_cub',4,4,suelo_b(0)),('t_cubo',4,4,suelo_b(1)),('t_borda',4,.8,t_borda)]+[('s_tabm%d'%i,.27,2.3,s_tabm) for i in range(10)]+[('s_pil%d'%i,.42,.42,s_pil) for i in range(2)]
if __name__=='__main__':
    q=sys.argv[1];spp=int(sys.argv[2]);ppu=int(sys.argv[3]);so=set(sys.argv[4:]);l=dict(H1=H1,H2=H2,H3=H3,V=V,D=D_,T=T_)[q];l=[x for x in l if not so or x[0].replace('barco_','') in so]
    hoja(l,spp,ppu,{'H1':13,'H2':16,'H3':22,'V':14,'D':16,'T':12}[q],{'T':1.6}.get(q,.5),sum(map(ord,q)))
