# Velas, palos, banderas, cosas de cubierta y de puerto, con materiales gastados y telas simuladas
from barcos2 import *
import mar
def con_verga(n,W,e=1.,rota=0,**k):
    def f(R):
        z=dict(vela1=3.6,vela2=4.3,vela3=3.8,vela4=3.8)[n]
        def g():
            ke=(lambda u,v:~((nz(u.shape,(u.shape[0]*.055,u.shape[1]*.035),41)+.5*nz(u.shape,(9,9),44)>1.55)|((v>.80+.10*nz(u.shape,(6,16),42))&(nz(u.shape,(20,26),45)>-.2))|((u<.03+.02*nz(u.shape,(14,9),46))|(u>.97-.02*nz(u.shape,(14,9),47))))) if rota else None
            pano(n,lona(W=W*e,**k),esc=e,keep=ke);verga(R,-.02,z*e+.02,W*e+.55)
            for y in np.arange(-W*e/2+.06,W*e/2,.30): soga([(.09,y,z*e-.05),(.06,y+.015,z*e+.085),(-.05,y+.02,z*e+.095),(-.12,y+.03,z*e)],.012,CABO(),lados=6)
        g()
    return f
def v_rec(R): verga(R,0,3,4.4);recogida(R,0,3,3.8,3,r0=.13)
def v_foq(R): pano('foque',lona(W=3.8,pan=.45,riz=()));soga([(-1.9,.0,3.32),(-1.7,0,3.22),(0,0,2.07),(1.9,0,.92),(2.2,0,.75)],.022,JAR());soga([(-1.6,-.62,.9),(-1.85,-.80,.6),(-2.2,-.75,.3)],.020,CABO());[soga([(x+.03,-.05,3.2-(x+1.7)*.64),(x,.03,3.26-(x+1.7)*.64),(x-.03,-.05,3.24-(x+1.7)*.64)],.010,CABO(),lados=5) for x in np.arange(-1.6,1.8,.26)]
def m_pal(R): palo(R,0,0,3.2,.22);[box('c',.18,.13,.10,(.36*math.cos(a),.36*math.sin(a),.05),MB(int(a*3),0,3),(0,0,a),.02) for a in np.arange(8)*PI/4];soga([(.255*math.cos(a),.255*math.sin(a),.55+.05*a/TA) for a in np.linspace(0,TA*4,110)],.024,CABO(),suave=0)
def suelo2(cal,L=4.,H=4.):
    def f(R):
        n=22;a=H/n;box('bb',L+1.4,H+1.4,.01,(0,0,-.03),NEG(),(0,0,0),.001)
        for j in range(-2,n+2):
            q=np.random.default_rng(700+j%n);y=-H/2+(j+.5)*a;w=q.uniform(1.5,2.5,2);w=w/w.sum()*L;x=-L/2+((j%n)*2%5)*.8
            for l in w:
                c=x+l/2;k=int(q.integers(7));dz=q.uniform(-.003,.003);x+=l
                for d in(-2*L,-L,0,L):
                    if abs(c+d)-l/2<L/2+.6: box('t',l-.008,a-.016,.05,(c+d,y,dz),MB(k,0,cal),(0,0,0),.007);[clavo(c+d+e*(l/2-.05),y+s*a*.25,.021) for e in(-1,-.33,.33,1) for s in(-1,1)]
    return f
def m_cof(R):
    palo(R,0,0,3.6,.18,.66,2.6)
    for a in np.arange(4)*PI/2+PI/4: estay([(.10*math.cos(a),.10*math.sin(a),3.45),(.64*math.cos(a),.64*math.sin(a),2.94),(1.10*math.cos(a),1.10*math.sin(a),2.2)])
    rollo(.36,-.26,2.6,.05,3,.020)
def m_bau(R):
    bau(R,-1.95,1.95,.4,.6,.16)
    for s in(-1,1): soga([(-1.6,s*.66,.30),(-.4,s*.40,.34),(1.6,s*.06,.52)],.020,JAR());soga([(-1.6,s*.36,.26),(-.3,s*.22,.30),(1.4,s*.05,.46)],.013,JAR())
    for i in range(12): x=-1.45+i*.25;w=.62-.185*(x+1.6);soga([(x,-w,.32),(x+.03,-w*.4,.24),(x+.03,w*.4,.24),(x,w,.32)],.011,JAR(),lados=6)
def m_jar(R):
    n=5;box('mg',.32,1.75,.08,(-1.15,0,.4),MB(3,1,1),(0,0,0),.018);A=[np.array([-1.18,-.70+.35*i,.5]) for i in range(n)];B=[np.array([1.22,(-.70+.35*i)*.10,2.9]) for i in range(n)]
    for a,b in zip(A,B):
        soga([a,b],.020,JAR(),lados=8)
        for u in(.03,.11): p=a+(b-a)*u;cyl(.052,.06,MB(4,0,3),tuple(p),(0,-.78+PI/2,0),seg=16);aro(*p,.052,.010,IRO(),(0,-.78+PI/2,0))
        soga([a+(b-a)*.03+[0,.02,.03],a+(b-a)*.11+[0,.02,.03]],.010,JAR(),lados=5);soga([a+(b-a)*.03+[0,-.02,.03],a+(b-a)*.11+[0,-.02,.03]],.010,JAR(),lados=5)
    for i,u in enumerate(np.arange(.18,.95,.075)): P=[a+(b-a)*u for a,b in zip(A,B)];P=[P[0]+(P[0]-P[1])*.12]+P+[P[-1]+(P[-1]-P[-2])*.12];soga([p+np.array([-.018*(j%2),0,.012]) for j,p in enumerate(P)],.011,JAR(),lados=6)
def m_cai(R):
    e=pano('caida',lona(W=2.7,pan=.42,f=.8,riz=(.3,)),keep=lambda u,v:np.minimum.reduce([u,1-u,v,1-v])>.02+.028*np.maximum(0,nz(u.shape,(14,14),4)));cyl(.17,3.4,MB(1,0,2),(-.5,0,.18),(0,PI/2,0),r2=.145,seg=30);[cyl(q,.09,IRO(),(x,0,.18),(0,PI/2,0),seg=30) for x,q in((-1.75,.185),(1.0,.165))]
    for i in range(26): a=R.uniform(0,TA);q=.125*math.sqrt(R.random());l=R.uniform(.12,.52);cyl(.022,l,MB(int(R.integers(7)),0,2),(1.19+l/2,q*math.cos(a),.18+q*math.sin(a)),(0,PI/2+R.normal(0,.05),R.normal(0,.05)),r2=.003,seg=6)
    cyl(.17,.02,MB(2,1,2),(-2.2,0,.18),(0,PI/2,0),seg=30);soga([(1.0,.1,.38),(1.4,.55,.03),(1.2,.95,.03),(.5,1.25,.03),(.75,1.0,.05),(1.3,.4,.03),(1.75,.35,.03)],.022,JAR())
