from hoja import *
h=.6;P2=math.pi/2
# ---------- materiales: rec(R,x,y,L,rot), arc(R,cx,cy,r,a0,a1), nudo(R,x,y)
def W_(x,y,rot,a,b): c,s=math.cos(rot),math.sin(rot);return(x+a*c-b*s,y+a*s+b*c)
class Bloq:
    puerta='madera'
    def __init__(s,T,filas,bw,m,base,alt=.16): s.T,s.f,s.bw,s._m,s._b,s.alt=T,filas,bw,m,base,alt
    m=lambda s:mt('m',s._m);b=lambda s:mt('b',s._b)
    def rec(s,R,x,y,L,rot):
        T=s.T;box('i',L,T-.05,h-.06,(x,y,h/2-.05),s.b(),(0,0,rot),.004)
        for j in range(s.f):
            a=-L/2;off=(-T/2+(j+.5)*T/s.f);pr1=True
            while a<L/2-.01:
                w=R.uniform(*s.bw)*(R.uniform(.5,.9) if pr1 and j%2 else 1);pr1=False;w=min(w,L/2-a);w=w if L/2-a-w>s.bw[0]*.45 else L/2-a
                losa(R,w-.013,T/s.f-.013,s.alt,(*W_(x,y,rot,a+w/2,off+R.normal(0,.003)),h-s.alt/2+R.uniform(-.014,.014)),s.m(),rot,.016,.006,None,.008);a+=w
    def arc(s,R,cx,cy,r,a0,a1):
        T=s.T;sector(r-T/2+.02,r+T/2-.02,a0,a1,0,h-.07,s.b(),cx,cy)
        for j in range(s.f):
            rr=r-T/2+(j+.5)*T/s.f;n=max(2,round((a1-a0)*rr/np.mean(s.bw)));cu=np.linspace(a0,a1,n+1)
            if j%2: cu=np.concatenate([[a0],(cu[:-1]+cu[1:])/2,[a1]])
            for p,q in zip(cu[:-1],cu[1:]): z=R.uniform(-.014,.014);o=sector(rr-T/s.f/2+.0065,rr+T/s.f/2-.0065,p+.0065/rr,q-.0065/rr,h-s.alt+z,h+z,s.m(),cx,cy,6,.016);o.color=(*R.random(3),1)
    def nudo(s,R,x,y):
        T=s.T;box('i',T,T,h-.06,(x,y,h/2-.05),s.b(),(0,0,0),.004);k=2 if T>.5 else 1
        for i in range(k):
            for j in range(k): losa(R,T/k-.013,T/k-.013,s.alt+.02,(x+(i-(k-1)/2)*T/k,y+(j-(k-1)/2)*T/k,h-s.alt/2+.01),s.m(),0,.018,.006,None,.008)
class Yeso:
    T=.24;puerta='madera'
    a=lambda s:mt('ye',lambda:yes_('a39880','c2b89f','d6cdb6'));v=lambda s:mt('vi',lambda:wd(0,1.1,1))
    def rec(s,R,x,y,L,rot): box('y',L,s.T,h,(x,y,h/2),s.a(),(0,0,rot),.006);box('v',L-.004,s.T*.46,.06,(x,y,h+.01),s.v(),(0,0,rot),.01,.003,R)
    def arc(s,R,cx,cy,r,a0,a1): sector(r-s.T/2,r+s.T/2,a0,a1,0,h,s.a(),cx,cy);sector(r-s.T*.23,r+s.T*.23,a0+.004,a1-.004,h-.02,h+.04,s.v(),cx,cy)
    def nudo(s,R,x,y): box('n',s.T+.02,s.T+.02,h+.05,(x,y,h/2+.03),mt('vz',lambda:wd(1,1.6,1)),(0,0,0),.015)
def yes_(a,b,c):
    m=M('ad');v=m.n('ShaderNodeNewGeometry').outputs['Position'];m.base(m.ramp(m.noise(v,2,10,.65),[(.3,a),(.5,b),(.7,c)]),.95).bump(m.noise(v,18,8),.35,.012);return m.m
