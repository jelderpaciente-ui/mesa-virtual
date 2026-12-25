from cosas import *
G={}
def g(n,w,h,f,glow=None): G[n]=(w,h,f,glow)
def CH(k=0): return mt('ch%d'%k,lambda:chapa(*[('8d949b','b3bac0','d0d5d9'),('2a2e33','3d434a','545c64'),('6a7078','8b929a','a9b0b7'),('7a2a1a','a8452a','c4694a'),('8a6a1e','b8922e','d4b458'),('24425a','3a6484','5f8cab'),('3f4a34','5c6a4a','7e8c68'),('b9b2a2','d2ccbe','e6e1d6')][k]))
def NE(c,e=1.6): return mt('ne%s%s'%(c,e),lambda:neon(c,e))
def VI(c='10303f'): return mt('vi'+c,lambda:vid(c))
AZ,RO,VE,NA,MO='2a9bff','ff3020','30ff70','ff9a20','b050ff'
def cs(pts,z0,z1,m,bev=.02,mir=1,esc=1):
    """poligono extruido; mir: refleja en x"""
    P=[(x,y) for x,y in pts]
    if mir: P=P+[(-x,y) for x,y in reversed(P) if abs(x)>1e-4]
    n=len(P);me=bpy.data.meshes.new('c');me.from_pydata([(x*esc,y*esc,z) for z in(z0,z1) for x,y in P],[],[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]);me.update();import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free();o=link(me,m);v=o.modifiers.new('b','BEVEL');v.width=bev;v.segments=2;v.limit_method='ANGLE';return o
def dentro(P,x,y):
    c=False;n=len(P)
    for i in range(n):
        (a,b),(q,e)=P[i],P[i-1]
        if (b>y)!=(e>y) and x<(q-a)*(y-b)/(e-b)+a: c=not c
    return c
def det(R,P,z,n,ks=(1,2),smin=.03,smax=.14,sim=1,alto=.03):
    """detalles mecanicos sobre el casco, simetricos"""
    X=[p[0] for p in P];Y=[p[1] for p in P];k=0;T=0
    while k<n and T<n*12:
        T+=1;x,y=R.uniform(min(X),max(X)),R.uniform(min(Y),max(Y));a,b=R.uniform(smin,smax),R.uniform(smin,smax)
        if not all(dentro(P,x+u*a*.65,y+v*b*.65) for u in(-1,1) for v in(-1,1)): continue
        k+=1;h_=R.uniform(.008,alto)
        for s in((1,-1) if sim else(1,)): box('d',a,b,h_,(s*x,y,z+h_/2),CH(ks[R.integers(len(ks))]),(0,0,0),.005)
def lin(x0,y0,x1,y1,z,w=.008,m=None): L=math.hypot(x1-x0,y1-y0);box('l',L,w,.004,((x0+x1)/2,(y0+y1)/2,z),m or cz('14171a'),(0,0,math.atan2(y1-y0,x1-x0)),.0008)
def motor(x,y,z,r,L=.3,c=AZ,m=1): cyl(r,L,CH(m),(x,y,z),(P2_,0,0),seg=36);aro(x,y-L/2,z,r*.92,r*.13,CH(2),(P2_,0,0));ico(1,4,NE(c,2.2),(x,y-L/2-.02,z),None,(r*.72,r*1.5,r*.72))
def cabina(x,y,z,a,b,h_=.12,c='0c2836'): ico(1,5,VI(c),(x,y,z),None,(a,b,h_));[box('m',.012,b*1.9,.01,(x+s*a*.0,y,z+h_*.98),CH(1),(0,0,0),.003) for s in(0,)];box('m',a*1.9,.012,.01,(x,y+b*.1,z+h_*.95),CH(1),(0,0,0),.003)
# ---- pisos sin costura 3x3 m
def piso(t):
    def f(R):
        B=1.5;ms=[CH(1),CH(2)]
        box('b',3.3,3.3,.05,(0,0,-.06),cz('0c0e10'))
        rg=range(-1,2)
        if t in('placas','blanco','peligro','luces'):
            n=2 if t!='blanco' else 4;c=3/n
            for i in range(n):
                for j in range(n):
                    x,y=-B+(i+.5)*c,-B+(j+.5)*c;k={'placas':CH(2),'blanco':CH(0),'peligro':CH(1),'luces':CH(1)}[t]
                    if t=='placas' and (i%2+j%2)%2: [box('p',c/2-.018,c-.018,.05,(x+s*c/4,y,0),k,(0,0,0),.012) for s in(-1,1)]
                    else: box('p',c-.018,c-.018,.05,(x,y,0),k,(0,0,0),.012)
                    e=c/2-.09
                    if t!='blanco': [cyl(.014,.006,CH(1) if t=='placas' else CH(2),(x+a*e,y+b*e,.028),seg=12) for a in(-1,1) for b in(-1,1)]
                    if t=='luces': box('z',c*.55,.03,.01,(x,y,.027),NE(AZ),(0,0,0),.003)
                    if t=='peligro': 
                        for q in range(-9,10):
                            pass
        if t=='peligro':
            for s in(-1,1):
                box('f',3.3,.22,.012,(0,s*1.22,.028),CH(4),(0,0,0),.002)
                for i in range(-9,10): cs([(i*.25-.06,s*1.22-.11),(i*.25+.06,s*1.22-.11),(i*.25+.17,s*1.22+.11),(i*.25+.05,s*1.22+.11)],.034,.037,cz('121314'),.001,0)
        if t=='rejilla':
            box('l',3.3,.9,.02,(0,0,-.03),NE('163a5a',.5));[box('r',.03,3.3,.05,(-B+i*.1,0,0),CH(2),(0,0,0),.006) for i in range(0,31)];[box('r',3.3,.025,.045,(0,-B+i*.25,.0),CH(1),(0,0,0),.006) for i in range(0,13)];[box('r',3.3,.07,.07,(0,-B+i*1.5,.01),CH(1),(0,0,0),.01) for i in range(3)]
        if t=='hexagonal':
            a=.5;h_=3/6 # filas .5 ; hex alargado para cerrar en 3 m
            for i in range(-1,8):
                for j in range(-1,8):
                    x,y=-B+i*.5+(.25 if j%2 else 0),-B+j*.5
                    if abs(x)>1.77 or abs(y)>1.8: continue
                    r=.285;cs([(x+r*math.sin(k*1.0472)*.96,y+r*math.cos(k*1.0472)*1.08) for k in range(6)],-.02,.025,CH([2,1,2,0][(i%6+2*(j%6))%4]),.012,0)
    return f
for t in('placas','blanco','peligro','luces','rejilla','hexagonal'): g('piso_'+t,3,3,piso(t))
# ---- tuberias 1.5 m
def tubo_(ds):
    def f(R):
        m=CH(2);z=.16;r=.11
        for q in ds:
            x,y,a=DIR_[q];cyl(r,.75,m,(x*.375,y*.375,z),(P2_,0,a+P2_),seg=32);[cyl(r*1.3,.06,CH(1),(x*p,y*p,z),(P2_,0,a+P2_),seg=32) for p in(.72,.30)]
        if len(ds)==2 and set(ds) in({'izquierda','derecha'},{'arriba','abajo'}): cyl(r*1.02,.10,CH(3),(0,0,z),(P2_,0,DIR_[ds[0]][2]+P2_),seg=32)
        else: ico(r*1.3,4,m,(0,0,z))
        if len(ds)>2: aro(0,0,z+.16,.10,.013,CH(3));[box('r',.19,.012,.012,(0,0,z+.16),CH(3),(0,0,a),.003) for a in(0,1.05,2.1)]
    return f