# ---- cubierta ----
def timon2(R):
    [box('pl',1.05,.215,.05,(.0,y,.03),MB(i*2,0,3),(0,0,0),.010) for i,y in enumerate((-.33,-.11,.11,.33))]
    for s in(-1,1): box('p',.13,.12,.62,(-.12,s*.20,.33),MB(4,2,3),(0,0,0),.025);ico(.07,4,LA(),(-.12,s*.20,.68))
    cyl(.10,.36,MB(1,1,2),(-.12,0,.52),(PI/2,0,0),seg=26);[aro(-.12,y,.52,.105,.017,JAR(),(PI/2,0,0)) for y in np.linspace(-.13,.13,8)];cyl(.045,.5,IRO(),(.05,0,.66),(0,PI/2-.55,0),seg=18)
    def g():
        n=120;a=np.linspace(0,TA,n)
        def anillo(r0,r1,z0,z1,m):
            pr_=[(r0,z0),(r0,z1-.01),(r0+.012,z1),(r1-.012,z1),(r1,z1-.01),(r1,z0),(r0,z0)];v=[(r*math.cos(t),r*math.sin(t),z) for t in a for r,z in pr_];k=len(pr_);me=bpy.data.meshes.new('an');me.from_pydata(v,[],[(i*k+j,(i+1)*k+j,(i+1)*k+j+1,i*k+j+1) for i in range(n-1) for j in range(k-1)]);me.update();return link(me,m)
        for i in range(8): b=i*PI/4;sector(.345,.435,b+.012,b+PI/4-.012,-.03,.035,MB(i,0,3))
        anillo(.375,.402,.03,.043,LA());sector(.0,.13,0,TA,-.045,.045,MB(3,0,3));sector(.12,.155,0,TA,-.05,.05,LA());cyl(.075,.13,LA(),(0,0,.0),seg=28);ico(.05,4,LA(),(0,0,.065),None,(1,1,.7));[ico(.010,2,LA(),(.10*math.cos(b),.10*math.sin(b),.047)) for b in np.arange(8)*PI/4+PI/8];[ico(.009,2,LA(),(.39*math.cos(b),.39*math.sin(b),.045)) for b in np.arange(16)*PI/8+.1]
        for i in range(8):
            b=i*PI/4+PI/8*0;u=np.linspace(.13,.70,60);perf=np.interp(u,[.13,.16,.19,.24,.29,.33,.345,.435,.45,.47,.52,.58,.64,.68,.70],[.022,.03,.020,.031,.022,.026,.028,.028,.024,.018,.033,.036,.026,.022,.004]);T,A=np.meshgrid(u,np.linspace(0,TA,18),indexing='ij');rr=np.interp(T,u,perf);X,Y,Z=T,rr*np.cos(A),rr*np.sin(A);c,s=math.cos(b),math.sin(b);k=.5+.18*nz(T.shape,(9,1.2),i)+.05*nz(T.shape,(2,1),i+20);grid(X*c-Y*s,X*s+Y*c,Z,lerp(c_('2c1a0f'),c_('8a6238') if i else c_('a07a44'),(k-.25*np.exp(-((T-.30)/.03)**2)).clip(0,1)),mt('rad',lambda:colmat(.42,.15,60,.5)))
        [soga([(.0+.055*math.cos(q)+.53,.045*math.sin(q),-.03+.008*q) for q in np.linspace(0,TA*3,40)],.010,CABO(),lados=6,suave=0)] if 0 else None
    grupo_r(g,(.17,0,.80),(0,.50,PI/8))
def cana2(R):
    n=60;u=np.linspace(0,1,n);T,A=np.meshgrid(u,np.linspace(0,TA,22),indexing='ij');r=np.interp(T,[0,.06,.75,.80,.84,.97,1],[.075,.072,.040,.036,.046,.044,.01]);X=-.42+1.65*T;Y=.10*np.sin(T*2.6)*.6;Z=.60+.04*T;grid(X,Y+r*np.cos(A),Z+r*np.sin(A),lerp(c_('3a2616'),c_('a58253'),(.5+.2*nz(T.shape,(8,1.2),2)-.3*(T>.82)*0).clip(0,1)),mt('rad',lambda:colmat(.42,.15,60,.5)));soga([(-.42+1.65*t+0*b,.06*math.sin(t*2.6)+.05*math.cos(b),.60+.04*t+.05*math.sin(b)) for t,b in zip(np.linspace(.62,.72,130),np.linspace(0,TA*9,130))],.010,JAR(),lados=6,suave=0)
    box('ca',.30,.22,.28,(-.50,0,.56),MB(4,0,3),(0,0,0),.03);[box('f',.05,.235,.29,(-.50+x,0,.56),IRO(),(0,0,0),.008) for x in(-.10,.10)];box('pa',.68,.10,.6,(-.95,0,.2),MB(3,0,1),(0,0,-.06),.025);[box('h',.62,.125,.055,(-.88,0,z),IRO(),(0,0,-.06),.01) for z in(.47,.12)];[ico(.018,2,IRO(),(-.88+x,-x*.06,.505)) for x in(-.22,0,.22)]
def bitac2(R):
    box('b',.62,.62,.10,(0,0,.05),MB(4,0,3),(0,0,0),.025);sector(0,.24,0,TA,.1,.62,MB(2,2,3));aro(0,0,.62,.235,.022,LA());sector(.195,.235,0,TA,.60,.67,LA());cyl(.20,.02,NEG(),(0,0,.62),seg=48)
    n=420;g=np.linspace(-.19,.19,n);X,Y=np.meshgrid(g,g);r=np.hypot(X,Y);t=np.arctan2(Y,X)+.55;C=lerp(c_('8f7a4e'),c_('d8c898'),(.72+.10*nz(X.shape,(40,40),2)+.05*nz(X.shape,(3,3),3)-.6*(r/.19)**5).clip(0,1));t8=lambda k,o:np.abs(((t-o)/(TA/k)+.5)%1-.5)*(TA/k)
    es=(t8(4,PI/4)<.40*(1-r/.095))&(r<.095);C[es]=c_('7a5a2a');es=(t8(4,0)<.36*(1-r/.15))&(r<.15);C[es]=c_('241a12');s1=(((t%(PI/2))<PI/4)&es);C[s1]=c_('7a241a');C[(np.abs(r-.165)<.0016)|(np.abs(r-.155)<.0012)]=c_('2a1e14');C[(t8(32,0)*r<.0016)&(r>.155)&(r<.165)]=c_('2a1e14');C[(t8(8,0)*r<.003)&(r>.165)&(r<.180)]=c_('2a1e14');grid(X,Y,np.full(X.shape,.640),C,mt('car',lambda:colmat(.6)),r<.19)
    for a,c in((.55+PI/2,'8a1f16'),(.55-PI/2,'20242a')): me=bpy.data.meshes.new('ag');c_a,s_a=math.cos(a),math.sin(a);me.from_pydata([(.14*c_a,.14*s_a,.652),(-.016*s_a,.016*c_a,.654),(.016*s_a,-.016*c_a,.654)],[],[(0,1,2)]);link(me,mt('ag'+c,lambda:colmat2(c)))
    ico(.014,3,LA(),(0,0,.655));[ico(.075,4,IRO(),(0,s*.32,.52)) for s in(-1,1)];[box('br',.05,.12,.03,(0,s*.26,.52),LA(),(0,0,0),.006) for s in(-1,1)]
    def vid(): m=M('vi');m.base('ffffff',.03);m.p.inputs['Transmission Weight'].default_value=1;m.p.inputs['IOR'].default_value=1.12;return m.m
    soga([(-.30,-.28,.12),(-.40,-.34,.03),(-.36,-.44,.02)],.012,JAR()) if 0 else None
def cabre2(R):
    sector(0,.50,0,TA,0,.07,MB(4,0,1));aro(0,0,.07,.47,.02,IRO());[ico(.02,2,IRO(),(.43*math.cos(a),.43*math.sin(a),.075)) for a in np.arange(12)*TA/12];cyl(.27,.62,MB(1,2,2),(0,0,.38),r2=.22,seg=40);[box('w',.09,.07,.52,(.25*math.cos(a),.25*math.sin(a),.36),MB(4,2,3),(0,0,a),.018) for a in np.arange(8)*PI/4]
    soga(une([((.31+.004*math.sin(9*b))*math.cos(b),(.31+.004*math.sin(9*b))*math.sin(b),.16+.055*b/TA) for b in np.linspace(0,TA*4,260)],[(.42,.16,.33),(.62,.10,.16),(.95,-.30,.03),(1.35,-.55,.03),(1.66,-.40,.03)]),.027,CABO(),suave=0)
    for i in range(6): b=i*TA/6;sector(0.02,.36,b+.01,b+TA/6-.01,.68,.86,MB(i,0,3))
    aro(0,0,.80,.362,.018,IRO());aro(0,0,.72,.362,.018,IRO());sector(0,.12,0,TA,.86,.895,LA());ico(.05,4,LA(),(0,0,.90),None,(1,1,.6));[ico(.014,2,LA(),(.09*math.cos(a),.09*math.sin(a),.897)) for a in np.arange(6)*TA/6]
    for i in range(6): a=i*PI/3+.2;box('hu',.10,.085,.085,(.35*math.cos(a),.35*math.sin(a),.77),NEG(),(0,0,a),.004);cyl(.040,.92,MB(i,0,2),(.74*math.cos(a),.74*math.sin(a),.77),(0,PI/2,a),r2=.030,seg=18);ico(.034,3,MB(i,0,2),(1.20*math.cos(a),1.20*math.sin(a),.77))
