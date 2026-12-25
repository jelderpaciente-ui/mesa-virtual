from obj import *
MU=dict(piedra=.36,yeso=.24,tronco=.26,adobe=.3)
PIE=None
def suelo_r(R,t,x0,y0,x1,y1,dentro=None):
    """suelo recortado a rectangulo; dentro(x,y) opcional para formas"""
    if t in('madera','madera2'):
        w=.2;n=round((y1-y0)/w);w=(y1-y0)/n;M_=[wd(0,.9,{'madera':0,'madera2':1}[t]) for _ in range(2)]
        for j in range(n):
            y=y0+(j+.5)*w;a,b=x0,x1
            if dentro:
                xs=[x for x in np.linspace(x0,x1,120) if dentro(x,y)]
                if not xs: continue
                a,b=xs[0],xs[-1]
            p=a
            while p<b-.01:
                l=min(R.uniform(1.0,2.4) if p>a else R.uniform(.4,2.2),b-p);l=l if b-p-l>.25 else b-p;box('t',l-.006,w-.007,.05,(p+l/2,y,R.uniform(-.003,.003)),M_[R.integers(2)],(0,0,0),.005,.001,R);p+=l
    elif t=='losa':
        m=pr(*GRIS);m2=pr('524d45','827a6c','a89f8e');w=.5;n=round((y1-y0)/w);w=(y1-y0)/n
        for j in range(n):
            y=y0+(j+.5)*w;p=x0
            while p<x1-.01:
                l=min(R.uniform(.45,.85),x1-p);l=l if x1-p-l>.25 else x1-p
                if not dentro or dentro(p+l/2,y): losa(R,l-.015,w-.015,.05,(p+l/2,y,R.uniform(-.004,.004)),m if R.random()<.7 else m2,0,.012,.006)
                p+=l
        box('b',x1-x0,y1-y0,.03,((x0+x1)/2,(y0+y1)/2,-.03),pr('2a2622','39342d','4d463c')) if not dentro else None
    else:
        nx,ny=int((x1-x0)*70),int((y1-y0)*70);X,Y=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(y0,y1,ny));q=[nz((ny,nx),s,i+3) for i,s in enumerate((40,11,3,1.1))];C=lerp(c_('4b3724'),c_('9b7c57'),(.5+.1*q[0]+.1*q[1]+.07*q[2]+.06*q[3]).clip(0,1));grid(X,Y,.008*q[0]*.5+.006*q[1]+.003*q[2],C,colmat(.95,.5,35,.2),np.vectorize(dentro)(X,Y) if dentro else None)
        P=np.c_[R.uniform(x0+.1,x1-.1,(int((x1-x0)*(y1-y0)*45),1)),R.uniform(y0+.1,y1-.1,(int((x1-x0)*(y1-y0)*45),1))]
        if dentro: P=P[[bool(dentro(a,b)) for a,b in P]]
        n=len(P);a=R.uniform(0,6.28,n);l=R.uniform(.06,.16,n)[:,None];d_=np.c_[np.cos(a),np.sin(a),0*a]*l;b=np.c_[-np.sin(a),np.cos(a),0*a]*.003;P=np.c_[P,np.full(n,.03)];quads('pj',np.stack([P-b,P+b,P+d_+b,P+d_-b],1),pal(R,n,['8a6a24','d0ac5c']),leafmat(.1))
def tramo(R,t,x,y,L,rot,h=.6):
    T=MU[t]
    if L<.03: return
    if t=='piedra': muro(R,L,T,x,y,rot,h,PIE,(.28,.5));return
    def f():
        if t=='yeso':
            box('y',L,T,h,(0,0,h/2),adobe2(),(0,0,0),.012);n=max(1,round(L/2.2))
            for i in range(n): tabla(R,L/n-.006,T*.46,.06,(-L/2+(i+.5)*L/n,0,h+.01),mats=[wd(0,1.1,1)])
        elif t=='tronco':
            n=max(1,round(L/3.4));k=wood('32261b','66503a','94785a',2,1.2)
            for i in range(n): cyl(T/2,L/n-.01,k,(-L/2+(i+.5)*L/n,R.normal(0,.004),h-T/2),(0,1.5708,0),r2=T/2*R.uniform(.9,1),seg=28)
            box('b',L,T*.7,h-T/2,(0,0,(h-T/2)/2),k)
        else: 
            o=box('y',L,T,h,(0,0,h/2),adobe(),(0,0,0),.05)
    grupo(f,(x,y,0),rot)