DIR_={'derecha':(1,0,0),'arriba':(0,1,P2_),'izquierda':(-1,0,math.pi),'abajo':(0,-1,-P2_)}
g('tuberia_horizontal',1.5,1.5,tubo_(('izquierda','derecha')));g('tuberia_vertical',1.5,1.5,tubo_(('arriba','abajo')));g('tuberia_cruz',1.5,1.5,tubo_(tuple(DIR_)))
for a in('arriba','abajo'):
    for b in('derecha','izquierda'): g(f'tuberia_esquina_{a}_{b}',1.5,1.5,tubo_((a,b)))
for q,o in(('arriba','abajo'),('abajo','arriba'),('derecha','izquierda'),('izquierda','derecha')): g(f'tuberia_T_{q}',1.5,1.5,tubo_(tuple(x for x in DIR_ if x!=o)))
def barrera(c,v):
    def f(): [cyl(.07,.6,CH(1),(s*.66,0,.3),seg=24) for s in(-1,1)];[cyl(.035,.02,NE(c),(s*.66,0,.61),seg=20) for s in(-1,1)];[box('e',1.2,.018,.02,(0,0,.1+i*.12),NE(c,1.3),(0,0,0),.003) for i in range(5)]
    return lambda R:grupo(f,(0,0,0),P2_ if v else 0)
for n,c in(('azul',AZ),('roja',RO)): g(f'barrera_energia_{n}_horizontal',1.5,.9,barrera(c,0),[(0,0,.42,c,.45)]);g(f'barrera_energia_{n}_vertical',.9,1.5,barrera(c,1),[(0,0,.42,c,.45)])
# ---- mobiliario
def botones(R,x0,x1,y0,y1,z,n):
    for i in range(n): x,y=R.uniform(x0,x1),R.uniform(y0,y1);c=[AZ,RO,VE,NA,'d0d8e0'][R.integers(5)];(box('b',.035,.02,.012,(x,y,z),NE(c,1.1),(0,0,0),.003) if R.random()<.6 else cyl(.011,.012,NE(c,1.1),(x,y,z),seg=12))
def pantalla(x,y,z,w,h_,c,R,rot=0):
    def f():
        box('m',w+.04,h_+.04,.03,(0,0,0),CH(1),(0,0,0),.008);box('s',w,h_,.006,(0,0,.016),NE({'a':'0a3a66','v':'0a4a24','r':'5a120a'}[c],.5),(0,0,0),.002);q=NE({'a':'7ac8ff','v':'7affa0','r':'ff9a70'}[c],1.2)
        for i in range(5): l=R.uniform(.25,.8)*w*.8;box('t',l,h_*.035,.003,(-w*.42+l/2,h_*.36-i*h_*.15,.021),q,(0,0,0),.0005)
        P=[(-w*.4+k*w*.8/14,-h_*.36+h_*.13*R.random(),.022) for k in range(15)];rope(P,.0028,q)
    grupo(f,(x,y,z),rot)
def consola(R,L=1.6,c='a'): box('b',L,.6,.7,(0,0,.35),CH(1),(0,0,0),.03);box('t',L-.04,.56,.05,(0,0,.72),CH(2),(0,0,0),.015);n=round(L/.5);[pantalla(-L/2+(i+.5)*L/n,.12,.76,L/n-.1,.22,['a','v','r'][(i+(c=='r'))%3],R) for i in range(n)];botones(R,-L/2+.1,L/2-.1,-.22,-.06,.75,int(26*L))
g('consola',1.8,.8,consola);g('consola_larga',3.2,.8,lambda R:consola(R,3.0));g('consola_vertical',.8,1.8,lambda R:grupo(lambda:consola(R),(0,0,0),P2_))
def cons_c(R):
    sector(1.0,1.6,.3,math.pi-.3,0,.72,CH(1));sector(1.03,1.57,.33,math.pi-.33,.70,.75,CH(2));[pantalla(1.42*math.cos(a),1.42*math.sin(a),.78,.34,.2,'avr'[i%3],R,a-P2_) for i,a in enumerate(np.linspace(.52,math.pi-.52,6))]
    for i in range(80): a=R.uniform(.4,math.pi-.4);r=R.uniform(1.08,1.26);cyl(.012,.012,NE([AZ,RO,VE,NA,'d0d8e0'][R.integers(5)],1.1),(r*math.cos(a),r*math.sin(a),.755),seg=12)
g('consola_curva',3.4,1.9,lambda R:grupo(lambda:cons_c(R),(0,-.85,0)))
def esfera(r,z,cf,seed,mat=None,n=200):
    a=np.linspace(0,6.2832,2*n);b=np.linspace(0,math.pi/2+.1,n);A_,B_=np.meshgrid(a,b);X,Y,Z=np.sin(B_)*np.cos(A_),np.sin(B_)*np.sin(A_),np.cos(B_);h_=np.array([noise.fractal(Vector((x*1.7+seed*3.1,y*1.7,z_*1.7)),1,2,7) for x,y,z_ in zip(X.ravel(),Y.ravel(),Z.ravel())]).reshape(X.shape);return grid(X*r,Y*r,Z*r+z,cf(X,Y,Z,h_),mat or mt('pl',lambda:colmat(.8)))
def holo(R,q):
    cyl(.9,.6,CH(1),(0,0,.3),seg=72);aro(0,0,.6,.86,.045,CH(2));cyl(.78,.02,cz('06121c'),(0,0,.61),seg=72);z=NE('3ab0ff',1.0);[aro(0,0,.625,r_,.004,z) for r_ in(.25,.45,.62,.76)];[box('l',1.5,.004,.003,(0,0,.625),z,(0,0,a),.0005) for a in np.arange(6)*.5236]
    if q=='p':
        m=NE('5ac8ff',1.1);r_=.36;[aro(0,0,1.0,r_*s,.006,m) for s in(1,)];[aro(0,0,1.0+r_*math.sin(t),r_*math.cos(t),.004,m) for t in(.35,.7,1.05,1.3)]
        for k in range(6): a=k*math.pi/6;rope([(r_*math.cos(t)*math.cos(a),r_*math.cos(t)*math.sin(a),1.0+r_*math.sin(t)) for t in np.linspace(0,math.pi,24)],.004,m)
        aro(0,0,1.0,.56,.008,NE(NA,1.1),(.35,.2,0));ico(.035,3,NE(NA,1.4),(.40,.40,1.1))
    else:
        for i in range(520): t=R.random()**.6;a=t*7+(i%2)*math.pi+R.normal(0,.16);ico(R.uniform(.004,.010),1,NE(['7ad0ff','ffffff','ffd08a'][i%3],1.4),(.68*t*math.cos(a),.68*t*math.sin(a),.85))
        ico(.07,3,NE('ffe0a0',1.6),(0,0,.85),None,(1,1,.5))
    for i in range(10): a=i*.6283;box('b',.12,.05,.03,(.99*math.cos(a),.99*math.sin(a),.52),CH(2),(0,0,a+P2_),.008)
g('holomesa_planeta',2.2,2.2,lambda R:holo(R,'p'),[(0,0,1.05,AZ,.3)]);g('holomesa_galaxia',2.2,2.2,lambda R:holo(R,'g'),[(0,0,1.05,AZ,.3)])
def silla_p(R,c='1c2024'): cyl(.22,.06,CH(1),(0,0,.03),seg=40);cojin(R,0,-.02,.42,.27,.27,.09,c);cojin(R,0,.27,.6,.27,.09,.26,c);cojin(R,0,.33,.92,.14,.07,.08,c);[(box('a',.09,.42,.05,(s*.33,-.02,.62),CH(2),(0,0,0),.02),botones(R,s*.33-.02,s*.33+.02,-.18,-.02,.65,4)) for s in(-1,1)]
g('silla_piloto',.9,.9,silla_p);g('silla_piloto_roja',.9,.9,lambda R:silla_p(R,'5a1410'))
def capsula(R,c,int_=0):
    cs([(.0,1.15),(.36,1.05),(.48,.75),(.48,-.8),(.36,-1.08),(0,-1.15)],0,.42,CH(0),.06);cs([(.0,1.0),(.27,.92),(.36,.68),(.36,-.72),(.26,-.92),(0,-.98)],.42,.45,CH(1),.01);g_=mt('gc'+c,lambda:poc2(c));ico(1,5,g_,(0,0,.44),lambda v:(abs(v.x)**3+abs(v.y)**3+abs(v.z)**2)**-.4,(.29,.80,.14));[box('b',.05,.16,.05,(s*.44,y,.42),CH(1),(0,0,0),.012) for s in(-1,1) for y in(-.5,.5)];pantalla(0,-1.02,.46,.2,.09,'a',R)