def marco2(W,H):
    for s in(-1,1): box('m',W+.30,.15,.20,(0,s*(H/2+.075),.10),MB(3,0,3),(0,0,0),.022);box('m',.15,H,.20,(s*(W/2+.075),0,.10),MB(5,1,3),(0,0,0),.022)
    [box('es',.17,.17,.015,(x*(W/2+.075),y*(H/2+.075),.205),IRO(),(0,0,0),.004) for x in(-1,1) for y in(-1,1)];[ico(.013,2,IRO(),(x*(W/2+.075)+q,y*(H/2+.075)+w,.213)) for x in(-1,1) for y in(-1,1) for q in(-.05,.05) for w in(-.05,.05)]
def e_reja(R):
    W,H=1.5,1.2;hoyo_n(W,H,-.6);marco2(W,H);[box('b',W,.06,.055,(0,y,.165),MB(i,0,0),(0,0,0),.009) for i,y in enumerate(np.linspace(-H/2+.10,H/2-.10,7))];[box('b',.06,H,.055,(x,0,.172),MB(i+2,1,0),(0,0,0),.009) for i,x in enumerate(np.linspace(-W/2+.10,W/2-.10,9))]
def e_cerr(R):
    W,H=1.5,1.2;marco2(W,H);[box('t',W/8-.010,H,.06,(-W/2+(i+.5)*W/8,0,.17+(.012 if i==9 else 0)),MB(i*2+1,1,0),(0,0,0),.010,.002,R) for i in range(8)]
    for s in(-1,1):
        for y in(-.38,.38): box('h',.60,.075,.022,(s*.42,y,.21),IRO(),(0,0,0),.008);[ico(.014,2,IRO(),(s*(.18+.16*j),y,.223)) for j in range(4)];cyl(.03,.13,IRO(),(s*.735,y,.215),(PI/2,0,0),seg=14)
        aro(s*.13,0,.225,.075,.014,IRO());cyl(.02,.05,IRO(),(s*.055,0,.22),(PI/2,0,0),seg=10)
def e_abie(R):
    W,H=1.5,1.1;hoyo_n(W,H,-1.7);marco2(W,H)
    for i in range(6): k=(1,.72,.50,.32,.18,.09)[i];box('e',.20,H-.14,.05,(W/2-.13-i*.235,0,-.02-i*.16),mt('ec%d'%i,lambda:(lambda m:(m.base(m.ramp(m.noise(m.coord((9,.6,9)),1.6,9,.7),[(.3,tuple(x*k for x in S('3a2a1a'))),(.7,tuple(x*k for x in S('9a7c56')))]),.8),m.m)[1])(M('ec'))),(0,0,0),.012)
    for s in(-1,1): box('z',1.65,.06,.12,(0,s*(H/2-.05),-.42),MB(4,0,1),(0,-.60,0),.01)
    def t():
        [box('t',.255,H+.04,.055,(-.40+i*.262,0,.05),MB(i+1,1,0),(0,0,0),.010,.002,R) for i in range(4)]
        for y in(-.34,.34): box('h',1.0,.075,.022,(0,y,.09),IRO(),(0,0,0),.008);[ico(.014,2,IRO(),(-.38+.25*j,y,.103)) for j in range(4)]
        aro(-.40,0,.10,.075,.014,IRO())
    grupo_r(t,(-W/2-.72,0,.05),(0,.03,0))
def ancla2(R):
    fe=IRO();L=1.55;T,A=np.meshgrid(np.linspace(0,1,50),np.linspace(0,TA,9),indexing='ij');r=.055+.028*T**2;me=grid(-.80+L*T,r*np.cos(A)*1.05,.13+r*np.sin(A),np.ones((*T.shape,3)),fe)
    aro(-.88,0,.13,.115,.024,fe,(0,0,0));cyl(.05,.10,fe,(-.80,0,.13),seg=16);box('ce',.22,1.25,.15,(-.60,0,.17),MB(4,1,3),(0,0,0),.05);[box('fj',.245,.045,.17,(-.60,y,.17),fe,(0,0,0),.012) for y in(-.44,-.18,.18,.44)]
    n=60;a=np.linspace(-1.18,1.18,n);T,B=np.meshgrid(a,np.linspace(0,TA,9),indexing='ij');q=.085-.045*np.abs(T/1.18)**1.5;RR=.80;cx=.78-RR;X=cx+(RR+q*np.cos(B))*np.cos(T)*1.0;Y=(RR+q*np.cos(B))*np.sin(T);grid(X,Y,.13+q*np.sin(B),np.ones((*T.shape,3)),fe)
    for s in(-1,1):
        t=1.10*s;p=np.array([cx+RR*math.cos(t),RR*math.sin(t)]);d=np.array([-math.sin(t)*s,math.cos(t)*s]);nn_=np.array([-math.cos(t),-math.sin(t)]);W=lambda u,v,z:(p[0]+d[0]*u+nn_[0]*v,p[1]+d[1]*u+nn_[1]*v,z);q=[(-.20,-.02),(-.12,.17),(.02,.20),(.24,.03),(.24,-.01),(.05,-.05)] ;q=[(.26,.0),(.08,.17),(-.10,.19),(-.22,.10),(-.22,-.05),(-.10,-.12),(.08,-.11)];v=[W(u,w+.04,z) for z in(.10,.17) for u,w in q];k=len(q);me=bpy.data.meshes.new('un');me.from_pydata(v,[],[tuple(range(k,2*k)),tuple(reversed(range(k)))]+[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)]);import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free();o=link(me,fe);m=o.modifiers.new('b','BEVEL');m.width=.018;m.segments=2
    soga([(-.86,.09,.17),(-.99,.03,.19),(-1.02,.10,.12),(-1.10,.42,.04),(-.86,.74,.035),(-.42,.72,.035),(-.18,.42,.035),(-.30,.24,.06),(-.52,.34,.06),(-.35,.62,.09),(.05,.62,.035),(.28,.40,.035)],.034,CABO())