def adobe2(): m=M('ad');v=m.coord();m.base(m.ramp(m.noise(v,2,10,.65),[(.3,'a39880'),(.5,'c2b89f'),(.7,'d6cdb6')]),.95).bump(m.noise(v,18,8),.3,.01);return m.m
def adobe(): m=M('ad');v=m.coord();m.base(m.ramp(m.noise(v,1.6,10,.65),[(.3,'8f7350'),(.5,'b89a72'),(.7,'d3ba92')]),.95).bump(m.noise(v,14,8),.4,.02);return m.m
def pared(R,t,a,b,h=(),ext=1):
    """a,b extremos (eje del muro); h: huecos (pos,ancho,'p'|'v')"""
    dx,dy=b[0]-a[0],b[1]-a[1];L=math.hypot(dx,dy);rot=math.atan2(dy,dx);u=(dx/L,dy/L);T=MU[t];e=T/2 if ext else -T/2;p=-e
    W=lambda s:(a[0]+u[0]*s,a[1]+u[1]*s)
    for s,w,k in sorted(h):
        q=s-w/2;c=(p+q)/2;tramo(R,t,*W(c),q-p,rot)
        def f():
            if k=='p':
                [box('j',.09,T+.05,.62,(z*(w/2-.045),0,.31),wd(1,2,1),(0,0,0),.01) for z in(-1,1)];tabla(R,w-.18,T,.04,(0,0,.02),mats=[wd(0,1.4)])
            else:
                box('s',w,T+.04,.30,(0,0,.15),colmat2('8d8370') if t!='piedra' else pr(*GRIS));[box('m',w,.045,.05,(0,z*(T/2),.33),wd(0,2,1),(0,0,0),.006) for z in(-1,1)];g=M('g').base('9fc4cc',.05);g.p.inputs['Coat Weight'].default_value=1;box('g',w-.06,.03,.20,(0,0,.42),g.m,(0,0,0),.002);n=max(2,round(w/.28));[box('m',.035,.06,.24,(-w/2+.02+i*(w-.04)/n,0,.42),wd(2,2,1),(0,0,0),.004) for i in range(n+1)]
        grupo(f,(*W(s),0),rot);p=s+w/2
    tramo(R,t,*W((p+L+e)/2),L+e-p,rot)
    if t=='tronco':
        k=wood('32261b','66503a','94785a',2,1.2)
        for s in(-.24,L+.24): grupo(lambda:(cyl(.12,.26,k,(0,0,.47),(0,1.5708,0),seg=28)),(*W(s),0),rot) if ext else None
def rect(R,t,x0,y0,x1,y1,s=(),n=(),o=(),e=(),su=None):
    if su: suelo_r(R,su,x0,y0,x1,y1)
    pared(R,t,(x0,y0),(x1,y0),s);pared(R,t,(x0,y1),(x1,y1),n);pared(R,t,(x0,y0),(x0,y1),o,0);pared(R,t,(x1,y0),(x1,y1),e,0)
P=lambda s,w=1.0:(s,w,'p')
V=lambda s,w=.9:(s,w,'v')
def anillo(R,r,T,t,huecos=(),h=.6,x=0,y=0,filas=2):
    m=PIE if t=='piedra' else adobe()
    for k in range(filas):
        rr=r-T/2+(k+.5)*T/filas;n=round(6.283*rr/.4)
        for i in range(n):
            a=(i+.5*(k%2))*6.283/n
            if any(abs((a-q+math.pi)%6.2832-math.pi)<w/2/r+.02 for q,w,_ in huecos): continue
            losa(R,6.283*rr/n-.012,T/filas-.012,.18,(x+rr*math.cos(a),y+rr*math.sin(a),h-.09+R.uniform(-.015,.015)),m,a+1.5708,.02)
    for k in range(90):
        a=k*6.283/90
        if any(abs((a-q+math.pi)%6.2832-math.pi)<w/2/r+.035 for q,w,_ in huecos): continue
        box('i',6.283*r/90+.02,T-.05,h-.1,(x+r*math.cos(a),y+r*math.sin(a),h/2-.06),pr('2e2a25','4b453c','655d51') if k==0 else bpy.data.materials['pr.001'] if 'pr.001' in bpy.data.materials else m,(0,0,a+1.5708),.005)
    for q,w,k in huecos:
        def f():
            if k=='p': [box('j',.09,T+.04,.62,(z*(w/2-.045),0,.31),wd(1,2,1),(0,0,0),.01) for z in(-1,1)];tabla(R,w-.18,T,.04,(0,0,.02),mats=[wd(0,1.4)])
            else: box('s',w,T,.3,(0,0,.15),pr(*GRIS));g=M('g').base('9fc4cc',.05).m;box('g',w-.05,.03,.2,(0,0,.42),g);[box('m',.035,.06,.24,(z*(w/2-.02),0,.42),wd(2,2,1)) for z in(-1,0,1)]
        grupo(f,(x+r*math.cos(q),y+r*math.sin(q),0),q+1.5708)