def poc2(c): g_=M('p').base(c,.04);g_.p.inputs['Coat Weight'].default_value=1;g_.p.inputs['Emission Color'].default_value=(*S(c),1);g_.p.inputs['Emission Strength'].default_value=.3;return g_.m
g('capsula_sueno',1.2,2.5,lambda R:capsula(R,'2a7a9a'),[(0,0,1.2,AZ,.22)]);g('capsula_medica_verde',1.2,2.5,lambda R:capsula(R,'2a9a5a'),[(0,0,1.2,VE,.22)])
def camilla(R): box('b',.85,2.0,.5,(0,0,.25),CH(0),(0,0,0),.05);cojin(R,0,-.05,.54,.36,.92,.05,'8fa8b0');cojin(R,0,.72,.62,.25,.15,.05,'d0d8dc');[box('r',.03,1.1,.05,(s*.44,-.1,.62),CH(2),(0,0,0),.01) for s in(-1,1)];rope([(.45,.9,.5),(.62,.8,1.0),(.45,.45,1.3),(.15,.25,1.3)],.028,CH(2));cyl(.12,.05,CH(1),(.12,.22,1.3),seg=36);cyl(.09,.01,NE('d0ecff',1.2),(.12,.22,1.33),seg=36)
g('camilla_medica',1.5,2.2,camilla)
def reactor(R,c=AZ):
    cyl(1.05,.25,CH(1),(0,0,.12),seg=96);aro(0,0,.26,1.0,.05,CH(2));cyl(.42,.9,NE(c,1.1),(0,0,.6),seg=64);aro(0,0,1.0,.42,.06,CH(1));cyl(.36,.08,CH(2),(0,0,1.06),seg=48);cyl(.16,.03,NE(c,2),(0,0,1.11),seg=40)
    for i in range(8): a=i*.7854;box('b',.52,.13,.16,(.72*math.cos(a),.72*math.sin(a),.36),CH(2 if i%2 else 3),(0,0,a),.02);cyl(.05,.05,NE(c),(.9*math.cos(a+.39),.9*math.sin(a+.39),.28),seg=20)
g('reactor',2.6,2.6,reactor,[(0,0,1.28,AZ,.4)]);g('reactor_inestable',2.6,2.6,lambda R:reactor(R,RO),[(0,0,1.28,RO,.45)])
def genera(R): box('b',1.2,.9,.8,(0,0,.4),CH(1),(0,0,0),.03);[box('a',.9,.03,.05,(0,-.28+i*.08,.82),CH(2),(0,0,0),.008) for i in range(8)];[cyl(.09,.9,CH(3),(s*.5,0,.82),(P2_,0,0),seg=28) for s in(-1,1)];botones(R,-.3,.3,-.42,-.36,.82,8)
g('generador',1.5,1.1,genera)
def cargo(R,k,L=.9,W_=.9,n=None):
    box('b',L,W_,.7,(0,0,.35),CH(k),(0,0,0),.03);[box('e',.13,.13,.74,(a*(L/2-.05),b*(W_/2-.05),.36),CH(1),(0,0,0),.02) for a in(-1,1) for b in(-1,1)];m=max(3,round(L/.18));[box('r',.035,W_-.32,.03,(-L/2+.16+i*(L-.32)/(m-1),0,.71),CH(k),(0,0,0),.008) for i in range(m)];box('p',.24,.14,.03,(0,0,.735),CH(1),(0,0,0),.008);box('z',.12,.02,.01,(0,0,.755),NE([AZ,NA,VE][k%3]),(0,0,0),.002)