def canon2(br):
    def f(R):
        m=LATON() if br else HIERRO('2b2b2c',.30,.40,'can');md=MB
        for s in(-1,1):
            for a,b,h in((-.72,-.34,.24),(-.36,.02,.32),(0,.40,.40)): box('g',b-a,.115,h,((a+b)/2,s*.225,.13+h/2),md(1,0,3),(0,0,0),.014)
            for x in(-.52,.20): cyl(.135,.10,md(4,2,1),(x,s*.345,.135),(PI/2,0,0),seg=28);cyl(.137,.03,IRO(),(x,s*.375,.135),(PI/2,0,0),seg=28);cyl(.035,.16,IRO(),(x,s*.37,.135),(PI/2,0,0),seg=12)
            box('sb',.12,.13,.03,(.05,s*.225,.60),IRO(),(0,0,0),.008);[ico(.016,2,IRO(),(x,s*.225,z)) for x,z in((-.60,.375),(-.45,.375),(-.25,.455),(-.10,.455),(.25,.535),(.34,.535))];aro(-.62,s*.30,.28,.04,.010,IRO(),(PI/2,0,0))
        [box('t',.13,.42,.11,(x,0,.2),md(3,1,3),(0,0,0),.015) for x in(-.58,.22)];box('cu',.34,.20,.09,(-.46,0,.38),md(6,0,0),(0,0,0),.02)
        X=[-.74,-.73,-.70,-.67,-.60,-.57,-.56,-.52,-.515,-.18,-.175,-.14,-.135,.30,.305,.34,.345,.90,.92,.97,1.0,1.03,1.045,1.045];r=[.0,.045,.055,.045,.040,.13,.172,.172,.160,.150,.160,.160,.142,.132,.142,.142,.120,.098,.112,.126,.126,.108,.100,.066];u=np.linspace(0,1,24*8);T,A=np.meshgrid(u,np.linspace(0,TA,64),indexing='ij');s_=np.linspace(0,1,24);xx,rr=np.interp(T,s_,X),np.interp(T,s_,r);o=grid(xx,rr*np.cos(A),.56+rr*np.sin(A),np.ones((*T.shape,3)),m);cyl(.068,.02,NEG(),(1.040,0,.56),(0,PI/2,0),seg=24)
        cyl(.055,.50,m,(.05,0,.56),(PI/2,0,0),seg=20);cyl(.016,.012,NEG(),(-.42,0,.72),seg=12);cyl(.022,.01,m,(-.42,0,.717),seg=16)
        for s in(-1,1): soga([(-.10,s*.05,.70),(-.06,s*.05,.755),(.04,s*.05,.755),(.08,s*.05,.70)],.016,m,lados=10)
        if br: [ico(.022,3,m,(x,0,.56+q),None,(1.4,1,.6)) for x,q in((.12,.145),(.20,.143))]
        soga([(.05,-.62,.03),(-.30,-.60,.03),(-.64,-.42,.12),(-.80,-.14,.48),(-.795,.0,.57),(-.80,.14,.48),(-.64,.42,.12),(-.30,.60,.03),(.05,.62,.03),(.28,.56,.03)],.024,CABO())
    return f
def balas2(R):
    m=HIERRO('2b2b2c',.40,.45,'bal');[box('m',.98,.085,.10,(0,s*.33,.05),MB(3,0,3),(0,0,0),.014) for s in(-1,1)];[box('m',.085,.575,.10,(s*.447,0,.05),MB(3,1,3),(0,0,0),.014) for s in(-1,1)];box('f',.86,.62,.02,(0,0,.01),MB(1,0,1),(0,0,0),.002);[box('e',.1,.1,.012,(x*.447,y*.33,.103),IRO(),(0,0,0),.004) for x in(-1,1) for y in(-1,1)]
    P=[((i-1.5)*.2,(j-1)*.2,.115) for i in range(4) for j in range(3)]+[((i-1)*.2,(j-.5)*.2,.255) for i in range(3) for j in range(2)]+[((i-.5)*.2,0,.395) for i in range(2)]
    for i,p in enumerate(P): ico(.098,4,m,p,lambda v:1+.012*noise.noise(v*4+Vector((i,0,0))),(1,1,1),(R.uniform(0,6),R.uniform(0,6),0))
def cornam2(R): box('b',.30,.16,.05,(0,0,.03),MB(4,0,3),(0,0,0),.012);T,A=np.meshgrid(np.linspace(-1,1,40),np.linspace(0,TA,18),indexing='ij');r=.038*(1-.55*np.abs(T)**2.5);grid(.27*T,r*np.cos(A),.13+.018*T**2+r*np.sin(A),np.ones((*T.shape,3)),IRO());[cyl(.036,.09,IRO(),(s*.065,0,.085),seg=16) for s in(-1,1)];soga([(-.50,-.32,.025),(-.24,-.16,.03),(-.10,-.06,.075),(.08,.055,.085),(.17,.02,.10),(.16,-.055,.17),(-.02,.0,.185),(-.17,.055,.17),(-.18,-.05,.13),(-.02,-.02,.205),(.16,.055,.185),(.18,-.045,.12),(.0,.0,.222),(-.14,.05,.19),(-.10,.12,.09)],.023,CABO())
def cabo2(R): rollo(0,0,0,.09,6,.026,capas=1);rollo(.01,.01,.048,.12,4,.026);rollo(0,.01,.095,.14,2.6,.026,cola=[(.40,.10),(.55,-.06),(.60,-.34),(.80,-.50),(1.0,-.42)])
def remo3(R): grupo_r(lambda:(cyl(.034,2.05,MB(1,0,2),(-.32,0,0),(0,PI/2,0),r2=.028,seg=18),ico(1,5,MB(2,0,2),(.96,0,0),lambda v:(abs(v.x)**3+abs(v.y)**3+abs(v.z)**3)**(-1/3)*(1+.10*v.x),(.42,.092,.018)),box('ne',.70,.012,.030,(.98,0,.004),MB(2,0,2),(0,0,0),.005),sector(0,.0005,0,TA,0,.001,MB(1)),cyl(.040,.24,mt('cue',lambda:colmat2('3a2416')),(-.45,0,0),(0,PI/2,0),seg=18),[aro(x,0,0,.041,.006,JAR(),(0,PI/2,0)) for x in(-.56,-.34)],cyl(.030,.18,MB(5,0,3),(-1.27,0,0),(0,PI/2,0),seg=16)),(0,0,.06),(0,0,0))
def banco2(R):
    [box('t',.155,1.2,.05,(x,R.uniform(-.012,.012),.34),MB(i+1,1,0),(0,0,R.normal(0,.004)),.014,.003,R) for i,x in enumerate((-.083,.083))];[clavo(x+q,y,.366) for x in(-.083,.083) for y in(-.44,.44) for q in(-.035,.035)];[box('p',.26,.08,.30,(0,s*.44,.16),MB(4,0,3),(0,0,0),.014) for s in(-1,1)]
def banco_r2(R):
    banco2(R)
    for s in(-1,1): grupo_r(lambda:remo3(R),(.05,s*1.45,.44),(0,0,s*PI/2))
def dragon3(R): dragon2(0,.35,esc=1.12)
def farol2(R): farola(0,0,.12,1.15);box('b',.42,.06,.05,(-.32,0,.10),IRO(),(0,0,0),.012);box('pl',.05,.24,.18,(-.52,0,.10),IRO(),(0,0,0),.01);soga([(-.50,0,.13),(-.34,0,.02),(-.16,0,.08)],.016,IRO())
def falco2(R):
    m=LATON();X=[-.36,-.35,-.32,-.28,-.25,-.24,-.20,-.195,.02,.03,.06,.07,.40,.42,.47,.485,.485];r=[0,.03,.036,.028,.05,.088,.088,.078,.070,.078,.078,.064,.050,.060,.068,.058,.032];T,A=np.meshgrid(np.linspace(0,1,130),np.linspace(0,TA,48),indexing='ij');s_=np.linspace(0,1,len(X));rr=np.interp(T,s_,r);grid(np.interp(T,s_,X),rr*np.cos(A),.66+rr*np.sin(A),np.ones((*T.shape,3)),m);cyl(.034,.01,NEG(),(.483,0,.66),(0,PI/2,0),seg=16);soga([(-.34,0,.66),(-.52,0,.67),(-.72,0,.70)],.020,IRO(),lados=12);ico(.032,3,IRO(),(-.73,0,.70));cyl(.028,.28,m,(.04,0,.66),(PI/2,0,0),seg=16);[box('hq',.06,.025,.22,(.04,s*.115,.58),IRO(),(0,0,0),.008) for s in(-1,1)];box('hb',.08,.25,.04,(.04,0,.46),IRO(),(0,0,0),.01);sector(0,.12,0,TA,0,.44,MB(4,0,3));[ico(.025,3,m,(.04,0,.755))]
