from pue import *
SC=lambda:pr('4f4b45','7e786d','a69e90',moss=.08)
def almena(R,x,y,rot,m,w=.27,t=.2,z=1.0): return losa(R,w,t,.26,(x,y,z+.13),m,rot,.02)
def piso(R,L,W,z,m,x0=0,y0=0,c=.3,fn=None):
    box('b',L,W,.05,(x0,y0,z-.06),pr('2e2a25','4b453c','655d51')) if fn is None else None
    n=max(1,round(W/c))
    for j in range(n):
        a=-L/2;y=-W/2+(j+.5)*W/n
        while a<L/2-.02:
            w=min(R.uniform(.26,.46),L/2-a);w=w if L/2-a-w>.14 else L/2-a
            if fn is None or fn(a+w/2,y): losa(R,w-.015,W/n-.015,.07,(x0+a+w/2,y0+y,z+R.uniform(-.006,.006)),m,0,.014)
            a+=w
def borde(R,L,x,y,rot,m,z=1.0,t=.2,merl=True):
    """pretil con almenas"""
    c,s=math.cos(rot),math.sin(rot);n=max(2,round(L/.3));w=L/n
    for i in range(n):
        q=-L/2+(i+.5)*w;p=(x+q*c,y+q*s);losa(R,w-.014,t,.2,(*p,z+.06),m,rot,.016)
        if merl and i%2==0: almena(R,p[0],p[1],rot,m,w-.02,t+.01,z+.13)
def lienzo(R,L,W,m,x=0,y=0,rot=0):
    def f():
        box('n',L-.01,W-.05,1.0,(0,0,.48),m);piso(R,L,W-.4,1.0,m)
        for s in(-1,1): borde(R,L,0,s*(W/2-.1),0,m,1.0,.2,s==1 or True)
    grupo(f,(x,y,0),rot)
def muralla(): R=np.random.default_rng(1);lienzo(R,3.0,1.1,SC());fit('castillo_muralla_recta',430)
def muralla_c(): R=np.random.default_rng(2);lienzo(R,1.2,1.1,SC());fit('castillo_muralla_corta',430)
def esquina():
    R=np.random.default_rng(3);m=SC();box('n',1.1,1.1,1,(0,0,.48),m);piso(R,.95,.95,1,m,.03,-.03);borde(R,1.1,0,.45,0,m);borde(R,.9,-.45,-.1,1.5708,m)
    lienzo(R,1.2,1.1,m,1.15,0);lienzo(R,1.2,1.1,m,0,-1.15,1.5708);fit('castillo_muralla_esquina',400)
def torre_r(nm,techo=0):
    R=np.random.default_rng(4);m=SC();r=1.0;cyl(r,2.0,m,(0,0,1.0),seg=96)
    if techo:
        n=22
        for i in range(n): a=i*6.283/n;losa(R,.28,.2,.2,(1.0*math.cos(a),1.0*math.sin(a),2.0),m,a+1.5708)
        cono(1.16,1.5,2.1,R,None);d=metal('b08a34',.3);cyl(.018,.5,d,(0,0,3.8),seg=10);ico(.05,3,d,(0,0,3.62));tela(.02,.5,-.11,.11,lambda X,Y:3.95+.03*np.sin(X*14),lambda X,Y:np.broadcast_to(c_('6a1512'),(*X.shape,3)),3,n=100,amp=.006)
    else:
        piso(R,2,2,2.0,m,fn=lambda x,y:math.hypot(x,y)<.98);n=22
        for i in range(n):
            a=i*6.283/n;losa(R,.29,.22,.2,(.99*math.cos(a),.99*math.sin(a),2.06),m,a+1.5708)
            if i%2==0: almena(R,.99*math.cos(a),.99*math.sin(a),a+1.5708,m,.28,.23,2.13)
        W=wood(axis=0,sc=1.5);[tabla(R,.42,.1,.05,(.35,.2+i*.105,2.08),mats=[W]) for i in range(4)];ir=metal('35322f');[box('h',.05,.42,.02,(.35+q,.357,2.115),ir) for q in(-.13,.13)];aro(.35,.24,2.13,.04,.009,ir)
    fit(nm,430)