for n,k in(('gris',2),('roja',3),('amarilla',4),('azul',5),('verde',6)): g('caja_carga_'+n,1.05,1.05,lambda R,k=k:cargo(R,k))
for n,k in(('rojo',3),('azul',5),('gris',2)): g('contenedor_'+n,3.2,1.5,lambda R,k=k:cargo(R,k,3.0,1.3))
def bidon(R,k,c): cyl(.29,.8,CH(k),(0,0,.4),seg=56);aro(0,0,.8,.275,.022,CH(1));aro(0,0,.8,.16,.01,CH(1));cyl(.05,.03,CH(1),(.14,.10,.81),seg=20);box('z',.16,.05,.006,(-.06,-.08,.804),NE(c,.9),(0,0,.5),.002)
g('bidon_combustible',.72,.72,lambda R:bidon(R,3,NA));g('bidon_toxico',.72,.72,lambda R:bidon(R,6,VE));g('bidon_refrigerante',.72,.72,lambda R:bidon(R,5,AZ))
def litera(R): box('b',1.0,2.1,.4,(0,0,.2),CH(1),(0,0,0),.04);cojin(R,0,-.02,.42,.43,.97,.07,'5a6a74');cojin(R,0,.74,.52,.29,.15,.06,'c4ccd0');tela(-.44,.44,-.96,.4,lambda X,Y:.51-.1*(np.abs(X)/.44)**8,lambda X,Y:np.where((np.abs(X)<.03)[...,None],c_('c46a20'),c_('26343f')),3,amp=.012)
g('litera',1.2,2.3,litera)
def casillero(R): [(box('c',.5,.5,.9,(-.5+i*.5,0,.45),CH(2),(0,0,0),.02),box('l',.3,.012,.006,(-.5+i*.5,.08,.904),cz('14171a')),box('l',.3,.012,.006,(-.5+i*.5,.12,.904),cz('14171a')),box('z',.05,.02,.01,(-.5+i*.5,-.18,.905),NE([VE,RO,VE][i]),(0,0,0),.003)) for i in range(3)]
g('casilleros',1.7,.65,casillero)
def terminal(R): box('b',.7,.4,1.0,(0,0,.5),CH(1),(0,0,0),.03);pantalla(0,.04,1.03,.52,.22,'v',R);botones(R,-.24,.24,-.16,-.12,1.01,8)
g('terminal',.85,.55,terminal)
def mesa_f(R): cyl(.6,.05,CH(0),(0,0,.72),seg=80);aro(0,0,.72,.58,.022,CH(1));aro(0,0,.748,.42,.008,NE(AZ))
g('mesa_futurista',1.35,1.35,mesa_f);g('taburete_futurista',.55,.55,lambda R:(cojin(R,0,0,.5,.19,.19,.05,'2a3038'),aro(0,0,.47,.2,.016,CH(2))))
def cantina(R): sector(.9,1.45,0,2*math.pi-.7,0,.95,CH(1));sector(.86,1.49,0,2*math.pi-.7,.95,1.0,CH(2));sector(1.40,1.43,.05,2*math.pi-.75,1.0,1.012,NE(MO));[(cyl(.04,.12,mt('po'+c,lambda c=c:poc(c)),(1.12*math.cos(a),1.12*math.sin(a),1.06),seg=24)) for a,c in zip(np.arange(9)*.6+.2,('1548b8','b01018','2a9a28','d09a18','7a1aa8')*2)];cyl(.45,1.0,CH(1),(0,0,.5),seg=56);[ico(.05,3,mt('po'+c,lambda c=c:poc(c)),(.3*math.cos(a),.3*math.sin(a),1.05)) for a,c in zip(np.arange(10)*.628,('1548b8','b01018','2a9a28','d09a18','7a1aa8')*2)]
g('barra_cantina',3.2,3.2,cantina,[(0,0,1.58,MO,.2)])
def tele(R): cyl(.95,.1,CH(1),(0,0,.05),seg=96);aro(0,0,.1,.9,.04,CH(2));[aro(0,0,.115,r_,.012,NE('5af0ff',1.3)) for r_ in(.3,.55,.78)];[box('b',.16,.10,.12,(.93*math.cos(a),.93*math.sin(a),.12),CH(0),(0,0,a),.02) for a in np.arange(6)*1.0472]
g('teletransportador',2.4,2.4,tele,[(0,0,1.18,'5af0ff',.45)])
def ascen(R): box('b',1.8,1.8,.08,(0,0,.04),CH(1),(0,0,0),.02);box('p',1.5,1.5,.04,(0,0,.1),CH(2),(0,0,0),.02);[box('f',1.8,.10,.006,(0,s*.84,.083),CH(4),(0,0,0),.002) for s in(-1,1)];[box('f',.10,1.6,.006,(s*.84,0,.083),CH(4),(0,0,0),.002) for s in(-1,1)];cs([(0,.28),(.24,-.04),(.10,-.04),(.10,-.28)],.12,.128,NE(NA,.9),.003)
g('ascensor',2.0,2.0,ascen)
def escot(R): cyl(.55,.08,CH(1),(0,0,.04),seg=72);cyl(.45,.06,CH(2),(0,0,.09),seg=72);aro(0,0,.16,.2,.022,CH(3));[box('r',.38,.022,.022,(0,0,.16),CH(3),(0,0,a),.005) for a in(0,1.047,2.094)];[cyl(.028,.03,CH(0),(.5*math.cos(a),.5*math.sin(a),.09),seg=12) for a in np.arange(10)*.6283]
g('escotilla',1.25,1.25,escot)
def venti(R): box('b',.95,.95,.06,(0,0,.03),CH(1),(0,0,0),.02);cyl(.40,.02,cz('060708'),(0,0,.065),seg=64);[box('a',.34,.13,.015,(.2*math.cos(a),.2*math.sin(a),.09),CH(2),(.5,0,a),.006) for a in np.arange(6)*1.0472];cyl(.08,.06,CH(2),(0,0,.10),seg=32);aro(0,0,.08,.41,.02,CH(2))
g('ventilador',1.05,1.05,venti)
def cables(R): [rope([(-.8+.2*k,.25*math.sin(k*1.1+i)+R.normal(0,.04),.03+.01*i) for k in range(9)],.016,cz(['8a1a14','1c3a6a','14171a','b8922e','2a5a34'][i])) for i in range(5)]
g('cables',1.8,.9,cables)
g('luz_techo',1.4,.4,lambda R:(box('b',1.2,.16,.08,(0,0,.04),CH(1),(0,0,0),.02),box('z',1.08,.08,.02,(0,0,.085),NE('d8f0ff',1.8),(0,0,0),.01)))
# ---- robots
def rob_esf(R): m=CH(0);ico(.24,5,m,(0,0,.6));aro(0,0,.6,.245,.02,CH(1));[box('p',.16,.07,.09,(s*.27,0,.6),CH(3),(0,0,0),.02) for s in(-1,1)];cyl(.075,.05,CH(1),(0,-.18,.70),(.95,0,0),seg=32);cyl(.05,.06,NE(RO,1.6),(0,-.187,.708),(.95,0,0),seg=28);rope([(0,.08,.82),(.0,.12,.98),(.02,.2,1.08)],.008,CH(1));ico(.018,2,NE(AZ),(.02,.2,1.08))
g('robot_esfera_flotante',.8,.8,rob_esf)
def rob_oru(R): [cs([(s*.22,.38),(s*.38,.38),(s*.38,-.38),(s*.22,-.38)],0,.24,CH(1),.05,0) for s in(-1,1)];[[box('t',.17,.035,.02,(s*.30,-.34+i*.085,.245),cz('101214'),(0,0,0),.004) for i in range(9)] for s in(-1,1)];box('c',.42,.55,.25,(0,0,.32),CH(4),(0,0,0),.04);cyl(.13,.10,CH(1),(0,.05,.5),seg=40);box('h',.26,.16,.14,(0,-.03,.62),CH(0),(0,0,0),.03);[cyl(.04,.05,NE('8ae0ff',1.4),(s*.07,-.11,.63),(P2_,0,0),seg=24) for s in(-1,1)];[rope([(s*.2,.0,.4),(s*.28,-.22,.42),(s*.16,-.42,.36)],.025,CH(2)) for s in(-1,1)]
g('robot_oruga',.95,1.05,rob_oru)
def rob_ara(R):
    ico(.24,5,CH(1),(0,0,.45),None,(1,1.2,.7));ico(.13,4,CH(3),(0,-.26,.45));[ico(.026,3,NE(RO,1.8),(s*x,-.35,.50+.01*k)) for k,x in enumerate((.03,.08)) for s in(-1,1)]
    for s in(-1,1):
        for a in(-.95,-.3,.35,1.0): x,y=math.cos(a)*s,math.sin(a);rope([(x*.2,y*.24,.45),(x*.45,y*.48,.66),(x*.74,y*.76,.02)],.022,CH(2));ico(.036,3,CH(1),(x*.45,y*.48,.62))
g('robot_arana',1.6,1.6,rob_ara)
def rob_hum(R,k=0): m=CH(k);cs([(0,.13),(.2,.13),(.27,.03),(.2,-.12),(0,-.14)],.5,.85,m,.04);[ico(1,4,m,(s*.30,0,.8),None,(.09,.10,.09)) for s in(-1,1)];[cyl(.04,.3,CH(1),(s*.33,-.13,.62),(.9,0,0),seg=20) for s in(-1,1)];[box('m',.07,.09,.05,(s*.33,-.28,.5),m,(0,0,0),.015) for s in(-1,1)];ico(1,5,m,(0,-.01,1.0),None,(.11,.13,.12));box('v',.15,.03,.035,(0,-.125,1.02),NE(NA,1.5),(0,0,0),.01);cyl(.05,.03,NE(AZ),(0,-.07,.86),seg=24);box('e',.2,.07,.16,(0,.15,.7),CH(1),(0,0,0),.02)
g('robot_humanoide',.95,.75,rob_hum);g('robot_humanoide_rojo',.95,.75,lambda R:rob_hum(R,3))
def rob_caja(R): box('b',.5,.62,.4,(0,0,.4),CH(5),(0,0,0),.05);pantalla(0,-.18,.62,.24,.14,'v',R);[cyl(.12,.07,cz('101214'),(s*.29,y,.12),(0,P2_,0),seg=30) for s in(-1,1) for y in(-.2,.2)];rope([(.1,.2,.6),(.1,.22,.85),(.0,.05,.95)],.02,CH(2));box('g',.10,.06,.05,(0,.02,.95),CH(1),(0,0,0),.01)
g('robot_de_carga',.8,.85,rob_caja)
def torreta(R): cyl(.45,.14,CH(1),(0,0,.07),seg=64);[box('p',.3,.14,.08,(.45*math.cos(a),.45*math.sin(a),.05),CH(2),(0,0,a),.02) for a in(.785,2.356,3.927,5.498)];cyl(.28,.22,CH(2),(0,.05,.28),seg=48);box('c',.34,.42,.2,(0,.05,.46),CH(3),(0,0,0),.05);[(cyl(.038,.72,CH(1),(s*.10,-.48,.46),(P2_,0,0),seg=24),cyl(.055,.12,CH(2),(s*.10,-.82,.46),(P2_,0,0),seg=24)) for s in(-1,1)];cyl(.045,.02,NE(RO,1.6),(0,.08,.57),seg=24)
g('torreta',1.35,1.75,torreta)
# ---- naves (disenos propios)
def caza(R,k=0,c=AZ,k2=3):
    F=[(0,2.15),(.13,1.75),(.26,.9),(.34,-.2),(.30,-1.3),(0,-1.45)];W1=[(.28,.05),(1.0,.95),(1.75,1.35),(1.95,1.22),(1.62,.35),(1.15,-.55),(.3,-1.0)]
    for s in(1,-1): cs([(s*x,y) for x,y in W1],.10,.20,CH(k),.03,0);cs([(s*x,y) for x,y in((.62,.36),(1.2,.86),(1.32,.62),(.80,.0))],.20,.215,CH(k2),.006,0);cs([(s*x,y) for x,y in((1.5,1.02),(1.76,1.22),(1.82,1.12),(1.62,.72))],.2,.215,CH(k2),.006,0);cyl(.045,1.0,CH(1),(s*1.78,1.55,.15),(P2_,0,0),seg=20);cyl(.02,.03,NE(c,2),(s*1.78,2.06,.15),(P2_,0,0),seg=16);cs([(s*x,y) for x,y in((.30,-.6),(.62,-.85),(.72,-1.75),(.55,-1.7),(.32,-1.35))],.1,.24,CH(2),.02,0);motor(s*.42,-1.25,.24,.16,.6,c);det(np.random.default_rng(3),[(.4,-.1),(1.0,.55),(1.35,.3),(1.0,-.45),(.4,-.75)],.20,8,(1,2),sim=0) if s==1 else None;lin(s*.35,-.1,s*1.6,.75,.203);lin(s*.35,-.55,s*1.3,-.15,.203)
    det(np.random.default_rng(3),[(-.4,-.1),(-1.0,.55),(-1.35,.3),(-1.0,-.45),(-.4,-.75)],.20,8,(1,2),sim=0)
    cs(F,.05,.36,CH(k),.07);cs([(0,1.7),(.09,1.4),(.12,.95),(0,.9)],.36,.38,CH(k2),.008);cabina(0,.45,.36,.17,.45,.14);det(R,[(0,-.2),(.22,-.2),(.2,-1.2),(0,-1.25)],.36,14,(1,2),.03,.11);motor(0,-1.35,.2,.13,.3,c)