class Adobe(Yeso):
    T=.32
    a=lambda s:mt('ye',lambda:yes_('8f7350','b89a72','d3ba92'))
    def rec(s,R,x,y,L,rot): box('y',L+.0,s.T,h,(x,y,h/2),s.a(),(0,0,rot),.05)
    def arc(s,R,cx,cy,r,a0,a1): sector(r-s.T/2,r+s.T/2,a0,a1,0,h,s.a(),cx,cy,None,.045)
    def nudo(s,R,x,y): box('n',s.T+.03,s.T+.03,h+.015,(x,y,h/2),s.a(),(0,0,0),.05)
class Tronco:
    T=.26;puerta='madera'
    k=lambda s:mt('tr',lambda:wood('32261b','66503a','94785a',2,1.2))
    def rec(s,R,x,y,L,rot): cyl(s.T/2,L-.004,s.k(),(x,y,h-s.T/2),(P2,0,rot+P2),seg=28);box('b',L,s.T*.7,h-s.T/2,(x,y,(h-s.T/2)/2),s.k(),(0,0,rot),.004)
    def arc(s,R,cx,cy,r,a0,a1):
        n=max(3,round((a1-a0)*r/.42));d_=(a1-a0)/n
        for i in range(n): a=a0+(i+.5)*d_;cyl(s.T/2,2*r*math.tan(d_/2)+.05,s.k(),(cx+r*math.cos(a),cy+r*math.sin(a),h-s.T/2),(P2,0,a+math.pi),seg=28)
    def nudo(s,R,x,y): cyl(.165,h+.06,s.k(),(x,y,h/2+.03),seg=36);cyl(.145,.008,mt('an',anillos),(x,y,h+.062),seg=36)
class Empal:
    T=.2;puerta='madera'
    def k(s,i): return mt('e%d'%i,lambda:wood(*[('32261b','66503a','94785a'),('3a2c1e','75593c','a38660'),('2b221a','574636','826c52')][i],2,1.6))
    def est(s,R,x,y): r=.078*R.uniform(.92,1.06);t=(R.normal(0,.03),R.normal(0,.03),R.uniform(0,6));cyl(r,h,s.k(R.integers(3)),(x,y,h/2),t,seg=18);cyl(r,.2,s.k(R.integers(3)),(x,y,h+.09),t,r2=.006,seg=18)
    def rec(s,R,x,y,L,rot):
        n=max(1,round(L/.1667));[s.est(R,*W_(x,y,rot,-L/2+(i+.5)*L/n,0)) for i in range(n)];box('t',L,.05,.07,(*W_(x,y,rot,0,-.10),h*.75),s.k(0),(0,0,rot),.01)
    def arc(s,R,cx,cy,r,a0,a1):
        n=round((a1-a0)*r/.1667);[s.est(R,cx+r*math.cos(a0+(i+.5)*(a1-a0)/n),cy+r*math.sin(a0+(i+.5)*(a1-a0)/n)) for i in range(n)];sector(r-.125,r-.075,a0,a1,h*.7,h*.8,s.k(0),cx,cy)
    def nudo(s,R,x,y): cyl(.13,h+.1,s.k(1),(x,y,h/2+.05),seg=24);cyl(.13,.2,s.k(1),(x,y,h+.2),r2=.01,seg=24)