E_={}
def ed(f): E_[f.__name__]=f;return f
@ed
def casa_pequena(R): rect(R,'yeso',0,0,5,4,s=[P(2.5)],n=[V(1.3),V(3.7)],o=[V(2)],e=[V(2)],su='madera')
@ed
def casa_mediana(R):
    rect(R,'yeso',0,0,8,5.5,s=[P(2.4),V(5.8)],n=[V(1.6),V(4,.8),V(6.6)],o=[V(2.7)],e=[V(1.4),V(4.2)],su='madera');pared(R,'yeso',(4.8,0),(4.8,5.5),[P(1.3,.9),P(4.2,.9)],0);pared(R,'yeso',(4.8,2.75),(8,2.75),(),0)
@ed
def casa_en_L(R):
    suelo_r(R,'madera',0,3,9,7);suelo_r(R,'madera',5,-1,9,3);t='yeso';pared(R,t,(0,7),(9,7),[V(1.5),V(4.5),V(7.4)]);pared(R,t,(0,3),(0,7),[V(2)],0);pared(R,t,(0,3),(5,3),[P(3.4),V(1.3)]);pared(R,t,(5,-1),(5,3),[V(2)],0);pared(R,t,(5,-1),(9,-1),[V(2)]);pared(R,t,(9,-1),(9,7),[V(2),V(6)],0);pared(R,t,(5,3),(9,3),[P(1,.9)],0);pared(R,t,(5.0,3),(5.0,7),[P(2.2,.9)],0)
@ed
def cabana_troncos(R): rect(R,'tronco',0,0,6,4.6,s=[P(3)],n=[V(1.6),V(4.4)],o=[V(2.3)],e=[V(2.3)],su='madera2')
@ed
def casa_adobe(R): rect(R,'adobe',0,0,6,5,s=[P(1.6)],n=[V(3,.7)],o=[V(2.5,.7)],e=[V(3.6,.7)],su='tierra');pared(R,'adobe',(3.6,0),(3.6,5),[P(3.4,.9)],0)
@ed
def choza_redonda(R): suelo_r(R,'tierra',-2.3,-2.3,2.3,2.3,lambda x,y:x*x+y*y<2.3**2);anillo(R,2.35,.32,'adobe',[(-1.5708,1.0,'p'),(.6,.7,'v'),(2.54,.7,'v')])
@ed
def taberna(R):
    rect(R,'yeso',0,0,12,8,s=[P(4,1.6),V(1.4),V(6.6)],n=[V(2),V(4.6),V(7.2)],o=[V(2.2),V(5.6)],e=[P(6.6),V(2)],su='madera2');pared(R,'yeso',(8.6,0),(8.6,8),[P(1.6,.9),P(5.2,1.0)],0);pared(R,'yeso',(8.6,3.4),(12,3.4),(),0)
@ed
def posada_habitaciones(R):
    rect(R,'yeso',0,0,12,7.4,o=[P(3.7)],e=[V(3.7)],n=[V(1.5),V(4.5),V(7.5),V(10.5)],s=[V(1.5),V(4.5),V(7.5),V(10.5)],su='madera')
    for y in(2.9,4.5): pared(R,'yeso',(0,y),(12,y),[P(1.5+3*i,.9) for i in range(4)],0)
    for x in(3,6,9): pared(R,'yeso',(x,0),(x,2.9),(),0);pared(R,'yeso',(x,4.5),(x,7.4),(),0)