g('nave_caza_blanco',4.3,4.8,caza,[(s*.42,-1.75,.75,AZ,.45) for s in(-1,1)]);g('nave_caza_oscuro',4.3,4.8,lambda R:caza(R,1,RO,2),[(s*.42,-1.75,.75,RO,.45) for s in(-1,1)])
def carguero(R):
    F=[(0,3.6),(.55,3.4),(.85,2.7),(.85,1.7),(.6,1.5),(.6,-2.4),(1.15,-2.6),(1.25,-3.5),(0,-3.7)];cs(F,.1,.5,CH(2),.08);cs([(0,3.35),(.42,3.2),(.62,2.65),(.62,1.9),(0,1.85)],.5,.68,CH(7),.06);cs([(0,3.2),(.33,3.08),(.47,2.72),(0,2.82)],.66,.74,VI(),.02);[box('f',.07,.62,.012,(x*.13,2.3,.685),CH(3),(0,0,0),.003) for x in(-3,-2,2,3)];box('e',.22,.4,.05,(0,2.3,.69),CH(1),(0,0,0),.015)
    for i,y in enumerate((.95,-.25,-1.45)):
        for s in(-1,1): 
            def f(k=[3,5,4,6,2,3][i*2+(s>0)]): cargo(R,k,1.05,1.0)
            grupo(f,(s*1.12,y,.0),P2_)
        box('v',2.1,.12,.12,(0,y-.6,.45),CH(1),(0,0,0),.02)
    det(R,[(0,1.4),(.5,1.4),(.5,-2.3),(0,-2.3)],.5,34,(1,2,2),.05,.2);det(R,[(0,-2.7),(1.05,-2.75),(1.1,-3.3),(0,-3.4)],.5,22,(1,2),.05,.2);[motor(x,-3.55,.32,.22,.5,NA) for x in(-.9,-.3,.3,.9)];aro(0,.3,.62,.22,.03,CH(1));cyl(.2,.05,CH(7),(0,.3,.60),seg=40)
g('nave_carguero',4.0,8.6,carguero,[(x,-4.0,.55,NA,.5) for x in(-.9,-.3,.3,.9)])
def lanzadera(R):
    F=[(0,1.75),(.35,1.6),(.6,1.0),(.68,-.9),(.5,-1.5),(0,-1.55)];[cs([(s*x,y) for x,y in((.6,.2),(1.5,-.55),(1.6,-1.25),(.6,-1.05))],.12,.22,CH(5),.03,0) for s in(-1,1)];cs(F,.05,.5,CH(7),.10);cs([(0,1.45),(.27,1.32),(.42,.92),(0,.85)],.48,.56,VI(),.03);[box('f',.09,1.7,.012,(s*.45,-.2,.505),CH(5),(0,0,0),.003) for s in(-1,1)];box('e',.5,.7,.03,(0,-.05,.51),CH(0),(0,0,0),.015);det(R,[(0,-.6),(.35,-.6),(.35,-1.3),(0,-1.3)],.5,10,(1,2));[motor(s*.38,-1.5,.28,.19,.4,AZ) for s in(-1,1)]
g('nave_lanzadera',3.6,4.0,lanzadera,[(s*.38,-1.8,.55,AZ,.45) for s in(-1,1)])
def exploradora(R):
    sector(.75,1.35,-.95,math.pi+.95,.1,.32,CH(0),0,0,None,.05);cs([(0,1.75),(.22,1.55),(.42,.6),(.42,-.7),(.25,-1.35),(0,-1.4)],.08,.45,CH(2),.09);cabina(0,1.0,.42,.22,.42,.16);det(R,[(0,.4),(.34,.4),(.3,-1.1),(0,-1.15)],.45,16,(1,2,4));[(sector(1.30,1.34,a,a+.5,.32,.33,NE(VE,1.2)) ) for a in(.0,1.32,2.64)];[lin(.8*math.cos(a),.8*math.sin(a),1.3*math.cos(a),1.3*math.sin(a),.323) for a in np.linspace(-.9,math.pi+.9,13)];[motor(s*.72,-1.1,.22,.17,.45,VE) for s in(-1,1)]
g('nave_exploradora',3.0,3.8,exploradora,[(s*.72,-1.4,.5,VE,.45) for s in(-1,1)])
def nodriza(R):
    F=[(0,3.9),(.5,3.1),(.8,1.2),(1.7,.2),(1.9,-1.8),(1.2,-2.5),(1.1,-3.4),(0,-3.6)];cs(F,0,.35,CH(1),.10);cs([(0,3.2),(.32,2.7),(.5,1.0),(1.2,.1),(1.35,-1.5),(.8,-2.1),(0,-2.2)],.35,.55,CH(2),.06);cs([(0,1.3),(.25,1.1),(.3,-1.0),(0,-1.1)],.55,.8,CH(1),.05);cs([(0,-.1),(.6,-.3),(.6,-.75),(0,-.8)],.8,.95,CH(2),.04);[box('v',.05,.03,.02,(x,-.36,.96),NE('ffe0a0',1.4),(0,0,0),.004) for x in np.linspace(-.5,.5,9)];det(R,[(0,3.0),(.3,2.6),(.45,1.0),(1.15,.0),(1.25,-1.4),(0,-2.0)],.55,60,(1,2,2),.03,.18,1,.05);det(R,[(1.3,-.2),(1.6,0),(1.75,-1.6),(1.45,-1.9)],.35,14,(2,),.04,.15);[box('z',.02,.05,.01,(s*x,y,.56),NE('ffe0a0',1.5),(0,0,0),.002) for s in(-1,1) for x,y in zip(R.uniform(.1,1.1,40),R.uniform(-1.8,1.6,40)) if dentro([(0,3.0),(.3,2.6),(.45,1.0),(1.15,.0),(1.25,-1.4),(0,-2.0)],x,y)];[motor(x,-3.4,.2,.26,.5,MO) for x in(-.75,0,.75)]