class Nave:
    T=.32;puerta='nave'
    def __init__(s,luz='2a9bff',claro=('8d949b','b3bac0','d0d5d9')): s.l,s.cl=luz,claro
    p=lambda s:mt('np',lambda:chapa(*s.cl));o=lambda s:mt('no',lambda:chapa('22262b','33393f','474e55'));z=lambda s:mt('nz',lambda:neon(s.l))
    def rec(s,R,x,y,L,rot):
        T=s.T;box('i',L,T-.02,h-.04,(x,y,h/2-.02),s.o(),(0,0,rot),.003);n=max(1,round(L/.375))
        for i in range(n):
            for q in(-1,1): box('p',L/n-.014,T*.36,.07,(*W_(x,y,rot,-L/2+(i+.5)*L/n,q*T*.31),h-.02),s.p(),(0,0,rot),.012)
        box('z',L,.028,.02,(x,y,h-.03),s.z(),(0,0,rot),.002)
    def arc(s,R,cx,cy,r,a0,a1):
        T=s.T;sector(r-T/2+.01,r+T/2-.01,a0,a1,0,h-.04,s.o(),cx,cy,None,.003);n=max(2,round((a1-a0)*r/.375))
        for i in range(n):
            p,q=a0+i*(a1-a0)/n,a0+(i+1)*(a1-a0)/n
            for g in(-1,1): e=r+g*T*.31;sector(e-T*.18,e+T*.18,p+.007/e,q-.007/e,h-.055,h+.015,s.p(),cx,cy,8,.012)
        sector(r-.014,r+.014,a0,a1,h-.05,h-.02,s.z(),cx,cy,None,.002)
    def nudo(s,R,x,y): T=s.T;box('n',T,T,h+.02,(x,y,h/2),s.o(),(0,0,0),.01);box('n',T-.03,T-.03,.05,(x,y,h+.02),s.p(),(0,0,0),.02);cyl(.055,.02,s.z(),(x,y,h+.045),seg=32);aro(x,y,h+.045,.066,.009,s.o())
def chapa(a,b,c,r=.38,me=.55):
    m=M('ch');v=m.n('ShaderNodeNewGeometry').outputs['Position'];g=m.noise(v,3,8,.6);m.base(m.mix(.35,m.ramp(m.noise(v,1.3,6,.6),[(.3,a),(.5,b),(.7,c)]),m.ramp(m.noise(v,16,8,.75),[(.36,(.35,.35,.35)),(.6,(1,1,1))]),'MULTIPLY'),r);m.p.inputs['Metallic'].default_value=me;return m.m
def neon(h_,e=1.6):
    m=M('ne');m.base(h_,.4);m.p.inputs['Emission Color'].default_value=(*S(h_),1);m.p.inputs['Emission Strength'].default_value=e;return m.m
# rocas compartidas
def rocalib(R0=7,mats=None,n=26,sub=4):
    def f():
        ms=mats or [lambda:pr(*CUEVA_,moss=.05,sc=1.2),lambda:pr('2b2723','4a4037','6e6354',sc=1.1),lambda:pr('38302a','5f5346','857664',sc=1.3)];ms=[mt('rq%d'%i,q) for i,q in enumerate(ms)];L=[]
        for i in range(n): o=rock(R0*100+i,1,ms[i%len(ms)],(-90,0,0),sub);L.append(o)
        return L
    return mt('rocas',f)
CUEVA_=('2f2923','544a3f','7a6d5d')
def piedra(R,x,y,z,r,L=None): L=L or rocalib();o=inst(L[R.integers(len(L))],(x,y,z),(R.normal(0,.25),R.normal(0,.25),R.uniform(0,6.28)),r);o.color=(*R.random(3),1);return o
class Roca:
    T=.8;puerta=None
    def borde(s,k,x,y):
        """mismo grupo de rocas en cada union, para que el corte coincida"""
        R=np.random.default_rng(77 if k=='h' else 78)
        for i in range(13):
            q=-.34+.68*(i+.5)/13;e=1-abs(q)/.42;a,b=(R.normal(0,.05),q+R.normal(0,.02)) if k=='h' else(q+R.normal(0,.02),R.normal(0,.05));piedra(R,x+a,y+b,.05+.42*e+R.uniform(0,.05),R.uniform(.12,.18)*(.72+.45*e))
    def pts(s,R,f,L):
        n=round(L*44)
        for i in range(n):
            q=R.uniform(-.36,.36);e=1-abs(q)/.42;x,y=f((i+R.random())/n,q);yield x,y,.05+.42*e+R.uniform(0,.06),R.uniform(.105,.175)*(.72+.45*e)
        for i in range(round(L*8)):
            x,y=f(R.random(),R.choice([-1,1])*(.38+abs(R.normal(0,.04))));yield x,y,.02,R.uniform(.02,.05)
    def rec(s,R,x,y,L,rot): s.lim=getattr(s,'lim',None);[piedra(R,*p) for p in s.pts(R,lambda u,q:W_(x,y,rot,(u-.5)*(L-.12),q),L) if s.ok(p)]
    def arc(s,R,cx,cy,r,a0,a1): [piedra(R,*p) for p in s.pts(R,lambda u,q:(cx+(r+q)*math.cos(a0+(a1-a0)*(.03+.94*u)),cy+(r+q)*math.sin(a0+(a1-a0)*(.03+.94*u))),(a1-a0)*r) if s.ok(p)]
    def nudo(s,R,x,y): [piedra(R,x+R.normal(0,.15),y+R.normal(0,.15),.40+R.uniform(0,.1),R.uniform(.12,.18)) for i in range(9)]
    w2=(.75,.75)
    def ok(s,p): return abs(p[0])+p[3]<s.w2[0]+.02 and abs(p[1])+p[3]<s.w2[1]+.02 if s.w2 else True
