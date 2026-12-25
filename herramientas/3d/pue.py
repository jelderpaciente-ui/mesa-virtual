from maz import *
def loopm(r=.09,l=.34):
    n,k=6,18;a=np.linspace(0,math.pi,k);t=np.linspace(-l/2,l/2,n);A,T=np.meshgrid(a,t);return grid(np.cos(A)*r*(1+.12*(T/l)),T,np.sin(A)*r*.8,np.ones((n,k,3)),pr('6e2c17','a34b2a','c4754c',sc=3,val=(.55,1.3)))
def tejado(L,W,H,tipo,seed=1,z0=1.2):
    """dos aguas, cumbrera en X; L largo, W ancho total"""
    R=np.random.default_rng(seed);sl=math.hypot(W/2,H);an=math.atan2(H,W/2)
    box('int',L-.12,W-.25,z0,(0,0,z0/2),pr('6b5d47','9c8b6c','bfae8e'));K=wood('2a1c12','4d3522','6f5033',0,1.4)
    for s in(-1,1):
        def P(u,d,up=0): # u en X, d distancia desde cumbrera
            return(u,s*(d*math.cos(an)+up*math.sin(an)),z0+H-d*math.sin(an)+up*math.cos(an))
        box('base',L-.02,sl,.05,P(0,sl/2,-.04),K,(-s*an,0,0),.01)
        if tipo=='paja':
            n=int(L*sl*15000);u=R.uniform(-L/2,L/2,n);d=R.uniform(-.02,sl,n);dl=np.round(d/.24)*.24;up=.05+.03*((d%.24)/.24)+R.uniform(0,.025,n);q=np.array([u,s*(d*math.cos(an)+up*math.sin(an)),z0+H-d*math.sin(an)+up*math.cos(an)]).T;l=R.uniform(.08,.2,n)[:,None];a=R.normal(0,.16,n);dr=np.c_[np.sin(a),s*np.cos(a)*math.cos(an),-np.cos(a)*math.sin(an)+R.uniform(-.02,.12,n)];b=np.array([.004,0,0]);c=pal(R,n,['5a4422','8d6f3a','bfa05e'],.2)*(.72+.5*((d%.24)/.24))[:,None];quads('pj',np.stack([q-b,q+b,q+dr*l+b,q+dr*l-b],1),c,leafmat(.1));box('ba',L,sl,.05,P(0,sl/2,.02),colmat2('6b5128'),(-s*an,0,0),.02)
        else:
            if tipo=='teja': t=loopm();dx,dy=.185,.27
            elif tipo=='pizarra': t=box('t',.20,.30,.022,(0,0,-9),pr('23272d','464c55','6e747c',sc=2.5,val=(.55,1.35)),(0,0,0),.006,.004,R);dx,dy=.205,.20
            else: t=box('t',.15,.42,.028,(0,0,-9),wood('2e2118','5b432e','8b6b4a',1,2),(0,0,0),.006,.004,R);dx,dy=.155,.26
            nr=int(sl/dy)+1
            for j in range(nr):
                nx=int(L/dx)
                for i in range(nx+1):
                    u=-L/2+(i+(.5*(j%2) if tipo!='teja' else 0))*dx+dx*.2+R.normal(0,.004)
                    if u>L/2: continue
                    d=min((j+.5)*dy,sl-.02);inst(t,P(u,d,.03),(-s*(an-.07),R.normal(0,.02),R.normal(0,.03) if tipo!='teja' else R.normal(0,.015)),1,R)
            bpy.data.objects.remove(t)
    if tipo=='paja':
        n=int(L*9000);a=R.uniform(-1.3,1.3,n);u=R.uniform(-L/2,L/2,n);r=.11;q=np.c_[u,r*np.sin(a),z0+H+.03+r*np.cos(a)*.7];d=np.c_[R.normal(0,.03,n),np.cos(a)*np.sign(a)*.10,-np.abs(np.sin(a))*.07];b=np.array([.004,0,0]);quads('cu',np.stack([q-b,q+b,q+d+b,q+d-b],1),pal(R,n,['6a5128','a08046','c9ab6a'],.2),leafmat(.1))
        for x in np.arange(-L/2+.12,L/2,.24): rope([(x,-.17,z0+H-.02),(x,0,z0+H+.13),(x,.17,z0+H-.02)],.011,cuerda())
    else:
        m=pr('6e2c17','a34b2a','c4754c',sc=3) if tipo=='teja' else(pr('23272d','464c55','6e747c') if tipo=='pizarra' else K);x=-L/2+.13
        while x<L/2: o=cyl(.085,.27,m,(x,0,z0+H+.03),(0,1.5708,0),r2=.078,seg=20);col(o,R);x+=.25