def bote_t2(R):
    abierto2('x',3.3,1.45,'bote',0,.4,.5)(R);GEO.pop('x',None);n=560;X,Y=np.meshgrid(np.linspace(-1.70,1.70,n),np.linspace(-.85,.85,300));f=ancho(3.3,1.45,'bote');xs=np.linspace(-1.7,1.7,200);h=np.interp(X,xs,[f(x) for x in xs])+.085;q=np.abs(Y)/np.maximum(h,.02);cu=[-1.15,-.45,.25,.95];val=sum(np.exp(-((X-c)/.10)**2) for c in cu);n1,n2,n3=nz(X.shape,(6,34),4),nz(X.shape,(5,9),5),nz(X.shape,(26,30),6)
    lomo=(1-q.clip(0,1)**1.5);Z=.55+.24*lomo*(1-.10*val)+.022*n1*q.clip(0,1)*(1-.6*val)+.006*n2+.018*n3*lomo-.035*val*q;u,v=(X+1.7)/3.4,(Y+.85)/1.7;C=np.broadcast_to(c_('6f6b52'),(*X.shape,3))*(1-.22*np.exp(-(((X/.62)%1-.5)/.02)**2)-.25*val*.6)[...,None];grid(X,Y,Z,sucio(C,u,v,7,.7).clip(0,1),TELA(.05),(q<1+.02*n1)&(np.abs(X)<1.69))
    for x in cu: w=f(x);soga([(x,-w-.12,.42)]+[(x+.02*math.sin(y*5),y*w*1.0,.555+.215*(1-abs(y)**1.5)+.012) for y in np.linspace(-1,1,15)]+[(x,w+.12,.42)],.018,CABO())
    for s in(-1,1): soga([(-1.6+i*.2,s*(f(-1.6+i*.2)+.13),.42+.02*(i%2)) for i in range(16)],.012,JAR(),lados=6)
def red2(R):
    f=nz((80,80),11,3);n=24
    def pt(u,v): z=max(0,float(f[int(min(1,max(0,u))*79),int(min(1,max(0,v))*79)]));return np.array([-1.2+2.4*u+.12*math.sin(v*6+1)+.05*math.sin(v*13)+.10*math.sin(u*9+v*5),-.88+1.76*v+.12*math.sin(u*5)+.05*math.sin(u*11+2)+.08*math.sin(v*8+u*6),.02+.07*z])
    m=CABO(('3a3426','6f6648','938a66'));N=n
    for i in range(-N,N+1): # rombos
        for s in(1,-1):
            P=[]
            for j in range(0,N*2+1):
                v=j/(2*N);u=(i/N+ (v if s>0 else 1-v)*1.0)
                if 0<=u<=1: P.append(pt(u,v)+[0,0,.004*((i+j)%2)])
            if len(P)>4: soga(P,.0072,m,lados=5,suave=0)
    B=[pt(u,0) for u in np.linspace(0,1,24)]+[pt(1,v) for v in np.linspace(0,1,18)[1:]]+[pt(u,1) for u in np.linspace(1,0,24)[1:]]+[pt(0,v) for v in np.linspace(1,0,18)[1:]];soga(B,.021,CABO())
    for i,p in enumerate(B[::4]): ico(.062,4,mt('corch',lambda:(lambda m:(m.base(m.ramp(m.noise(m.coord(),14,8,.8),[(.35,'3c2412'),(.6,'8a5e36'),(.75,'b08a5a')]),.95).bump(m.noise(m.coord(),20,6),.6,.02),m.m)[1])(M('co')))if i%2==0 else mt('plo',lambda:metal('55585a',.6,.7)),tuple(p+[0,0,.04]),None,(1.25,1,.85) if i%2==0 else (.6,.6,.55),(0,0,i))
def pez2(R,x,y,a,s=1.,z=.05,k=0):
    """pez con escamas, lomo oscuro, panza clara, aletas y ojo"""
    def g():
        T,A=np.meshgrid(np.linspace(0,1,70),np.linspace(0,TA,40),indexing='ij');pr_=np.interp(T,[0,.04,.14,.35,.6,.85,1],[.0,.38,.74,1,.80,.34,.20]);cu=.05*np.sin(T*3.2)*(1 if k%2 else -1);X=.20-.42*T;Y=.062*pr_*np.cos(A)+cu*T;Z=.045*pr_*np.sin(A);lo=np.cos(A) if 1 else 0;es=np.sin(T*150+np.sin(A*14)*1.2);c1,c2,c3=[('1f2628','5a6462','a3a498'),('2a261a','6b6448','a89f82'),('1e2528','55605f','9a9f98')][k%3];t=(.5+.55*lo).clip(0,1);C=lerp(c_(c1),c_(c2),(t*2).clip(0,1));C=np.where((t>.5)[...,None],lerp(c_(c2),c_(c3),(t*2-1).clip(0,1)),C)*(1+.13*es*(T>.2)+.08*nz(T.shape,(3,3),k))[...,None];C=np.where((np.abs(T-.205+.02*np.cos(A))<.008)[...,None],C*.55,C);mt_=mt('esca',lambda:(lambda m:(setattr(m.p.inputs['Coat Weight'],'default_value',.6),setattr(m.p.inputs['Metallic'],'default_value',.1),m.m)[2])((lambda m:(m.base(m.n('ShaderNodeVertexColor',layer_name='col').outputs[0],.32),m)[1])(M('es'))));grid(X,Y,Z,C.clip(0,1),mt_)
        def al(P,c='4a4a42'): me=bpy.data.meshes.new('al');me.from_pydata([(p[0],p[1],p[2] if len(p)>2 else 0) for p in P],[],[tuple(range(len(P)))]);link(me,mt('ale'+c,lambda:(lambda m:(m.base(m.mix(m.ramp(m.noise(m.coord((3,40,3)),4,3),[(.4,(.2,.2,.2)),(.6,(1,1,1))]),'2c2c28','7c786a'),.5),m.m)[1])(M('al'))))
        yc=.05*math.sin(3.2)*(1 if k%2 else -1);al([(-.205,yc+.012,0),(-.33,yc+.085,.008),(-.285,yc,0),(-.33,yc-.085,.008),(-.205,yc-.012,0)]);al([(.02,-.055,.0),(-.06,-.105,.006),(-.09,-.055,0)]);al([(.09,.02,.043),(.02,.045,.052),(.03,.0,.048)]);al([(-.02,.055,0),(-.07,.09,.005),(-.10,.045,0)])
        ico(.0125,3,mt('ojb',lambda:colmat2('b8a870')),(.155,.014,.027),None,(1,1,.6));ico(.0075,3,mt('ojn',lambda:M('o').base('050505',.08).m),(.155,.0155,.0325))
    e=grupo_r(g,(x,y,z),(R.normal(0,.18),R.normal(0,.08),a));e.scale=(s,)*3
def caja_p2(R):
    W=.86;box('f',W,W,.03,(0,0,.02),MB(1,0,1),(0,0,0),.004)
    for s in(-1,1):
        for i in range(3): box('t',W+.06,.045,.115,(R.uniform(-.01,.01),s*W/2,.07+i*.125),MB(i+s+2,0,0),(0,0,R.normal(0,.004)),.010,.002,R);box('t',.045,W-.04,.115,(s*W/2,0,.07+i*.125),MB(i*2+s+1,1,0),(0,0,R.normal(0,.004)),.010,.002,R)
        for y in(-1,1): box('p',.07,.07,.40,(s*(W/2-.05),y*(W/2-.05),.2),MB(4,2,3),(0,0,0),.012)
        [clavo(s*(W/2-.05),y*(W/2+.0),.375) for y in(-1,1)]
    k=0
    for z,n,q in((.14,16,.27),(.22,16,.26),(.30,14,.22)):
        for i in range(n): pez2(R,R.uniform(-.10,.10),-q+2*q*(i+.5)/n+R.normal(0,.015),R.choice((0,PI))+R.normal(0,.28),R.uniform(.95,1.25),z+R.uniform(0,.035),k);k+=1