class Seto:
    T=.6;puerta=None
    def hoj(s,R,f,L,ex=0):
        n=round(L*5200);u=R.random(n);q=R.uniform(-1,1,n);q=np.sign(q)*np.abs(q)**.8*.30;z=.6*np.sqrt(np.clip(1-(q/.33)**2,0,1));b=np.array([noise.noise(Vector((a*L*3+s.k,c*5,1.7))) for a,c in zip(u,q)]);w=np.sin(np.pi*u.clip(0,1))**.4;q=q*(1+.35*b*w);z=z*(1+.18*b*w)+R.uniform(-.05,.03,n)
        X,Y=f(u,q);P=np.c_[X,Y,z];nn=np.c_[R.normal(0,.5,(n,2)),np.full(n,.8)];leaves(P,nn,.065,R,pal(R,n,['24401a','3f6426','6d9040'])*(.7+.5*(z/.6))[:,None]*(1+.5*b)[:,None],mt('ho',lambda:leafmat(.3)),.6);s.k+=7
    k=0
    def rec(s,R,x,y,L,rot):
        c,t=math.cos(rot),math.sin(rot);s.hoj(R,lambda u,q:(x+(u-.5)*L*c-q*t,y+(u-.5)*L*t+q*c),L);box('n',L,.42,.42,(x,y,.21),mt('nu',lambda:M('n').base('0f180a',1).m),(0,0,rot),.02)
    def arc(s,R,cx,cy,r,a0,a1): s.hoj(R,lambda u,q:(cx+(r+q)*np.cos(a0+(a1-a0)*u),cy+(r+q)*np.sin(a0+(a1-a0)*u)),(a1-a0)*r);sector(r-.21,r+.21,a0,a1,0,.42,mt('nu',lambda:M('n').base('0f180a',1).m),cx,cy)
    def nudo(s,R,x,y): s.hoj(R,lambda u,q:(x+(u-.5)*.5,y+q),.5)