@ed
def tienda(R): rect(R,'yeso',0,0,7,5.6,s=[P(3.5,1.2),V(1.4,1.3),V(5.6,1.3)],n=[P(1.4,.9)],e=[V(4.4)],su='madera');pared(R,'yeso',(0,3.7),(7,3.7),[P(5.8,.9)],0)
@ed
def herreria(R):
    suelo_r(R,'losa',0,0,8,5.5);t='piedra';pared(R,t,(0,5.5),(8,5.5),[V(1.8)]);pared(R,t,(0,0),(0,5.5),[V(2.7)],0);pared(R,t,(8,0),(8,5.5),[V(2.7)],0);pared(R,t,(5.4,0),(8,0),());pared(R,t,(5.4,0),(5.4,5.5),[P(3)],0)
    for x in(.0,2.6,5.0): box('p',.24,.24,.7,(x if x else .0,0,.35),wd(2,1,1),(0,0,0),.02) if x==2.6 else None
@ed
def iglesia(R):
    t='piedra';suelo_r(R,'losa',0,0,13,6);suelo_r(R,'losa',12.7,0.6,15.4,5.4,lambda x,y:x<=13.1 or (x-13)**2+(y-3)**2<2.42**2);cyl(2.4,.02,pr('4a463f','6b655b','8a8375'),(13,3,-.0),seg=90)
    pared(R,t,(0,0),(13,0),[V(2),V(5),V(8),V(11)]);pared(R,t,(0,6),(13,6),[V(2),V(5),V(8),V(11)]);pared(R,t,(0,0),(0,6),[P(3,1.8)],0);pared(R,t,(13,0),(13,.7),(),0);pared(R,t,(13,5.3),(13,6),(),0)
    for k in range(2):
        rr=2.36+k*.18
        for i in range(19): a=-1.5708+(i+.5)*3.1416/19;losa(R,3.1416*rr/19-.012,.165,.18,(13+rr*math.cos(a),3+rr*math.sin(a),.51),PIE,a+1.5708,.02);box('i',3.1416*rr/19,.17,.45,(13+rr*math.cos(a),3+rr*math.sin(a),.22),colmat2('4b453c'),(0,0,a+1.5708),.004)
    for x in(3.5,6.5,9.5):
        for y in(1.15,4.85): losa(R,.5,.5,.1,(x,y,.05),PIE);cyl(.19,.6,PIE,(x,y,.35),seg=40)
    for i in range(2): losa(R,.32,4.6,.1+.1*i,(11.4+i*.32,3,.05+.05*i),PIE,0,.02)
@ed
def establo(R):
    rect(R,'tronco',0,0,10,6.4,s=[P(5,2.2)],o=[V(3.2)],e=[V(3.2)],su='tierra')
    for x in(2.5,5,7.5):
        [tabla(R,.07,2.2,.07,(x,5.15,z),mats=[wd(1,1.4)]) for z in(.3,.5)];box('p',.16,.16,.6,(x,4.0,.3),wd(2))
    for i in range(4): tabla(R,1.35,.06,.07,(2.5*i+.80+.05,4.0,.5),mats=[wd(0,1.4)])
@ed
def granero(R):
    rect(R,'tronco',0,0,8,6,s=[P(4,2.4)],n=[V(2),V(6)],su='tierra')
    for x in(2.4,5.6):
        for y in(2,4): box('p',.22,.22,.62,(x,y,.31),wd(2),(0,0,0),.02)
@ed
def molino_por_dentro(R):
    suelo_r(R,'losa',-2.7,-2.7,2.7,2.7,lambda x,y:x*x+y*y<2.62**2);cyl(2.7,.02,pr('2a2622','39342d','4d463c'),(0,0,-.03),seg=90);anillo(R,2.75,.4,'piedra',[(-1.5708,1.1,'p'),(1.5708,.8,'v'),(0,.8,'v'),(3.1416,.8,'v')])
@ed
def torre_redonda(R):
    suelo_r(R,'losa',-2.6,-2.6,2.6,2.6,lambda x,y:x*x+y*y<2.55**2);cyl(2.7,.02,pr('2a2622','39342d','4d463c'),(0,0,-.03),seg=90);anillo(R,2.85,.62,'piedra',[(-1.5708,1.1,'p'),(1.0,.75,'v'),(2.2,.75,'v')],filas=3)
    for i in range(13): a=2.9+i*.16;losa(R,.78,.34,.1,(2.05*math.cos(a),2.05*math.sin(a),.08+i*.04),PIE,a,.012)
@ed
def torre_cuadrada(R):
    MU['piedra']=.6;rect(R,'piedra',0,0,5.4,5.4,s=[P(2.7,1.1)],n=[V(2.7,.4)],o=[V(2.7,.4)],e=[V(2.7,.4)],su='losa')