def arpon2(R):
    for i,(y,g) in enumerate(((-.18,.02),(.02,-.03),(.20,.025))):
        def f():
            cyl(.026,1.85,MB(i*2,0,2),(-.28,0,0),(0,PI/2,0),r2=.022,seg=16);cyl(.032,.16,IRO(),(.68,0,0),(0,PI/2,0),r2=.018,seg=16);cyl(.013,.46,IRO(),(.93,0,0),(0,PI/2,0),seg=12);me=bpy.data.meshes.new('pu');P=[(1.34,0),(1.17,.032),(1.10,.075),(1.13,.018),(1.10,-.0),(1.13,-.018),(1.10,-.075),(1.17,-.032)];k=len(P);me.from_pydata([(a,b,z) for z in(-.008,.010) for a,b in P],[],[tuple(range(k,2*k)),tuple(reversed(range(k)))]+[(j,(j+1)%k,k+(j+1)%k,k+j) for j in range(k)]);link(me,IRO());soga([(.58+.0011*b,.032*math.cos(b),.032*math.sin(b)) for b in np.linspace(0,TA*7,90)],.007,JAR(),lados=5,suave=0)
        grupo_r(f,(R.uniform(-.05,.05),y,.05),(0,0,g))
    soga([(-1.18,-.20,.06),(-1.40,-.10,.02),(-1.34,.22,.02),(-1.0,.40,.02),(-.5,.42,.02),(-.25,.36,.02)],.015,CABO());rollo(.05,.42,0,.05,4,.013)
def mesa_m2(R):
    n=6;W,L=1.12,1.75;[box('t',L+R.uniform(-.02,.02),W/n-.008,.05,(0,-W/2+(i+.5)*W/n,.74),MB(i,0,3),(0,0,0),.010,.002,R) for i in range(n)];[box('b',.09,W+.02,.04,(s*(L/2-.10),0,.775),MB(3,1,3),(0,0,0),.012) for s in(-1,1)];[clavo(s*(L/2-.10),-W/2+(i+.5)*W/n,.797) for s in(-1,1) for i in range(n)];[box('p',.10,.10,.7,(sx*(L/2-.14),sy*(W/2-.12),.35),MB(4,2,3),(0,0,0),.02) for sx in(-1,1) for sy in(-1,1)]
    def ma():
        a,b=700,480;X,Y=np.meshgrid(np.linspace(-.50,.50,a),np.linspace(-.34,.34,b));bo=np.minimum(.50-np.abs(X),.34-np.abs(Y));h=nz(X.shape,(60,62),31)+.35*nz(X.shape,(14,14),32)+.12*nz(X.shape,(4,4),35);ti=h>.35;pa=nz(X.shape,(30,30),6);C=lerp(c_('8f7444'),c_('cfb988'),(.66+.10*pa+.05*nz(X.shape,(2,2),7)-.75*np.exp(-bo/.018)).clip(0,1));C=np.where(ti[...,None],C*c_('c8a878')*1.35,C);co=np.abs(np.hypot(*np.gradient(h))) ;li=lambda q,w:np.abs(h-q)<w*(co/ .01).clip(.6,3);C=np.where(li(.35,.018)[...,None],c_('3a2614'),C);C=np.where((li(.27,.006)|li(.21,.005))[...,None],C*.72,C)
        gx=(np.abs((X/.125)%1-.5)>.491)|(np.abs((Y/.125)%1-.5)>.491);C=np.where((gx&~ti)[...,None],C*.80,C)
        for ph in range(8): ang=ph*PI/8;d_=np.abs((X+.30)*math.sin(ang)-(Y+.16)*math.cos(ang));C=np.where(((d_<.0010)&~ti)[...,None],C*.78,C)
        rr=np.hypot(X+.30,Y+.16);tt=np.arctan2(Y+.16,X+.30);st=np.abs((tt/(PI/2)+.5)%1-.5)*(PI/2)<.30*(1-rr/.07);C=np.where((st&(rr<.07)|(np.abs(rr-.074)<.0015))[...,None],c_('5a2016'),C)
        t=np.linspace(0,1,24);rx,ry=-.24+.58*t,.20-.30*t+.07*np.sin(t*7)
        for i in range(0,24): C=np.where((np.hypot((X-rx[i])*.8,Y-ry[i])<.0045)[...,None],c_('7a1c12'),C)
        for q in(-1,1): C=np.where(((np.abs((X-rx[-1])+q*(Y-ry[-1]))<.005)&(np.hypot(X-rx[-1],Y-ry[-1])<.028))[...,None],c_('7a1c12'),C)
        C=np.where((np.abs(((X+.5)/.25)%1-.0)<.012)[...,None]*0,C,C);do=.006*np.abs(np.sin((X+.5)*4*PI));Z=.006+do+.05*(np.abs(X)/.5)**14+.03*(np.abs(Y)/.34)**12+.003*pa;grid(X,Y,Z,(C*(1-.18*np.exp(-(((X+.25)%.25-.0)/.004)**2))[...,None]).clip(0,1),mt('per',lambda:colmat(.9,.15,40,.2)),bo>.004*(1+nz(X.shape,(5,5),8)))
    grupo_r(ma,(-.10,.03,.768),(0,0,.05))
    def comp(x,y,g): [(cyl(.010,.24,LA(),(.115*math.cos(q),.115*math.sin(q),.012),(0,PI/2,q),r2=.003,seg=10)) for q in(-.16,.16)];cyl(.018,.03,LA(),(0,0,.018),seg=16)
    grupo_r(lambda:comp(0,0,0),(.24,.22,.80),(0,0,-1.1));grupo_r(lambda:bitchica(),(.60,-.34,.77),(0,0,.4));catal2(R,(.40,.42,.81),.10,.75);cyl(.062,.02,LA(),(-.72,.40,.776),seg=30);cyl(.030,.10,mt('cera',lambda:colmat2('cbbd94')),(-.72,.40,.83),seg=18);cyl(.003,.03,NEG(),(-.72,.40,.893),seg=6);cyl(.045,.07,mt('tin',lambda:M('t').base('1c1a18',.25).m),(-.70,-.34,.80),seg=8,smooth=False);cyl(.024,.006,NEG(),(-.70,-.34,.838),seg=16)
def bitchica():
    sector(.055,.075,0,TA,0,.035,LA());cyl(.058,.02,mt('esf',lambda:colmat2('cfc096')),(0,0,.015),seg=36)
    for q,c in((0,'8a1f16'),(PI,'20242a')): me=bpy.data.meshes.new('ag');c1,s1=math.cos(q),math.sin(q);me.from_pydata([(.048*c1,.048*s1,.029),(-.008*s1,.008*c1,.029),(.008*s1,-.008*c1,.029)],[],[(0,1,2)]);link(me,mt('ag'+c,lambda:colmat2(c)))
def catal2(R,loc=(0,0,.07),rot=.3,s=1.):
    def g():
        X=[-.40,-.40,-.37,-.365,-.36,-.17,-.165,-.13,-.125,-.12,.03,.035,.07,.075,.08,.29,.295,.34,.345,.345];r=[.0,.032,.036,.036,.028,.029,.042,.042,.036,.037,.038,.050,.050,.045,.046,.048,.056,.056,.050,.036];T,A=np.meshgrid(np.linspace(0,1,190),np.linspace(0,TA,48),indexing='ij');q=np.linspace(0,1,len(X));xx=np.interp(T,q,X);rr=np.interp(T,q,r);grid(xx,rr*np.cos(A),rr*np.sin(A),np.ones((*T.shape,3)),LA());cyl(.0495,.20,mt('cue2',lambda:(lambda m:(m.base(m.ramp(m.noise(m.coord(),12,8,.7),[(.3,'1c0f08'),(.55,'43281a'),(.75,'6d4630')]),.6).bump(m.noise(m.coord(),30,5),.4,.01),m.m)[1])(M('cu'))),(.185,0,0),(0,PI/2,0),seg=40);[aro(x,0,0,.0500,.004,JAR(),(0,PI/2,0)) for x in(.10,.27)]
    e=grupo_r(g,loc,(0,0,rot));e.scale=(s,)*3