def chimenea(x,y,z,seed=3):
    R=np.random.default_rng(seed);m=pr(*GRIS);box('c',.3,.3,z-.03,(x,y,(z-.03)/2),m);
    for i,(a,b,w,h) in enumerate(((-.12,.0,.13,.38),(.12,0,.13,.38),(0,.13,.13,.13),(0,-.13,.13,.13))): losa(R,w,h,.12,(x+a,y+b,z+.05),m)
    box('h',.13,.13,.02,(x,y,z+.03),colmat2('070605'))
def casa(nm,L,W,H,t,seed=1,ch=(.7,.3)):
    tejado(L,W,H,t,seed);chimenea(ch[0]*L/2,ch[1]*W/2,1.2+H+.12);fit(nm,330,cap=1400)
def casaL(nm,t,seed=2):
    grupo(lambda:tejado(3.6,2.0,.95,t,seed),(0,0,0));grupo(lambda:tejado(2.3,1.7,.80,t,seed+1),(.85,-1.15,0),1.5708);chimenea(-1.2,.32,2.2);fit(nm,300,cap=1500)
def taberna():
    grupo(lambda:tejado(4.0,2.3,1.05,'teja',5),(0,0,0));grupo(lambda:tejado(1.9,1.3,.62,'teja',6),(-1.1,-1.25,0),1.5708);grupo(lambda:tejado(1.9,1.3,.62,'teja',7),(1.1,-1.25,0),1.5708);chimenea(1.5,.4,2.3);chimenea(-1.4,.45,2.3,9);fit('pueblo_taberna_grande',300,cap=1500)
def iglesia():
    tejado(3.6,1.7,1.2,'pizarra',4);R=np.random.default_rng(3);m=pr(*GRIS)
    def torre():
        box('t',1.25,1.25,2.6,(0,0,1.3),m)
        t=box('t',.2,.28,.022,(0,0,-9),pr('23272d','464c55','6e747c',sc=2.5,val=(.55,1.35)),(0,0,0),.006,.004,R)
        piramide(1.38,1.5,2.6,t,R);d=metal('b08a34',.3);box('x',.05,.42,.05,(0,0,4.15),d,(0,0,0),.01);box('x',.28,.05,.05,(0,.07,4.15),d,(0,0,0),.01)
    grupo(torre,(-2.1,0,0));fit('pueblo_iglesia',300,cap=1500)
def piramide(W,H,z,t,R,dx=.205,dy=.2):
    sl=math.hypot(W/2,H);an=math.atan2(H,W/2)
    for k in range(4):
        def f():
            n=int(sl/dy)+1
            for j in range(n):
                d=min((j+.5)*dy,sl-.02);w=W*d/sl;nx=max(1,round(w/dx))
                for i in range(nx): inst(t,((i-(nx-1)/2)*w/nx,d*math.cos(an)+.03*math.sin(an),z+H-d*math.sin(an)+.03*math.cos(an)),(-(an-.07),0,R.normal(0,.03)),(max(.3,w/nx/dx),1,1),R)
        grupo(f,(0,0,0),k*1.5708)
    bpy.data.objects.remove(t);bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=W/2*1.414,radius2=0,depth=H,location=(0,0,z+H/2-.03),rotation=(0,0,.7854));bpy.context.object.data.materials.append(colmat2('15171a'))