MAT={
'piedra':lambda:Bloq(.36,2,(.24,.42),lambda:pr(*GRIS,moss=.12),lambda:pr('2e2a25','4b453c','655d51')),
'castillo':lambda:Bloq(.6,3,(.28,.46),lambda:pr('4f4b45','7e786d','a69e90',moss=.08),lambda:pr('2e2a25','4b453c','655d51')),
'ladrillo':lambda:Bloq(.32,3,(.2,.24),lambda:pr('5a2417','8c4028','ad6243',sc=2.5,val=(.6,1.3)),lambda:pr('6b655a','8f877a','aaa294'),.1),
'marmol':lambda:Bloq(.4,2,(.4,.62),lambda:pr('a8a196','cfc8bb','ebe6dc',sc=1.0,rough=.45,val=(.9,1.1)),lambda:pr('8a8478','a8a195','c4bdb0')),
'yeso':Yeso,'troncos':Tronco,'adobe':Adobe,'empalizada':Empal,'roca':Roca,'seto':Seto,'nave':Nave,
'nave_oscura':lambda:Nave('ff3020',('2f3338','454b52','5c636b'))}
DIR={'derecha':(1,0,0),'arriba':(0,1,P2),'izquierda':(-1,0,math.pi),'abajo':(0,-1,-P2)}
def puerta(R,m,k,T,rot):
    """k: puerta cerrada, paso abierto, ventana; ancho .9"""
    w=.9
    def f():
        if m.puerta=='nave':
            o,p,z=m.o(),m.p(),m.z();[box('j',.07,T+.05,h+.04,(s*(w/2-.035),0,h/2+.02),o,(0,0,0),.012) for s in(-1,1)];box('u',w-.14,T*.8,.03,(0,0,.015),o,(0,0,0),.004)
            if k=='puerta_cerrada': [box('d',(w-.15)/2-.004,T*.42,h-.08,(s*(w-.14)/4,0,h/2-.04),p,(0,0,0),.012) for s in(-1,1)];[box('z',.025,T*.44,.01,(s*.05,0,h-.075),z,(0,0,0),.002) for s in(-1,1)]
            if k=='ventana': box('s',w-.14,T*.9,.3,(0,0,.15),o);g=mt('vd',lambda:vid('4a90b8'));box('g',w-.14,.06,.24,(0,0,.42),g,(0,0,0),.004);[box('m',w-.14,.03,.03,(0,s*T*.35,.32),p) for s in(-1,1)]
            return
        v1=mt('dj',lambda:wd(1,2,1));v0=mt('d0',lambda:wd(0,1.6));[box('j',.09,T+.05,h+.02,(s*(w/2-.045),0,h/2+.01),v1,(0,0,0),.01) for s in(-1,1)]
        if k!='ventana': tabla(R,w-.18,T,.04,(0,0,.02),mats=[v0])
        if k=='puerta_cerrada':
            box('t',w-.19,.075,h-.06,(0,0,h/2-.02),v0,(0,0,0),.008);ir=mt('hi',hie);[box('h',.05,.10,.02,(x,0,h-.045),ir,(0,0,0),.006) for x in(-.25,.25)];[aro(.18,s*.06,h-.07,.03,.007,ir,(1.2*s,0,0)) for s in(-1,1)]
        if k=='ventana':
            box('s',w-.18,T+.03,.30,(0,0,.15),m.m() if isinstance(m,Bloq) else mt('ye',lambda:yes_('a39880','c2b89f','d6cdb6')) if not isinstance(m,Adobe) else m.a());g=mt('vd',lambda:vid('9fc4cc'));box('g',w-.2,.03,.2,(0,0,.42),g,(0,0,0),.002);[box('m',.035,.06,.24,(-.33+i*.22,0,.42),v1,(0,0,0),.004) for i in range(4)];[box('m',w-.18,.045,.05,(0,z*T/2,.33),v0,(0,0,0),.006) for z in(-1,1)]
    grupo(f,(0,0,0),rot)