def torre_c(nm,techo=0):
    R=np.random.default_rng(5);m=SC();box('n',1.9,1.9,2,(0,0,.98),m)
    if techo:
        for k in range(4): grupo(lambda:borde(R,2.0,0,.95,0,m,1.95,.2,False),(0,0,0),k*1.5708)
        piramide(2.15,1.35,2.05,box('t',.20,.28,.022,(0,0,-9),pr('23272d','464c55','6e747c',sc=2.5,val=(.55,1.35)),(0,0,0),.006,.004,R),R);ico(.07,3,metal('b08a34',.3),(0,0,3.45))
    else:
        piso(R,1.75,1.75,2.0,m)
        for k in range(4): grupo(lambda:borde(R,2.0-.2,-.1,.9,0,m,2.0),(0,0,0),k*1.5708)
        [almena(R,a*.9,b*.9,0,m,.24,.24,2.13) for a in(-1,1) for b in(-1,1)];W=wood(axis=0,sc=1.5);[tabla(R,.46,.1,.05,(-.35,.2+i*.105,2.08),mats=[W]) for i in range(4)];ir=metal('35322f');[box('h',.05,.42,.02,(-.35+q,.357,2.115),ir) for q in(-.13,.13)]
    fit(nm,430)
def entrada():
    R=np.random.default_rng(6);m=SC()
    for s in(-1,1):
        def f():
            cyl(.72,1.8,m,(0,0,.9),seg=72);piso(R,1.45,1.45,1.8,m,fn=lambda x,y:math.hypot(x,y)<.68);n=16
            for i in range(n):
                a=i*6.283/n;losa(R,.29,.2,.2,(.72*math.cos(a),.72*math.sin(a),1.86),m,a+1.5708)
                if i%2==0: almena(R,.72*math.cos(a),.72*math.sin(a),a+1.5708,m,.27,.21,1.93)
        grupo(f,(s*1.35,0,0))
    lienzo(R,1.35,1.0,m,0,.05);W=[wood(axis=1,sc=1.4),wood('33261b','5f4a36','8f785a',1,1.4)];x=-.52;ir=metal('35322f')
    while x<.5: w=R.uniform(.10,.14);tabla(R,w,1.6,.07,(x+w/2,-1.25,.05),mats=W);x+=w+.006
    for y in(-.65,-1.25,-1.85): box('h',1.1,.07,.03,(0,y,.10),ir,(0,0,0),.008)
    for s in(-1,1): rope([(s*.48,-.45,.9),(s*.48,-1.1,.5),(s*.48,-1.85,.14)],.022,ir)
    for i in range(7): cyl(.022,.5,ir,(-.45+i*.15,-.5,.8),seg=10)
    fit('castillo_puerta_con_puente',330)
def torreon():
    R=np.random.default_rng(7);m=SC();box('n',2.9,2.9,1.6,(0,0,.78),m);piso(R,2.7,2.7,1.6,m,c=.32)
    for k in range(4): grupo(lambda:borde(R,2.1,0,1.4,0,m,1.6),(0,0,0),k*1.5708)
    for a in(-1,1):
        for b in(-1,1):
            def f():
                cyl(.5,2.3,m,(0,0,1.15),seg=64);n=14
                for i in range(n): q=i*6.283/n;losa(R,.23,.17,.18,(.5*math.cos(q),.5*math.sin(q),2.3),m,q+1.5708)
                cono(.62,1.0,2.38,R);ico(.05,3,metal('b08a34',.3),(0,0,3.42))
            grupo(f,(a*1.4,b*1.4,0))
    grupo(lambda:tejado(1.8,1.3,.6,'pizarra',4,.7),(0,0,1.6));fit('castillo_torreon',260,cap=1300)
def alfombra(nm,h,L,W):
    a=lambda X,Y:np.minimum(L/2-np.abs(X),W/2-np.abs(Y));O=c_('a8842f')
    def cf(X,Y):
        d=a(X,Y);C=np.broadcast_to(c_(h),(*X.shape,3)).copy();C[((d>.05)&(d<.09))|((d>.12)&(d<.135))]=O;r=np.abs((X*2.2)%1-.5)/2.2+np.abs(Y)*.9;C[(np.abs(r-.13)<.012)&(d>.16)]=O*.8;C[(r<.045)&(d>.2)]=O;return C
    tela(-L/2,L/2,-W/2,W/2,lambda X,Y:.02+0*X,cf,3,n=700,amp=.006);n=900;R=np.random.default_rng(3);P=np.c_[R.choice([-1,1],n)*L/2,R.uniform(-W/2,W/2,n),np.linspace(.012,.03,n)];d=np.c_[np.sign(P[:,0])*R.uniform(.05,.08,n),R.normal(0,.008,n),0*P[:,0]-.006];b=np.array([0,.0035,0]);quads('f',np.stack([P-b,P+b,P+d+b,P+d-b],1),pal(R,n,['8a6a24','d0ac55']),leafmat(.1));fit(nm,480)