def cono(r,H,z,R,mat=None,n0=None,bajo=0):
    t=box('t',.17,.30,.022,(0,0,-9),mat or pr('23272d','464c55','6e747c',sc=2.5,val=(.55,1.35)),(0,0,0),.006,.004,R);sl=math.hypot(r,H);an=math.atan2(H,r);dy=.19;n=int(sl/dy)+1
    for j in range(n):
        d=min((j+.6)*dy,sl);rr=d*math.cos(an);m=max(5,round(6.283*rr/.165));o=R.uniform(0,1)
        for i in range(m): a=(i+o)*6.283/m;inst(t,(rr*math.cos(a),rr*math.sin(a),z+H-d*math.sin(an)+.03),(-(an-.07),0,a-1.5708),(6.283*rr/m/.165,1,1),R)
    bpy.data.objects.remove(t);cyl(r*.97,H,colmat2('15171a'),(0,0,z+H/2-.04),r2=.01,seg=48);
def molino():
    R=np.random.default_rng(5);cyl(1.0,2.0,pr('8a8071','b5aa97','d5ccb9'),(0,0,1),r2=.85,seg=64);cono(1.0,.85,2.0,R,wood('2e2118','5b432e','8b6b4a',1,2));W=wood('3a2819','6b4c30','94714a',1,1.4);W0=wood('3a2819','6b4c30','94714a',0,1.4);cyl(.07,.75,W,(0,-1.0,2.35),(1.5708,0,0));cyl(.12,.14,metal('3b3733'),(0,-1.33,2.35),(1.5708,0,0))
    def asp():
        for k in range(4):
            def f():
                box('v',.05,1.75,.05,(0,.9,0),W);box('v',.03,1.4,.03,(.26,1.02,0),W)
                for i in range(9): box('v',.29,.022,.025,(.13,.36+i*.165,0),W0)
                tela(.03,.25,.36,1.68,lambda X,Y:.02+0*X,lambda X,Y:np.broadcast_to(c_('b8ab8e'),(*X.shape,3)),3+k,n=120,amp=.008)
            grupo(f,(0,0,0),k*1.5708+.5)
    e=grupo(asp,(0,-1.42,2.35),0);e.rotation_euler=(.62,0,0);fit('pueblo_molino',300,cap=1500)
def pozo():
    R=np.random.default_rng(6);m=pr(*GRIS,moss=.2)
    for k in range(3):
        for i in range(15): a=(i+.5*(k%2))*6.283/15;losa(R,.25,.19,.17,(.56*math.cos(a),.56*math.sin(a),.09+k*.17),m,a+1.5708)
    disco(.5,.12,aguam('163234'));W=wood(axis=0,sc=1.5);
    for s in(-1,1): box('p',.09,.09,1.3,(s*.68,0,.65),W)
    cyl(.05,1.5,W,(0,0,1.0),(0,1.5708,0));cyl(.085,.4,cuerda(),(0,0,1.0),(0,1.5708,0));rope([(.05,-.08,1.0),(.05,-.09,.7),(.05,-.09,.5)],.013,cuerda())
    w=wood(axis=2,sc=3);cyl(.10,.2,w,(.05,-.09,.44),r2=.12,seg=24);aro(.05,-.09,.53,.115,.009,metal('3b3733'));cyl(.1,.01,colmat2('0c1c1e'),(.05,-.09,.535),seg=24);box('m',.03,.2,.03,(.78,.1,1.0),metal('3b3733'));fit('pueblo_pozo')