@ed
def salon_del_trono(R):
    MU['piedra']=.6;rect(R,'piedra',0,0,14,8,o=[P(4,2)],n=[V(2.8),V(5.6),V(8.4)],s=[V(2.8),V(5.6),V(8.4)],e=[P(1.4),P(6.6)],su='losa')
    for x in(2.8,5.6,8.4):
        for y in(1.7,6.3): losa(R,.8,.8,.1,(x,y,.05),PIE,0,.02);cyl(.3,.65,PIE,(x,y,.36),seg=56);aro(x,y,.66,.30,.035,PIE)
    for i in range(3): losa(R,2.7-i*.35,4.4-i*.7,.1,(12.0+i*.175,4,.05+.1*i),pr('7d766a','a49c8d','c4bcac'),0,.02,.002)
@ed
def castillo_planta_completa(R):
    MU['piedra']=.6;t='piedra';suelo_r(R,'losa',0,0,14,11)
    pared(R,t,(0,0),(14,0),[P(7,1.8),V(2.8,.5),V(11.2,.5)]);pared(R,t,(0,11),(14,11),[V(2.4,.5),V(7,.9),V(11.6,.5)]);pared(R,t,(0,0),(0,11),[V(3,.5),V(8,.5)],0);pared(R,t,(14,0),(14,11),[V(3,.5),V(8,.5)],0);MU['piedra']=.36
    pared(R,t,(4.6,0),(4.6,11),[P(3),P(8.4)],0);pared(R,t,(9.4,0),(9.4,11),[P(3),P(8.4)],0);pared(R,t,(4.6,5.2),(9.4,5.2),[P(2.4,1.6)],0);pared(R,t,(0,5.6),(4.6,5.6),(),0);pared(R,t,(9.4,5.6),(14,5.6),(),0)
@ed
def carcel(R):
    rect(R,'piedra',0,0,9,6,o=[P(1.5)],e=[V(1.5,.5)],su='losa');ir=hie()
    for x in(3,6): pared(R,'piedra',(x,3),(x,6),(),0)
    for i in range(3):
        x0=.18+3*i;x1=2.82+3*i;box('r',x1-x0,.05,.05,((x0+x1)/2,3,.58),ir,(0,0,0),.006)
        for x in np.arange(x0+.07,x1,.13):
            if not(1.9<x-3*i<2.6): cyl(.018,.6,ir,(x,3,.3),seg=12);ico(.024,2,ir,(x,3,.61))
        for s in(1.88,2.62): cyl(.03,.64,ir,(s+3*i,3,.32),seg=14)
def molino_techo():
    R=np.random.default_rng(5);cyl(2.7,2.0,pr('8a8071','b5aa97','d5ccb9'),(0,0,1),r2=2.3,seg=90);cono(2.6,1.9,2.0,R,wood('2e2118','5b432e','8b6b4a',1,2));ico(.13,4,wd(0,2),(0,0,3.95));k=wood('3a2819','6b4c30','94714a',0,1.0);k1=wd(1,2);cyl(.13,1.6,k1,(0,-2.4,2.9),(1.5708,0,0),seg=30);cyl(.24,.3,hie(),(0,-3.2,2.9),(1.5708,0,0),seg=36)
    for s in(-1,1):
        box('v',3.2,.11,.11,(s*1.75,-3.2,2.95),k,(0,0,0),.012);tela(min(s*.7,s*3.3),max(s*.7,s*3.3),-3.62,-3.24,lambda X,Y:2.93+.03*np.sin(X*5),lambda X,Y:np.broadcast_to(c_('b8ab8e'),(*X.shape,3)),5+s,amp=.012)
        [box('v',.045,.46,.045,(s*(.72+i*.43),-3.42,2.97),k1,(0,0,0),.005) for i in range(7)];box('v',2.65,.05,.05,(s*2.0,-3.63,2.96),k,(0,0,0),.006)
    box('v',.14,.12,.9,(0,-3.24,3.1),wd(2,2),(0,0,0),.01)
def correr2(ns):
    global PIE
    for i,k in enumerate(ns):
        t=time.time();MU['piedra']=.36
        try:
            reset(26);PIE=pr(*GRIS,moss=.08)
            if k=='molino_techo': molino_techo();fit('edificio_molino_con_techo',PPU,cap=99999)
            else: E_[k](np.random.default_rng(i+3));fit('edificio_vacio_'+k,PPU,cap=99999)
        except Exception: import traceback;traceback.print_exc()
        print('##',k,round(time.time()-t),flush=True)
if __name__=='__main__': correr2(sys.argv[1:] or list(E_)+['molino_techo'])