def trono():
    R=np.random.default_rng(8);o=metal('b88a2e',.28,.95);W=wood('2a160c','4d2a16','6f4324',1,1.8);v=colmat2('4a0d10');losa(R,1.3,1.35,.1,(0,0,.05),pr('7d766a','a49c8d','c4bcac'),0,.02);losa(R,1.0,1.05,.1,(0,.05,.14),pr('7d766a','a49c8d','c4bcac'),0,.02);box('s',.62,.6,.3,(0,.02,.34),W);ico(1,5,v,(0,-.01,.5),lambda q:(abs(q.x)**5+abs(q.y)**5+abs(q.z)**2.2)**-.2*(1-.05*max(0,q.z)),(.26,.26,.08))
    box('r',.7,.1,1.0,(0,.37,.72),W);box('r',.74,.05,.05,(0,.37,1.23),o,(0,0,0),.01);[ico(.055,4,o,(x,.37,1.27)) for x in(-.33,0,.33)]
    for s in(-1,1): box('b',.09,.58,.08,(s*.32,.03,.68),W);ico(.06,4,o,(s*.32,-.27,.7));box('b',.05,.5,.02,(s*.32,.05,.73),v,(0,0,0),.008)
    fit('castillo_trono',560)
def catapulta():
    R=np.random.default_rng(9);W=[wood(axis=0,sc=1.3)];V=[wood(axis=1,sc=1.3)];ir=metal('35322f')
    for y in(-.42,.42): tabla(R,2.2,.13,.16,(0,y,.36),mats=W)
    for x in(-1,-.1,.95): tabla(R,.13,.95,.13,(x,0,.36),mats=V)
    for x in(-.75,.75):
        cyl(.04,1.35,W[0],(x,0,.28),(1.5708,0,0),seg=14)
        for y in(-.62,.62): cyl(.28,.09,W[0],(x,y,.28),(1.5708,0,0),seg=48);cyl(.29,.05,ir,(x,y,.28),(1.5708,0,0),seg=48);cyl(.06,.14,ir,(x,y,.28),(1.5708,0,0),seg=20)
    for y in(-.42,.42):
        box('p',.12,.1,.85,(.12,y,.8),wood(axis=2));o=box('d',.75,.08,.09,(-.2,y,.72),W[0],(0,-.85,0))
    tabla(R,.14,1.0,.13,(.12,0,1.22),mats=V);cyl(.09,.8,cuerda(),(-.1,0,.52),(1.5708,0,0),seg=24);box('a',1.65,.1,.1,(-.78,0,.62),W[0],(0,.10,0));cyl(.05,.2,ir,(-1.52,0,.72),seg=12)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.2,location=(-1.62,0,.78));b=bpy.context.object;b.data.materials.append(wood(axis=0,sc=2));[setattr(v.co,'z',v.co.z*.5 if v.co.z<0 else -v.co.z*.3+.0) for v in b.data.vertices];rock(4,.17,pr(*GRIS),(-1.62,0,.90),5);[rock(i+3,.15,pr(*GRIS),(x,y,.1),5) for i,(x,y) in enumerate(((1.5,-.2),(1.45,.15),(1.72,.0)))];fit('castillo_catapulta',430)
def armas():
    R=np.random.default_rng(10);W=wood(axis=0,sc=1.4);a=metal('a7a5a1',.25);o=metal('8a6a2c',.35);box('b',1.5,.3,.08,(0,0,.3),W);box('b',1.5,.06,.06,(0,.14,.6),W);L=wood(axis=1,sc=1.5)
    for i,x in enumerate((-.6,-.38,-.16,.08,.32,.58)):
        z=.72
        if i%3==0: box('h',.055,.85,.018,(x,-.02,z),a,(0,0,.03),.008);box('g',.2,.035,.035,(x,.41,z),o);cyl(.018,.18,L,(x-.01,.51,z),(1.5708,0,0),seg=12);ico(.03,3,o,(x-.01,.61,z))
        elif i%3==1: cyl(.017,1.35,L,(x,0,z),(1.5708,0,0),seg=12);cyl(.045,.2,a,(x,-.76,z),(1.5708,0,0),r2=.002,seg=4,smooth=False)
        else: cyl(.02,.95,L,(x,.05,z),(1.5708,0,0),seg=12);[ico(.1,4,a,(x+s*.09,-.36,z),lambda v:1 if abs(v.y)<.8 else .9,(1,.95,.14)) for s in(-1,1)];box('c',.05,.13,.05,(x,-.36,z),o)
    fit('castillo_estante_armas',560)