def fuente():
    R=np.random.default_rng(7);m=pr('6b665c','989183','bfb7a6')
    for i in range(20): a=i*6.283/20;losa(R,.38,.2,.35,(1.15*math.cos(a),1.15*math.sin(a),.18),m,a+1.5708)
    k=M('ag');k.base('2f6a70',.06);k.bump(k.noise(k.coord(),9,3,.5,1),.35,.04);disco(1.07,.24,k.m);cyl(.16,.8,m,(0,0,.4),seg=32);bpy.ops.mesh.primitive_cone_add(vertices=64,radius1=.2,radius2=.52,depth=.2,location=(0,0,.72));bpy.context.object.data.materials.append(m);aro(0,0,.83,.50,.045,m);disco(.48,.80,k.m);cyl(.07,.4,m,(0,0,.95),r2=.05,seg=24);ico(.09,4,m,(0,0,1.18));n=2600;a=R.integers(0,8,n)*.7854+R.normal(0,.05,n);t=R.random(n);r=.08+.36*t;P=np.c_[r*np.cos(a),r*np.sin(a),1.1+.35*t-.7*t**2];leaves(P,R.normal(size=(n,3)),.016,R,np.full((n,3),.85),colmat(.3),.9);n=1800;a=R.uniform(0,6.28,n);P=np.c_[(.54+R.normal(0,.03,n))*np.cos(a),(.54+R.normal(0,.03,n))*np.sin(a),R.uniform(.3,.8,n)];leaves(P,R.normal(size=(n,3)),.018,R,np.full((n,3),.85),colmat(.3),.9);fit('pueblo_fuente',420)
def puesto(nm,h1,seed,fr):
    R=np.random.default_rng(seed);W=wood(axis=2);W0=wood(axis=0,sc=1.4);
    for x in(-1,1):
        for y in(-.45,.55): cyl(.04,1.3,W,(x*.95,y,.65),seg=14)
    tela(-1.1,1.1,-.35,.72,lambda X,Y:1.18+.28*(Y+.35)-.03*np.abs(np.sin(X*7)),lambda X,Y:np.where((((X+1.1)*3.63)%1<.5)[...,None],c_(h1),c_('cfc6ae')),seed,n=320,amp=.014);box('m',2.0,.62,.05,(0,-.62,.6),W0);C=[fr[i%len(fr)] for i in range(4)]
    for i in range(4):
        x=-.73+i*.487
        for a,b,s,t in((x,-.86,.44,.025),(x,-.41,.44,.025)): box('c',s,t,.12,(a,b,.68),W0)
        for q in(-.21,.21): box('c',.025,.45,.12,(x+q,-.635,.68),wood(axis=1,sc=1.4))
        k=M('fr').base(C[i][0],.3).m;r=C[i][1]
        for j in range(int(.055/r**2)): ico(r*R.uniform(.88,1.1),3,k,(x+R.uniform(-.17,.17),-.635+R.uniform(-.18,.18),.66+R.uniform(0,.07)),None,(1,1,.9))
    fit(nm,430)
def cobertizo(): 
    R=np.random.default_rng(4);tejado(1.7,1.2,.4,'madera',4,.9);fit('pueblo_cobertizo',430)
def lena():
    R=np.random.default_rng(5);b=wood('231a12','4a3828','6e5842',0,2);en=colmat2('b48a55')
    for k,n in enumerate((7,6,5)):
        for i in range(n): y=(i-(n-1)/2)*.125;x=R.normal(0,.03);r=R.uniform(.055,.065);cyl(r,1.0,b,(x,y,.06+k*.11),(0,1.5708,0),seg=16);[cyl(r*.88,.012,en,(x+s*.503,y,.06+k*.11),(0,1.5708,0),seg=16) for s in(-1,1)]
    for i in range(3): cyl(.055,.6,b,(.72+R.uniform(-.05,.1),-.3+i*.28,.055),(0,1.5708,R.uniform(.8,2.2)),seg=16)
    fit('pueblo_lena_apilada',560)
def farol():
    R=np.random.default_rng(6);ir=metal('2c2a28',.45);losa(R,.24,.24,.1,(0,0,.05),pr(*GRIS));cyl(.03,1.5,ir,(0,0,.8),seg=16);cyl(.022,.42,ir,(.2,0,1.5),(0,1.5708,0),seg=12);m=M('l').base('ffb040',.5);m.p.inputs['Emission Color'].default_value=(1,.38,.05,1);m.p.inputs['Emission Strength'].default_value=1.4;box('l',.15,.15,.18,(.4,0,1.35),m.m)
    for a in(-1,1):
        for b in(-1,1): box('b',.02,.02,.2,(.4+a*.08,b*.08,1.35),ir,(0,0,0),.003)
    for r in((.18,.02),(.02,.18)): box('t',*r,.03,(.4,0,1.46),ir,(0,0,0),.003)
    for s in(-1,1): box('t',.2,.02,.03,(.4,s*.085,1.46),ir,(0,0,0),.003);box('t',.02,.2,.03,(.4+s*.085,0,1.46),ir,(0,0,0),.003)
    fit('pueblo_farol',520,[(.4,0,1.15,'ffa838',.6)])