# ---- banderas ----
def calavera(n,m):
    import cairo;s=cairo.ImageSurface(cairo.FORMAT_A8,n,m);g=cairo.Context(s);g.translate(n*.47,m*.47);z=m/2.15;g.scale(z,z);g.set_line_cap(cairo.LINE_CAP_ROUND)
    for q in(-1,1):
        g.save();g.translate(0,.34);g.rotate(q*.40);g.set_line_width(.095);g.move_to(-.60,0);g.line_to(.60,0);g.stroke()
        for a in(-1,1):
            for b in(-1,1): g.arc(a*.64,b*.065,.078,0,7);g.fill()
        g.restore()
    g.move_to(-.36,-.18);g.curve_to(-.38,-.62,.38,-.62,.36,-.18);g.curve_to(.36,.02,.26,.06,.22,.12);g.line_to(.19,.33);g.curve_to(.10,.38,-.10,.38,-.19,.33);g.line_to(-.22,.12);g.curve_to(-.26,.06,-.36,.02,-.36,-.18);g.fill();g.set_operator(cairo.OPERATOR_CLEAR)
    for q in(-1,1): g.save();g.translate(q*.155,-.10);g.rotate(q*.25);g.scale(1,.85);g.arc(0,0,.105,0,7);g.fill();g.restore()
    g.move_to(0,.0);g.line_to(-.05,.11);g.line_to(0,.09);g.line_to(.05,.11);g.fill();g.set_line_width(.016)
    for q in(-.12,-.06,0,.06,.12): g.move_to(q,.20);g.line_to(q*.95,.34);g.stroke()
    g.move_to(-.17,.235);g.line_to(.17,.235);g.stroke();s.flush();return np.frombuffer(bytes(s.get_data()),np.uint8).reshape(m,s.get_stride())[:,:n]/255.
def band(k,tipo):
    def f(R):
        def col(u,v):
            m,n=u.shape;ori={'ban1':1}.get(k,1)
            if tipo=='pirata': a=calavera(n,m);w=nz(u.shape,(5,5),3)+.6*nz(u.shape,(1.5,1.5),4);C=lerp(c_('141315'),c_('b9b09a'),a*(1-.55*(w>1.25)))
            elif tipo=='roja': C=np.broadcast_to(c_('47150f'),(*u.shape,3)).copy();b=(v<.10)|(v>.90);C[b]=c_('7a5f2e');r=np.hypot((u-.45)*1.6,v-.5);C[(np.abs(r-.20)<.022)]=c_('7a5f2e');t=np.arctan2(v-.5,(u-.45)*1.6);C[(r<.15*(.62+.38*np.cos(t*4)))]=c_('7a5f2e')
            else: C=np.where((v<.5)[...,None],c_('1f3444'),c_('b3a689')).copy()
            C=C*(1-.35*np.exp(-np.minimum.reduce([u*1.7,(1-u)*1.7,v,1-v])/.012))[...,None];return sucio(C,u,v,9,.65)
        ke=lambda u,v:u<1-(.05+.035*np.maximum(-1,nz(u.shape,(7,300),6))) if tipo!='azul' else 1-np.abs(v-.5)*2*0>u-1+ .22*(1-np.abs(v-.5)*2)
        pano(k,col,keep=ke);a=np.array([-.16,0,.62]);b=np.array([-.86,0,1.31]);d=b-a;T=a-d*1.0;H=b+d*.14;c=(T+H)/2;L=float(np.linalg.norm(H-T));dd=(H-T)/L;cyl(.036,L,MB(1,0,2),tuple(c),(0,-math.acos(dd[2]),0),r2=.026,seg=18);ico(.055,4,LA(),tuple(H+dd*.03),None,(1,1,1));[aro(*(a+d*t),.040,.010,JAR(),(0,-math.acos(dd[2]),0)) for t in(.02,.5,.98)];soga([a+d*.0+[0,.05,0],a-d*.35+[0,.05,.02],a-d*.7+[0,.045,0]],.009,CABO(),lados=6)
    return f
def gallard(R): ondea(-.2,-.3,0,'gal',1.05,0,'4a1712',0);cyl(.06,2.0,MB(1,2,2),(-.55,-.33,.2),r2=.05,seg=22);ico(.075,4,LA(),(-.55,-.33,1.25))
def escud(R):
    for i in range(5): a,b=ESC[i];rodela((i-2)*.60,0,.30+.012*(i%2),a,b,i*5+2,(-.62,0,.4*i),i%4,.98)
    box('rg',3.1,.09,.07,(0,.25,.44),MB(3,0,3),(0,0,0),.015);[soga([((i-2)*.60+q,.20,.42),((i-2)*.60+q,.25,.49),((i-2)*.60+q,.31,.42)],.012,CABO(),lados=6) for i in range(5) for q in(-.03,.03)]
def plancha2(R): [box('t',3.3+R.uniform(-.05,.05),.232,.055,(0,y,.45),MB(i*2,0,0),(0,0,R.normal(0,.002)),.012,.003,R) for i,y in enumerate((-.24,0,.24))];[box('l',.07,.74,.045,(x,0,.495),MB(i,1,3),(0,0,R.normal(0,.01)),.010,.002,R) for i,x in enumerate(np.linspace(-1.35,1.35,8))];[clavo(x,y+q,.52) for x in np.linspace(-1.35,1.35,8) for y in(-.24,0,.24) for q in(-.05,.05)];[box('f',.10,.76,.02,(s*1.60,0,.485),IRO(),(0,0,0),.006) for s in(-1,1)]
def boya2(R):
    def pin(h): 
        m=M('bo');v=m.coord();w=m.noise(v,3.2,10,.75);col=m.mix(m.noise(v,2,6),h,tuple(min(1,x*1.5) for x in S(h)));mo=m.ramp(w,[(.55,(0,0,0)),(.60,(1,1,1))]);col=m.mix(mo,col,m.ramp(m.noise(v,18,8),[(.3,'2c170c'),(.7,'7a4a2a')]));col=m.mix(1.,col,ao(m,.12,.8),'MULTIPLY');m.base(col,.5).bump(w,.3,.02);return m.m
    A=mt('bya',lambda:pin('5e160f'));B=mt('byb',lambda:pin('6f6757'));T,An=np.meshgrid(np.linspace(0,1,60),np.linspace(0,TA,97),indexing='ij');r=.46*np.sin((T*.86+.02)*PI/1.76)**.6*(T<1);
    for i in range(6):
        k=slice(i*16,i*16+17);t=np.linspace(0,1,40);TT,AA=np.meshgrid(t,np.linspace(i*TA/6,(i+1)*TA/6,17),indexing='ij');rr=.10+.36*np.sin(TT*PI/2);zz=.30*np.cos(TT*PI/2)**.8;grid(rr*np.cos(AA),rr*np.sin(AA),zz+.02,np.ones((*TT.shape,3)),A if i%2 else B);a=i*TA/6;soga([((.10+.36*math.sin(q))*math.cos(a),(.10+.36*math.sin(q))*math.sin(a),.03+.30*math.cos(q)**.8) for q in np.linspace(0,PI/2,10)],.012,IRO(),lados=8);ico(.02,2,IRO(),(.24*math.cos(a+.1),.24*math.sin(a+.1),.30))
    aro(0,0,.05,.465,.030,IRO());cyl(.105,.08,IRO(),(0,0,.34),seg=28);cyl(.028,.6,IRO(),(0,0,.62),seg=14);[soga([(.09*math.cos(a),.09*math.sin(a),.36),(.075*math.cos(a),.075*math.sin(a),.75),(.02,0,.92)],.010,IRO(),lados=6) for a in np.arange(4)*PI/2];ico(.075,4,A,(0,0,.94))
    [soga([(.47*math.cos(a+b),.47*math.sin(a+b),.13-.07*math.sin(b/.85*PI)) for b in np.linspace(0,.85,10)],.018,CABO()) for a in np.arange(6)*PI/3+.12]