def escudo():
    n=260;x=np.linspace(-.42,.42,n);y=np.linspace(-.55,.5,n);X,Y=np.meshgrid(x,y);e=np.where(Y>-.02,.38,.38*np.sqrt(np.clip(1-((Y+.02)/-.50)**2,0,1))**1.0);d=np.minimum(e-np.abs(X),.46-Y);Z=.17-.45*X**2-.12*Y**2+.02*(d<.035);C=np.where((np.abs(X)<.045)[...,None]|(np.abs(Y-.08)<.045)[...,None],c_('c9a03c'),np.where((X*(Y-.08)>0)[...,None],c_('7a1410'),c_('1c2f5a')));C=np.where((d<.035)[...,None],c_('8d8b87'),C);C=C*(1+.1*nz((n,n),7,3)+.06*nz((n,n),1.5,4))[...,None].clip(.5,1.4);m=colmat(.32,.2,30,.6);m.node_tree.nodes['Principled BSDF' if 'Principled BSDF' in m.node_tree.nodes else m.node_tree.nodes.keys()[1]].inputs['Metallic'].default_value=.35;grid(X,Y,Z,C,m,d>0);ico(.07,4,metal('b08a34',.3),(0,.08,.18),None,(1,1,.6));fit('castillo_escudo',620)
def mesar():
    R=np.random.default_rng(11);W=wood('2f1a0e','573219','7d4d29',2,1.2);cyl(1.0,.08,wood('2f1a0e','573219','7d4d29',0,1.0),(0,0,.6),seg=96);aro(0,0,.61,1.0,.035,metal('8a6a2c',.35))
    m=.44;n=300;X,Y=np.meshgrid(np.linspace(-.62,.62,n),np.linspace(-m,m,n));h=nz((n,n),28,3)+.35*nz((n,n),7,4);co=np.abs(h-.1)<.045;C=lerp(c_('a48a5c'),c_('d3bd8d'),(.5+.12*nz((n,n),16,5)).clip(0,1));C=np.where((h>.1)[...,None],C*.86,C);C=np.where(co[...,None],c_('4a3018'),C);r=np.abs(nz((n,n),40,9))<.03;C=np.where((r&(h>.1))[...,None],c_('7a1c12'),C);grid(X,Y,.655+.01*nz((n,n),40,6),C,colmat(.9));k=[M('p').base(q,.4).m for q in('7a1410','1c2f5a')]
    for i in range(9): x,y=R.uniform(-.5,.5),R.uniform(-.33,.33);cyl(.026,.03,k[i%2],(x,y,.68),seg=20);cyl(.014,.05,k[i%2],(x,y,.71),r2=.008,seg=16);ico(.016,3,k[i%2],(x,y,.745))
    vela(R,-.78,.1,.64,.12);vela(R,.75,-.25,.64,.09)
    for i in range(8):
        a=i*.7854;grupo(lambda:(box('s',.4,.36,.05,(0,0,.38),wood(axis=0,sc=1.8)),box('r',.42,.05,.5,(0,.2,.58),wood(axis=0,sc=1.8))),(1.33*math.cos(a),1.33*math.sin(a),0),a-1.5708)
    fit('castillo_mesa_de_guerra',400,[(-.78,.1,.4,'ffa040',.3),(.75,-.25,.4,'ffa040',.3)])
def estatua():
    R=np.random.default_rng(12);m=pr('5f5a51','8f887a','b8b0a0',sc=2);losa(R,.95,.95,.25,(0,0,.12),m,0,.03);losa(R,.75,.75,.3,(0,0,.38),m,0,.03);cyl(.26,.9,m,(0,0,.95),r2=.2,seg=40);ico(1,5,m,(0,0,1.45),lambda v:1+.05*noise.noise(v*4),(.31,.17,.16));ico(.125,5,m,(0,-.01,1.72),None,(1,1.12,1.1));aro(0,-.01,1.74,.128,.014,m);box('c',.02,.26,.05,(0,0,1.86),m)
    for s in(-1,1): ico(1,4,m,(s*.29,-.01,1.47),None,(.105,.12,.11));rope([(s*.30,0,1.4),(s*.31,-.12,1.2),(s*.06,-.30,1.15)],.055,m)
    box('e',.05,.03,.95,(0,-.33,.85),m);box('g',.28,.05,.04,(0,-.33,1.24),m);cyl(.022,.2,m,(0,-.33,1.34),seg=12);fit('castillo_estatua',560)
J=dict(muralla=muralla,corta=muralla_c,esquina=esquina,tr=lambda:torre_r('castillo_torre_redonda'),trt=lambda:torre_r('castillo_torre_redonda_techo',1),tc=lambda:torre_c('castillo_torre_cuadrada'),tct=lambda:torre_c('castillo_torre_cuadrada_techo',1),entrada=entrada,torreon=torreon,alfr=lambda:alfombra('castillo_alfombra_roja','5a0f12',2.6,.95),alfa=lambda:alfombra('castillo_alfombra_azul','152a50',1.8,1.2),trono=trono,catapulta=catapulta,armas=armas,escudo=escudo,mesar=mesar,estatua=estatua)
if __name__=='__main__': correr(J)