def banco():
    R=np.random.default_rng(7)
    for i in range(3): tabla(R,1.2,.11,.05,(0,-.12+i*.12,.35),mats=[wood(axis=0,sc=1.4)])
    tabla(R,1.2,.05,.3,(0,.24,.55),mats=[wood(axis=0,sc=1.4)]);fit('pueblo_banco')
def yunque():
    R=np.random.default_rng(8);cyl(.27,.4,wood(axis=2),(0,0,.2),seg=40);cyl(.255,.01,anillos(),(0,0,.405),seg=40);ir=metal('6d6a66',.28);box('a',.3,.16,.12,(0,0,.47),ir,(0,0,0),.02);box('a',.42,.2,.09,(-.02,0,.58),ir,(0,0,0),.015);cyl(.085,.26,ir,(.31,0,.585),(0,1.5708,0),r2=.008,seg=24);cyl(.018,.42,wood(axis=2,sc=2),(-.02,-.02,.67),(0,1.5708,.7),seg=12);box('m',.09,.17,.085,(.12,.10,.675),metal('4c4a47',.35),(0,0,.7),.012);fit('pueblo_yunque',620)
def herreria():
    R=np.random.default_rng(9);m=pr(*GRIS)
    for i in range(6):
        for y in(-.46,.46): losa(R,.27,.24,.6,(-.69+i*.276,y,.3),m)
    for j in range(3):
        for x in(-.69,.69): losa(R,.27,.25,.6,(x,-.24+j*.24,.3),m)
    box('f',1.15,.75,.1,(0,0,.35),colmat2('120e0c'));b=brasa();c=colmat2('100e0d')
    for i in range(230): rock(i,R.uniform(.03,.06),b if i%3 else c,(R.normal(0,.24)*.9,R.normal(0,.14),.42),3) if 1 else 0
    llama(R,0,0,.45,.2,(.3,.4,.8),7);box('h',.75,.04,.03,(.5,-.1,.63),metal('8a8580',.3),(0,0,.25));fit('pueblo_fragua',480,[(0,0,1.2,'ff7a20',.5)])
def adoquin():
    from maz import mosaico;mosaico('pueblo_suelo_adoquin',[pr('4d4840','7d766a','a49c8d'),pr('45444a','6c6b70','92918f'),pr('54493c','83745f','a8977c')],13,(.13,.21),6,wob=.012)
J=dict(teja=lambda:casa('pueblo_casa_teja_roja',2.8,2.0,.85,'teja'),paja=lambda:casa('pueblo_casa_paja',2.6,2.0,1.0,'paja',2),madera=lambda:casa('pueblo_casa_madera',2.6,1.8,.8,'madera',3,(-.6,.3)),pizarra=lambda:casa('pueblo_casa_pizarra',3.0,2.0,.9,'pizarra',4,(-.65,-.3)),Lteja=lambda:casaL('pueblo_casa_L_teja','teja'),Lmad=lambda:casaL('pueblo_casa_L_madera','madera',6),taberna=taberna,iglesia=iglesia,molino=molino,pozo=pozo,fuente=fuente,p1=lambda:puesto('pueblo_puesto_frutas','7a1a14',3,[('a01810',.05),('c97a12',.055),('5f8a22',.05),('5a1a4a',.03)]),p2=lambda:puesto('pueblo_puesto_verduras','1f4a5a',5,[('b89a5a',.055),('c8590f',.04),('4f7a2a',.07),('d8d0b8',.045)]),cobertizo=cobertizo,lena=lena,farol=farol,banco=banco,yunque=yunque,fragua=herreria,adoquin=adoquin)
if __name__=='__main__': correr(J)