def madpil(): return mt('pil2',lambda:(lambda m:(m.base(m.mix(1.,m.mix(m.ramp(m.noise(m.coord(),2.4,9,.75),[(.52,(0,0,0)),(.66,(.7,.7,.7))]),m.ramp(m.noise(m.coord((8,8,.7)),1.6,9,.7),[(.3,'1d140d'),(.55,'4c3a28'),(.75,'7a6448')]),'39472a'),ao(m),'MULTIPLY'),.8).bump(m.noise(m.coord((8,8,.7)),5,8,.7),.6,.03),m.m)[1])(M('pi')))
def tapa(x,y,r,z,k=1):
    n=170;g=np.linspace(-r,r,n);X,Y=np.meshgrid(g,g);q=np.hypot(X,Y);t=np.arctan2(Y,X);w=nz(X.shape,(18,18),k);an=np.sin((q/r)*46+w*1.6);gr=np.abs(((t+w*.12)/(TA/7))%1-.5)<.022*(1+q/r);C=lerp(c_('4a3722'),c_('a58d66'),(.62+.20*an+.12*nz(X.shape,(4,4),k+1)-.55*(q/r)**8).clip(0,1));C=np.where((gr&(q>.15*r))[...,None],C*.35,C);o=grid(X,Y,.02*(1-(q/r)**6)-.012*gr,C.clip(0,1),mt('tapa',lambda:colmat(.9,.4,40,.2)),q<r*.985);o.location=(x,y,z);return o
def pilo2(R):
    for i,(x,y,h) in enumerate(((-.18,-.11,.9),(.18,-.10,1.0),(0,.19,1.1))): cyl(.175,h,madpil(),(x,y,h/2),r2=.165,seg=36);tapa(x,y,.166,h-.002,i+3)
    P=[(.37*math.cos(a)*(1+.05*math.sin(3*a)),.02+.36*math.sin(a)*(1+.03*math.sin(3*a)),.52+.052*a/TA) for a in np.linspace(0,TA*5,300)];soga(une(P,[(.42,.14,.76),(.50,-.02,.60),(.52,-.22,.30),(.44,-.40,.05)]),.027,CABO(),suave=0)
def bola2(R): sector(0,.25,0,TA,0,.05,IRO());[ico(.022,2,IRO(),(.20*math.cos(a),.20*math.sin(a),.055)) for a in np.arange(6)*PI/3];T,A=np.meshgrid(np.linspace(0,1,60),np.linspace(0,TA,48),indexing='ij');r=np.interp(T,[0,.08,.5,.72,.80,.92,1],[.17,.135,.115,.13,.175,.15,0]);grid(r*np.cos(A),r*np.sin(A),.05+np.interp(T,[0,.72,.8,.92,1],[0,.36,.41,.47,.475]),np.ones((*T.shape,3)),IRO());soga(une([(.148*math.cos(a),.148*math.sin(a),.09+.052*a/TA) for a in np.linspace(0,TA*4,200)],[(.17,.12,.26),(.33,.16,.08),(.62,-.02,.03),(.95,-.18,.03),(1.28,-.02,.03),(1.6,.05,.03)]),.026,CABO(),suave=0)
def flota2(R):
    for i in range(12): a=R.normal(0,.9);x,y=R.uniform(-1.25,1.25),R.uniform(-.85,.85);l=R.uniform(.4,1.3);box('v',l,R.uniform(.12,.21),.05,(x,y,.03+i*.028),MB(i,0,(0,1,3)[i%3]),(R.normal(0,.06),R.normal(0,.04),a),.010,.005,R);e=np.array([math.cos(a),math.sin(a)])*l/2;[cyl(.018,R.uniform(.08,.22),MB(i,0,(0,1,3)[i%3]),(x+e[0]*1.05+R.normal(0,.03),y+e[1]*1.05+R.normal(0,.03),.03+i*.028),(0,PI/2,a),r2=.002,seg=5) for _ in range(3)]
    barrilr(R,1.05,.6,.95,.4,1,0);grupo_r(lambda:caja_(R,s=.8),(-1.15,-.5,.05),(.12,.1,.5));e=pano('ban1',lona(W=1.6,pan=.4,riz=(),f=.9),keep=lambda u,v:(u>.05+.05*nz(u.shape,(9,90),3))&(u<.9+.05*nz(u.shape,(9,90),4)),Z=lambda A:np.stack([A[...,0]+.4,A[...,1]-.9,.30+.12*(A[...,2]-A[...,2].mean())],-1));soga([(-1.6,.5,.02),(-1.1,.75,.02),(-.7,.45,.05),(-.2,.7,.30),(.3,.55,.36)],.022,CABO())
V=[('barco_vela',3.0,5.0,con_verga('vela1',3.8)),('barco_vela_grande',4.8,6.8,con_verga('vela2',5.6,seed=3)),('barco_vela_rayada',3.4,5.4,con_verga('vela3',4.2,ray='5a1d16',seed=5)),('barco_vela_negra',3.4,5.4,con_verga('vela4',4.2,1.,1,col='2a2828',f=.45,seed=8)),('barco_vela_recogida',1.0,4.8,v_rec),('barco_foque',4.9,2.3,v_foq),('barco_mastil',1.2,1.2,m_pal),('barco_mastil_cofa',2.4,2.4,m_cof),('barco_baupres',4.4,1.9,m_bau),('barco_jarcia',2.9,2.0,m_jar),('barco_mastil_caido',4.8,3.6,m_cai)]
D=[('barco_timon',1.7,1.7,timon2),('barco_cana_de_timon',3.0,.8,cana2),('barco_bitacora',.9,1.0,bitac2),('barco_cabrestante',3.4,2.8,cabre2),('barco_escotilla_reja',2.0,1.7,e_reja),('barco_escotilla_abierta',4.3,1.7,e_abie),('barco_escotilla_cerrada',2.0,1.7,e_cerr),('barco_ancla_grande',2.6,2.1,ancla2),('barco_canon',2.4,1.5,canon2(0)),('barco_canon_bronce',2.4,1.5,canon2(1)),('barco_falconete',1.7,.6,falco2),('barco_balas',1.2,.9,balas2),('barco_cornamusa',1.3,.8,cornam2),('barco_cabo',2.3,1.4,cabo2),('barco_remo',3.0,.5,remo3),('barco_banco',.6,1.5,banco2),('barco_banco_con_remos',.8,6.2,banco_r2),('barco_cabeza_dragon',2.7,1.1,dragon3),('barco_farol',1.6,.7,farol2),('barco_bote_tapado',4.4,2.1,bote_t2),('barco_red',3.1,2.6,red2),('barco_caja_pescado',1.2,1.2,caja_p2),('barco_arpones',3.0,1.3,arpon2),('barco_mesa_mapas',2.1,1.4,mesa_m2),('barco_catalejo',1.0,.6,catal2),('barco_bandera_pirata',2.7,4.0,band('ban3','pirata')),('barco_bandera_roja',2.7,4.0,band('ban1','roja')),('barco_bandera_azul',2.7,4.0,band('ban2','azul')),('barco_gallardete',3.6,3.6,gallard),('barco_escudos',3.4,1.2,escud),('barco_plancha',3.6,1.0,plancha2),('barco_boya',1.3,1.3,boya2),('barco_pilotes',1.2,1.1,pilo2),('barco_bolardo',3.8,.9,bola2),('barco_tablas_flotando',4.8,3.6,flota2)]
T=[('t_cub',4,4,suelo2(0)),('t_cubo',4,4,suelo2(1))]
if __name__=='__main__':
    q,spp,ppu=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]);so=set(sys.argv[4:]);l=dict(V=V,D=D,T=T)[q];l=[x for x in l if not so or x[0].replace('barco_','') in so];mar.FIJO=q=='T'
    for l in ([l] if q!='T' else [[x] for x in l]): hoja(l,spp,ppu,{'V':14,'D':16,'T':12}[q],1.6 if q=='T' else .4,sum(map(ord,q)))