def vid(c): g=M('g').base(c,.05);g.p.inputs['Coat Weight'].default_value=1;return g.m
def piezas(nm):
    m=MAT[nm]();T=m.T;B=1.5;o=[];cz=nm=='roca'
    def add(n,w,h_,f): o.append((f'muro_{nm}_{n}',w,h_,f))
    def con(ds,w=.75,hh=.75):
        if cz:
            for d in ds: x,y,_=DIR[d];m.borde('h' if x else 'v',x*w,y*hh)
    def brazos(ds,nudo=True):
        def f(R):
            m.w2=(.75,.75)
            if len(ds)==2 and set(ds) in({'izquierda','derecha'},{'arriba','abajo'}): m.rec(R,0,0,B,0 if 'derecha' in ds else P2)
            else:
                t=T/2 if not(cz or nm=='seto') else .0
                for d in ds: x,y,r=DIR[d];L=.75-t;m.rec(R,x*(t+L/2),y*(t+L/2),L,r)
                m.nudo(R,0,0)
            con(ds)
        return f
    H=('izquierda','derecha');V=('arriba','abajo')
    add('recto_horizontal',B,B,brazos(H));add('recto_vertical',B,B,brazos(V))
    for k in(2,4):
        def fh(R,k=k): m.w2=(.75*k,.75);m.rec(R,0,0,B*k,0);con(H,.75*k)
        def fv(R,k=k): m.w2=(.75,.75*k);m.rec(R,0,0,B*k,P2);con(V,.75,.75*k)
        add(f'horizontal_largo_{k}',B*k,B,fh);add(f'vertical_largo_{k}',B,B*k,fv)
    for a in V:
        for b in H: add(f'esquina_{a}_{b}',B,B,brazos((a,b)))
    for d in DIR: add(f'T_{d}',B,B,brazos(tuple(q for q in DIR if q!={'arriba':'abajo','abajo':'arriba','derecha':'izquierda','izquierda':'derecha'}[d])))
    add('cruz',B,B,brazos(tuple(DIR)))
    for d in DIR: add(f'final_{d}',B,B,brazos((d,)))
    add('pilar',B,B,lambda R:m.nudo(R,0,0))
    for a in V:
        for b in H:
            sx=1 if b=='derecha' else -1;sy=1 if a=='arriba' else -1;ang={(1,1):math.pi,(-1,1):-P2,(1,-1):P2,(-1,-1):0}[(sx,sy)]
            def ch(R,sx=sx,sy=sy,a=a,b=b):
                m.w2=(.75,.75);m.rec(R,sx*.375,sy*.375,(1.0607 if cz else 1.0607+T*1.1),math.atan2(-sy,sx) if True else 0);con((a,b))
            def cu(R,sx=sx,sy=sy,ang=ang,a=a,b=b): m.w2=(.75,.75);m.arc(R,sx*.75,sy*.75,.75,ang,ang+P2);con((a,b))
            def cg(R,sx=sx,sy=sy,ang=ang):
                m.w2=(1.5,1.5);m.arc(R,sx*1.5,sy*1.5,2.25,ang,ang+P2)
                if cz: m.borde('v',-sx*.75,sy*1.5);m.borde('h',sx*1.5,-sy*.75)
            add(f'diagonal_{a}_{b}',B,B,ch);add(f'curva_{a}_{b}',B,B,cu);add(f'curva_grande_{a}_{b}',B*2,B*2,cg)
    if m.puerta:
        for k in('puerta_cerrada','paso_abierto')+(() if nm=='empalizada' else('ventana',)):
            for n,r in(('horizontal',0),('vertical',P2)):
                def pu(R,k=k,r=r): c,s=math.cos(r),math.sin(r);[m.rec(R,q*.6*c,q*.6*s,.3,r) for q in(-1,1)];puerta(R,m,k,T,r)
                add(f'{k}_{n}',B,B,pu)
    if nm in('piedra','castillo','ladrillo','marmol','adobe','yeso','troncos'):
        for n,r in(('horizontal',0),('vertical',P2)):
            def ro(R,r=r):
                c,s=math.cos(r),math.sin(r);[m.rec(R,q*(.75-l/2)*c,q*(.75-l/2)*s,l,r) for q,l in((-1,.42),(1,.33))];mm=m.m() if isinstance(m,Bloq) else m.a() if isinstance(m,Yeso) else m.k()
                for i in range(20): a,b=R.uniform(-.38,.45),R.normal(0,T*.42);losa(R,R.uniform(.05,.15),R.uniform(.05,.12),R.uniform(.04,.09),(a*c-b*s,a*s+b*c,.04+R.uniform(0,.06)),mm,R.uniform(0,3),.012,.012,None,.25)
            add(f'roto_{n}',B,B,ro)
    return o
if __name__=='__main__':
    for nm in(sys.argv[1:] or MAT):
        t=time.time()
        try: L=piezas(nm);hoja(L,spp=36,ancho=17,mar=1.0 if nm in('castillo','seto','roca') else .36,seed=len(nm),pre=rocalib if nm=='roca' else None)
        except Exception: import traceback;traceback.print_exc()
        print('##',nm,round(time.time()-t),flush=True)