g('nave_nodriza',4.4,8.6,nodriza,[(x,-3.95,.65,MO,.5) for x in(-.75,0,.75)])
def capsula_e(R): cs([(0,.8),(.3,.6),(.42,.1),(.42,-.5),(.25,-.75),(0,-.78)],.05,.5,CH(7),.12);cyl(.17,.06,VI(),(0,.25,.5),seg=40);aro(0,.25,.5,.18,.03,CH(3));box('f',.7,.10,.012,(0,-.25,.5),CH(3),(0,0,0),.003);motor(0,-.8,.25,.18,.2,NA)
g('capsula_de_escape',1.2,2.3,capsula_e,[(0,-1.0,.13,NA,.3)])
def moto(R): cs([(0,1.15),(.07,1.0),(.10,.3),(.17,.05),(.17,-.45),(.08,-.8),(0,-.82)],.3,.5,CH(3),.05);[(rope([(s*.09,.55,.4),(s*.28,.75,.36),(s*.30,1.05,.34)],.022,CH(1)),cs([(s*.24,1.3),(s*.38,1.22),(s*.37,.92),(s*.24,.92)],.3,.37,CH(2),.015,0)) for s in(-1,1)];cojin(R,0,-.28,.52,.13,.26,.06,'1c1a18');rope([(-.27,.18,.58),(0,.28,.56),(.27,.18,.58)],.018,CH(1));pantalla(0,.33,.56,.10,.05,'a',R);[motor(s*.15,-.8,.38,.08,.35,AZ) for s in(-1,1)]
g('moto_flotante',1.0,2.8,moto,[(s*.15,-1.0,.3,AZ,.4) for s in(-1,1)])
def desliz(R): cs([(0,1.75),(.5,1.55),(.78,.8),(.82,-.9),(.6,-1.5),(0,-1.55)],.2,.5,CH(5),.12);cs([(0,.55),(.5,.45),(.56,-.75),(0,-.85)],.45,.52,cz('16181a'),.03);[cojin(R,s*.25,-.1,.52,.19,.2,.08,'5a3a22') for s in(-1,1)];[cojin(R,s*.25,-.42,.6,.19,.08,.14,'5a3a22') for s in(-1,1)];cs([(0,.72),(.52,.55),(.55,.42),(0,.56)],.5,.68,VI('8fb8c4'),.01);aro(-.25,.28,.62,.09,.012,CH(1),(.5,0,0));[box('f',.1,1.0,.012,(s*.3,1.05,.505),CH(7),(0,0,0),.003) for s in(-1,1)];[motor(s*.55,-1.45,.42,.17,.5,NA) for s in(-1,1)]
g('deslizador',2.0,4.0,desliz,[(s*.55,-1.75,.44,NA,.4) for s in(-1,1)])
def tanque(R): [cs([(s*x,y) for x,y in((.6,1.35),(1.05,1.15),(1.1,-1.2),(.65,-1.4))],.05,.4,CH(1),.06,0) for s in(-1,1)];cs([(0,1.5),(.62,1.25),(.72,-1.2),(0,-1.35)],.15,.55,CH(6),.08);cs([(0,.55),(.42,.4),(.5,-.4),(.3,-.7),(0,-.72)],.55,.85,CH(6),.07);cyl(.08,1.7,CH(1),(0,1.25,.7),(P2_,0,0),seg=28);cyl(.11,.22,CH(2),(0,2.0,.7),(P2_,0,0),seg=28);cyl(.16,.06,CH(1),(.18,-.2,.87),seg=36);det(R,[(0,-.8),(.55,-.8),(.55,-1.15),(0,-1.2)],.55,8);[box('z',.03,1.8,.01,(s*.86,0,.405),NE(AZ,1),(0,0,0),.003) for s in(-1,1)]
g('tanque_flotante',2.5,3.8,tanque)
def satel(R): box('b',.5,.6,.4,(0,0,.4),CH(4),(0,0,0),.04);[(box('p',1.1,.5,.02,(s*.95,0,.4),cz('0c1c3a'),(0,0,0),.004),[box('l',.008,.5,.004,(s*(.45+i*.137),0,.412),CH(0)) for i in range(9)],box('l',1.1,.008,.004,(s*.95,0,.412),CH(0))) for s in(-1,1)];ico(1,5,CH(0),(0,.0,.72),None,(.2,.2,.06));cyl(.01,.2,CH(1),(0,0,.82),seg=10)
g('satelite',3.2,.9,satel)
def estac(R): aro(0,0,.3,2.3,.24,CH(0));[lin(2.08*math.cos(a),2.08*math.sin(a),2.5*math.cos(a),2.5*math.sin(a),.54,.02) for a in np.arange(36)*.17453];[cyl(.13,1.5,CH(2),(1.3*math.cos(a),1.3*math.sin(a),.3),(P2_,0,a+P2_),seg=28) for a in np.arange(6)*1.0472];cyl(.62,.7,CH(2),(0,0,.35),seg=64);cyl(.42,.2,CH(1),(0,0,.8),seg=48);ico(.3,5,VI(),(0,0,.85));[box('z',.05,.03,.02,(2.42*math.cos(a),2.42*math.sin(a),.51),NE('ffe0a0',1.5),(0,0,a),.004) for a in np.arange(72)*.08727];det(R,[(0,.5),(.35,.4),(.5,0),(.35,-.4),(0,-.5)],.70,16)
g('estacion_espacial',5.4,5.4,estac)
def aterriz(R):
    cs([(2.9*math.sin(a),2.9*math.cos(a)) for a in np.arange(8)*.7854+.3927],0,.14,CH(1),.04,0);cs([(2.6*math.sin(a),2.6*math.cos(a)) for a in np.arange(8)*.7854+.3927],.14,.17,CH(2),.02,0);aro(0,0,.17,1.7,.05,CH(4)).scale=(1,1,.2);[box('m',.16,1.6,.012,(s*.5,0,.178),CH(4),(0,0,0),.003) for s in(-1,1)];box('m',1.0,.16,.012,(0,0,.178),CH(4),(0,0,0),.003);[cyl(.07,.05,NE(AZ,1.8),(2.4*math.cos(a),2.4*math.sin(a),.18),seg=24) for a in np.arange(16)*.3927]
g('plataforma_aterrizaje',6.0,6.0,aterriz)
def parab(R): cyl(.3,.3,CH(1),(0,0,.15),seg=48);n=120;a=np.linspace(0,6.2832,2*n);r=np.linspace(0,1,n);A_,Q=np.meshgrid(a,r);o=grid(Q*np.cos(A_),Q*np.sin(A_),.32*Q**2,np.where(((np.abs((A_/6.2832*16)%1-.5)>.485)|(np.abs((Q*5)%1-.5)>.48))[...,None],c_('6a7078'),c_('b9c0c6')),mt('dp',lambda:colmat(.4)));e=bpy.data.objects.new('e',None);bpy.context.scene.collection.objects.link(e);o.parent=e;e.location=(0,0,.5);e.rotation_euler=(.35,-.3,0);[rope([(.6*math.cos(q),.6*math.sin(q),.75),(-.22,-.26,1.3)],.014,CH(1)) for q in(.5,2.6,4.7)];ico(.07,3,CH(3),(-.22,-.26,1.32))
g('antena_parabolica',2.4,2.4,parab)
def solar(R): [(box('p',.95,1.9,.05,(s*.5,0,.4),CH(2),(0,.0,0),.01),[box('c',.27,.27,.01,(s*.5-.3+i*.3,-.75+j*.3,.43),mt('cs',lambda:vid('0c1f4a')),(0,0,0),.006) for i in range(3) for j in range(6)]) for s in(-1,1)]
g('panel_solar',2.2,2.1,solar)
def domo(R,L=1.9):
    ad=mt('ado',lambda:M_ad());ico(1,6,ad,(0,0,0),lambda v:1+.012*noise.noise(v*4),(L,L,1.4));cyl(.32,.25,ad,(0,0,1.45),seg=48);cyl(.2,.03,cz('1a140e'),(0,0,1.58),seg=40);[box('v',.4,.2,.3,(1.35*math.cos(a),1.35*math.sin(a),.95),ad,(0,.6,a),.05) for a in(.6,2.4,4.0)];box('e',.95,.9,.9,(0,-L-.15,.35),ad,(0,0,0),.10);box('p',.62,.1,.02,(0,-L-.62,.30),CH(1));box('p',.62,.35,.02,(0,-L-.72,.02),CH(1),(0,0,0),.005)
def M_ad(): m=M('ad');v=m.coord();m.base(m.ramp(m.noise(v,1.6,10,.65),[(.3,'9a7f5c'),(.5,'c2a880'),(.7,'dcc8a4')]),.95).bump(m.noise(v,14,8),.4,.02);return m.m
g('casa_domo_desierto',4.1,5.2,domo)
def restos(R): [cs([(R.uniform(.1,.6)*math.cos(a)*q,R.uniform(.1,.6)*math.sin(a)*q) for a in np.linspace(0,5.6,6)],.0,.04,CH([0,1,2,3][i%4]),.01,0).__setattr__('location',(R.normal(0,.6),R.normal(0,.5),R.uniform(0,.12))) for i in range(12) for q in(R.uniform(.5,1.2),)];cs([(0,.9),(.3,.7),(.4,-.2),(.25,-.6),(0,-.55)],.02,.4,CH(0),.06).rotation_euler=(.1,.15,.7);motor(.75,-.5,.18,.17,.5,'3a2010');[rope([(R.normal(0,.5),R.normal(0,.5),.1) for _ in range(4)],.012,cz('14171a')) for _ in range(6)]
g('restos_de_nave',3.6,3.2,restos)
# ---- armas y equipo
def rifle(R,c=AZ): box('c',.07,.5,.09,(0,0,.05),CH(1),(0,0,0),.015);cyl(.022,.4,CH(2),(0,.42,.05),(P2_,0,0),seg=20);cyl(.032,.10,CH(1),(0,.6,.05),(P2_,0,0),seg=20);box('u',.06,.24,.07,(0,-.36,.045),CH(1),(0,0,0),.02);box('z',.012,.3,.01,(0,.02,.098),NE(c,1.4),(0,0,0),.003);cyl(.022,.18,CH(2),(0,.0,.12),(P2_,0,0),seg=20);box('m',.16,.05,.05,(.08,-.10,.04),CH(1),(0,0,-.3),.012)
g('rifle_laser',.4,1.35,rifle);g('rifle_laser_rojo',.4,1.35,lambda R:rifle(R,RO))
def pist(R): box('c',.05,.24,.05,(0,.03,.03),CH(1),(0,0,0),.012);cyl(.015,.12,CH(2),(0,.2,.03),(P2_,0,0),seg=16);box('m',.13,.055,.04,(.06,-.08,.03),cz('2a1c12'),(0,0,-.25),.012);box('z',.01,.12,.006,(0,.04,.057),NE(NA,1.4),(0,0,0),.002)
g('pistola_laser',.32,.5,pist)
g('granada',.2,.2,lambda R:(ico(.055,4,CH(1),(0,0,.055)),aro(0,0,.055,.056,.007,NE(RO,1.3)),cyl(.018,.02,CH(3),(0,0,.112),seg=16)))
g('celda_energia',.24,.36,lambda R:(cyl(.05,.2,NE(AZ,1.2),(0,0,.06),(P2_,0,0),seg=28),[cyl(.06,.045,CH(1),(0,s*.11,.06),(P2_,0,0),seg=28) for s in(-1,1)]),[(0,0,.11,AZ,.3)])
def medk(R): box('b',.34,.24,.12,(0,0,.06),CH(0),(0,0,0),.02);[box('x',*q,.006,(0,0,.122),NE('20c060',.7),(0,0,0),.002) for q in((.13,.04),(.04,.13))];box('h',.14,.025,.02,(0,-.13,.09),CH(1),(0,0,0),.008)
g('botiquin',.45,.36,medk)
def jetp(R): [(cyl(.10,.45,CH(0),(s*.12,0,.12),(P2_,0,0),seg=36),ico(.10,4,CH(3),(s*.12,.225,.12)),motor(s*.12,-.25,.12,.07,.12,NA)) for s in(-1,1)];box('c',.16,.3,.14,(0,0,.13),CH(1),(0,0,0),.02);botones(R,-.05,.05,-.08,.1,.205,5)
g('mochila_propulsora',.6,.85,jetp)
def cascoe(R): ico(1,5,CH(0),(0,0,.14),None,(.16,.18,.16));ico(1,5,mt('vo',lambda:vid('b8801e')),(0,-.07,.15),None,(.125,.13,.125));aro(0,0,.05,.15,.022,CH(1));box('l',.06,.05,.04,(.15,.05,.18),CH(3),(0,0,0),.012)
g('casco_espacial',.45,.5,cascoe)
g('tableta',.28,.36,lambda R:pantalla(0,0,.02,.2,.27,'a',R))
# ---- vida y espacio
def pl_al(R,c1,c2,n=11,cur=1):
    H=[hojam3(i,c1,c2) for i in range(3)];[inst(H[i%3],(0,0,.05+.03*i/n),(.25+.6*i/n,0,i*2.4),(.72-.42*i/n)) for i in range(n*2)];[bpy.data.objects.remove(h_) for h_ in H];ico(.09,4,NE(c2,1.0),(0,0,.3));[ico(.022,3,NE(c2,1.6),(.2*math.cos(a)*R.uniform(.5,1.6),.2*math.sin(a)*R.uniform(.5,1.6),.34)) for a in np.arange(9)*.7]
def hojam3(i,a,b):
    from cul import hojam
    return hojam(.30,1,.45,.45,.09,i,(a,b),b)
g('planta_alien_morada',1.6,1.6,lambda R:pl_al(R,'2a1040','a050d0'),[(0,0,.75,MO,.3)]);g('planta_alien_azul',1.6,1.6,lambda R:pl_al(R,'08303a','30b0c0'),[(0,0,.75,'30e0ff',.3)]);g('planta_alien_roja',1.6,1.6,lambda R:pl_al(R,'3a0a10','d04038'),[(0,0,.75,RO,.25)])
def huevos(R): m=mt('hv',lambda:poc2('5a7a2a'));[(ico(r,5,m,(x,y,r*.9),lambda v,o=Vector((x*9,y*9,0)):1+.05*noise.noise(v*3+o),(1,1,1.15)),[ico(r*.11,2,NE('c8ff60',.8),(x+r*.75*math.cos(a)*q,y+r*.75*math.sin(a)*q,r*1.75-.3*r*q)) for a,q in zip(R.uniform(0,6,6),R.uniform(.2,1,6))]) for x,y,r in((0,0,.24),(.38,.12,.19),(-.32,.2,.2),(.12,-.36,.17),(-.28,-.24,.15))];[rope([(R.normal(0,.35),R.normal(0,.3),.03) for _ in range(4)],.02,cz('3a4a1c')) for _ in range(9)]
g('huevos_alien',1.4,1.3,huevos,[(0,0,.65,'90ff30',.25)])
def crist(R,h1,h2):
    k=mt('cr'+h1,lambda:poc2(h1))
    for i in range(13): a=i*2.4;t=.12+.8*(i/13);l=R.uniform(.35,.6)*(1.1-.4*t);r=R.uniform(.05,.08);d_=Vector((math.sin(t)*math.cos(a),math.sin(t)*math.sin(a),math.cos(t)));q=d_.to_track_quat('Z','Y').to_euler();cyl(r*.85,l,k,d_*l*.5,q,r2=r,seg=6,smooth=False);cyl(r,r*1.7,k,d_*(l+r*.85),q,r2=.003,seg=6,smooth=False)
g('cristal_energia_azul',1.2,1.2,lambda R:crist(R,'2a80e0',0),[(0,0,.58,AZ,.4)]);g('cristal_energia_rojo',1.2,1.2,lambda R:crist(R,'e02a20',0),[(0,0,.58,RO,.4)]);g('cristal_energia_verde',1.2,1.2,lambda R:crist(R,'2ac050',0),[(0,0,.58,VE,.4)])
def aste(s,r): return lambda R:rock(s,r,mt('as',lambda:stone('2f2b28','5a544e','857d74')),(0,0,0),6,(1,.85,.8))
g('asteroide_grande',2.6,2.6,aste(5,1.1));g('asteroide_mediano',1.6,1.6,aste(17,.68));g('asteroide_pequeno',.9,.9,aste(23,.38))
g('asteroides_grupo',3.4,2.4,lambda R:[rock(50+i,r,mt('as',lambda:stone('2f2b28','5a544e','857d74')),(x,y,0),5,(1,.85,.8)) for i,(x,y,r) in enumerate(((-.9,.2,.5),(.3,.55,.35),(.95,-.3,.45),(-.1,-.55,.3),(1.4,.6,.17),(-1.45,-.6,.18),(.35,-.1,.12),(-.3,.85,.1)))])
def L3(a,b,c,t): t=t.clip(0,1);return np.where((t<.5)[...,None],lerp(c_(a),c_(b),t*2),lerp(c_(b),c_(c),t*2-1))
PLA={'rocoso':lambda X,Y,Z,h_:L3('3a2a22','8a6a52','c4a488',.5+h_*.55),
'oceanico':lambda X,Y,Z,h_:np.where((h_>.12)[...,None],L3('4a5a2a','7a7a44','d8d4c8',(h_-.12)*1.4),L3('061a34','124a70','3a8aa0',.55+h_*.8)),
'desertico':lambda X,Y,Z,h_:L3('7a4a20','c48a48','ecc88a',.5+.35*h_+.12*np.sin(Y*16+h_*4)),
'helado':lambda X,Y,Z,h_:L3('6a90a8','b8d0dc','f2f8fa',.5+h_*.6-.35*np.exp(-np.abs(h_)/.03)),
'gaseoso':lambda X,Y,Z,h_:L3('6a3a24','c49468','ecdcc0',.5+.32*np.sin(Y*11+h_*1.4)+.16*np.sin(Y*27+h_*3)),
'volcanico':lambda X,Y,Z,h_:np.where((np.abs(h_)<.035)[...,None],c_('ff6a10')*1.3,L3('0c0908','2a1e1a','4a3a34',.5+h_*.7)),
'selvatico':lambda X,Y,Z,h_:np.where((h_>-.25)[...,None],L3('14300f','2f5a22','7a9444',.45+h_*.5),L3('0a2a38','1a5464','3a7a80',.6+h_*.6))}
for i,(n,f) in enumerate(PLA.items()): g('planeta_'+n,3.2,3.2,lambda R,f=f,i=i:esfera(1.5,0,f,i+2),[(0,0,1.6,{'oceanico':'60b0ff','selvatico':'80e0a0','helado':'c0e8ff','volcanico':'ff6020'}.get(n,'e0c0a0'),.35)])
def anil(R):
    esfera(1.15,0,PLA['gaseoso'],9);n=700;g_=np.linspace(-2.4,2.4,n);X,Y=np.meshgrid(g_,g_*.5);r=np.hypot(X,Y*2.0);C=L3('5a4430','a88c68','e0ccaa',(.5+.3*np.sin(r*38)+.2*np.sin(r*91)));mk=(r>1.45)&(r<2.35)&(np.abs(r-1.98)>.03);Z=np.where(Y>0,-.55,1.2);grid(X,Y,Z,C,mt('an2',lambda:colmat(.9)),mk&(np.roll(Z,-1,0)==Z))
g('planeta_con_anillos',5.0,2.7,anil)
def rifle2(R,c=AZ):
    m,k=CH(1),CH(2);cs([(-.05,-.62),(.045,-.62),(.055,-.40),(.03,-.22),(-.04,-.22),(-.045,-.45)],.0,.05,m,.012,0);cs([(-.05,-.24),(.05,-.24),(.05,.22),(.03,.30),(-.04,.30),(-.05,.2)],0,.07,k,.015,0);cs([(.04,-.17),(.17,-.25),(.19,-.19),(.05,-.08)],.0,.045,m,.012,0);cs([(.045,.03),(.16,-.01),(.17,.06),(.05,.11)],.0,.045,CH(3),.01,0);cyl(.018,.36,m,(-.005,.46,.035),(P2_,0,0),seg=24);cyl(.028,.10,k,(-.005,.62,.035),(P2_,0,0),seg=24);[box('v',.045,.012,.05,(-.005,.36+i*.045,.035),k,(0,0,0),.003) for i in range(4)];cyl(.024,.20,m,(-.085,.02,.035),(P2_,0,0),seg=24);cyl(.02,.01,NE(c,1.5),(-.085,.125,.035),(P2_,0,0),seg=20);[box('s',.03,.02,.03,(-.06,y,.035),m) for y in(-.05,.09)];box('z',.014,.34,.01,(.0,.02,.072),NE(c,1.3),(0,0,0),.003);aro(.075,-.05,.03,.032,.006,m)
def pist2(R): m,k=CH(1),CH(2);cs([(-.035,-.10),(.035,-.10),(.035,.13),(.02,.17),(-.025,.17),(-.035,.1)],0,.045,k,.010,0);cs([(.02,-.09),(.15,-.135),(.165,-.085),(.03,-.02)],0,.04,cz('2a1c12'),.012,0);cyl(.012,.09,m,(-.005,.205,.024),(P2_,0,0),seg=20);cyl(.019,.03,m,(-.005,.245,.024),(P2_,0,0),seg=20);aro(.055,.012,.022,.024,.005,m);box('z',.010,.14,.008,(0,.03,.047),NE(NA,1.3),(0,0,0),.002)
g('rifle_laser',.5,1.45,rifle2);g('rifle_laser_rojo',.5,1.45,lambda R:rifle2(R,RO));g('pistola_laser',.36,.5,lambda R:grupo(lambda:pist2(R),(-.05,-.05,0)))
import parche,sys as _s
parche.poner();ico,cyl,aro=parche.ico,parche.cyl,parche.aro
if __name__=='__main__':
    ks=[k for k in G if not sys.argv[1:] or k in sys.argv[1:]];ks.sort(key=lambda k:-G[k][1]);A_=0;L=[];lotes=[]
    for k in ks:
        L.append(k);A_+=(G[k][0]+.3)*(G[k][1]+.3)
        if A_>34: lotes.append(L);L=[];A_=0
    if L: lotes.append(L)
    for i,L in enumerate(lotes):
        t=time.time()
        def post(n,im):
            k=n[len('galaxia_'):];gl=G[k][3]
            if not gl: return im
            w,h=G[k][0],G[k][1];yy,xx=np.mgrid[0:im.height,0:im.width];A=np.zeros((im.height,im.width));C=np.zeros((*A.shape,3))
            for x,y,r,c,a in gl:
                d_=np.hypot(xx-(x+w/2)*200,yy-(h/2-y)*200)/(r*200);q=a*np.clip(1-d_,0,1)**1.5;C=np.where((q>A)[...,None],[int(c[j:j+2],16) for j in(0,2,4)],C);A=np.maximum(A,q)
            b=Image.fromarray(np.dstack([C,A*255]).astype('uint8'),'RGBA');b.alpha_composite(im);return b
        print('lote',i,time.strftime('%H:%M:%S'),flush=True)
        try: hoja([('galaxia_'+k,*G[k][:3]) for k in L],spp=30,ancho=12,mar=1.4 if any('piso_' in k for k in L) else .3,seed=61+i,ss=2 if G[L[0]][1]<1.2 else 1.15,post=post)
        except Exception: import traceback;traceback.print_exc()
        print('## lote',i,len(L),round(time.time()-t),flush=True)
