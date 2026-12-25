from hoja import *
from muros import neon,chapa,vid,puerta
O={}
def d(n,w,h,f): O[n]=(w,h,f)
libC=['4a1512','1d3324','1e2c4a','5a3d18','3a2140','6b5a34','2a2522','14403c','6a2c12']
def lib(R,x,y,z,rot=0,s=1,c=None): libro(R,x,y,z,c or libC[R.integers(9)],rot,s)
def cz(c): return mt('c'+c,lambda:colmat2(c))
def W(ax=0,t=0,sc=1.6): return mt(f'w{ax}{t}{sc}',lambda:wd(ax,sc,t))
def OR(): return mt('oro',oro)
def PL(): return mt('pla',plata)
def HI(): return mt('hie',hie)
def fila(R,x0,x1,y,z,prof=(.18,.24),caos=.07):
    x=x0
    while x<x1-.03:
        w=R.uniform(.028,.058)
        if R.random()<caos: x+=R.uniform(.03,.10);continue
        if x+w>x1: break
        q=R.uniform(*prof);box('l',w-.003,q,.26,(x+w/2,y-q/2,z+.13),cz(libC[R.integers(9)]),(0,R.normal(0,.02),0),.005);box('h',w-.014,q-.012,.002,(x+w/2+.0,y-q/2,z+.261),cz('c4b48c'),(0,0,0),.0005) if R.random()<.0 else None;x+=w
def librero(R,L,dob=0,lleno=1):
    D=.62 if dob else .36;box('b',L,D,.05,(0,0,.4),W());[box('b',.04,D+.02,.45,(s*(L/2-.02),0,.5),W(1)) for s in(-1,1)]
    if dob: box('m',L-.06,.035,.47,(0,0,.5),W(0,1));[box('b',L,.025,.1,(0,s*(D/2-.01),.45),W()) for s in(-1,1)]
    else: box('m',L,.035,.47,(0,D/2-.018,.5),W(0,1));box('b',L,.025,.1,(0,-D/2+.012,.45),W())
    n=max(1,round(L/1.0))
    for i in range(1,n): box('d',.03,D-.03,.44,(-L/2+i*L/n,0,.5),W(1))
    if lleno:
        for i in range(n):
            a,b=-L/2+i*L/n+.04,-L/2+(i+1)*L/n-.03;ca=.07 if lleno==1 else .5
            if dob: fila(R,a,b,-.03,.43,caos=ca);grupo(lambda:fila(R,a,b,-.03,.43,caos=ca),(0,0,0),math.pi) if 1 else 0
            else: fila(R,a,b,D/2-.05,.43,caos=ca)
for L in(1,2,3): d(f'librero_{L}m',L+.1,.5,lambda R,L=L:librero(R,L))
d('librero_doble_2m',2.1,.8,lambda R:librero(R,2,1));d('librero_doble_3m',3.1,.8,lambda R:librero(R,3,1));d('librero_medio_vacio',2.1,.5,lambda R:librero(R,2,0,2));d('librero_sin_libros',2.1,.5,lambda R:librero(R,2,0,0))
def lib_esq(R):
    grupo(lambda:librero(R,1.5),(.0,.57,0));grupo(lambda:librero(R,1.12),(-.57,-.18,0),P2_)
P2_=math.pi/2
d('librero_esquina',1.65,1.65,lib_esq)
def lib_vert(R): grupo(lambda:librero(R,2),(0,0,0),P2_)
d('librero_2m_vertical',.5,2.1,lib_vert);d('librero_2m_al_reves',2.1,.5,lambda R:grupo(lambda:librero(R,2),(0,0,0),math.pi));d('librero_2m_vertical_al_reves',.5,2.1,lambda R:grupo(lambda:librero(R,2),(0,0,0),-P2_));d('librero_doble_2m_vertical',.8,2.1,lambda R:grupo(lambda:librero(R,2,1),(0,0,0),P2_))
def tirados(R,n,r): 
    for i in range(n): a=R.uniform(0,6.28);q=r*math.sqrt(R.random());lib(R,q*math.cos(a),q*math.sin(a)*.8,.0+.03*(i%4),R.uniform(0,6.28),R.uniform(.85,1.1))
d('libros_tirados_pocos',.9,.75,lambda R:tirados(R,4,.26));d('libros_tirados_muchos',1.6,1.35,lambda R:tirados(R,16,.55))
def torre_l(R): [lib(R,R.normal(0,.02),R.normal(0,.02),i*.046,R.normal(0,.5),1.1-.02*i) for i in range(9)]
d('libros_torre',.5,.5,torre_l)
for n,c in(('verde','24402a'),('morado','3a2140'),('negro','1c1a1a'),('marron','5a3d18')): d('libro_'+n,.26,.32,lambda R,c=c:lib(R,0,0,0,0,1,c))
def magico(R,c='8a5cff'):
    grupo(lambda:abierto(R),(0,0,0));z=mt('z'+c,lambda:neon(c,2));aro(-.095,0,.06,.055,.004,z);[box('r',.09,.004,.003,(-.095,0,.06),z,(0,0,a),.001) for a in(0,1.047,2.094)];[ico(.008,2,z,(R.normal(0,.12),R.normal(0,.09),.12+R.uniform(0,.1))) for _ in range(16)]
d('libro_magico_abierto',.55,.42,magico)
def grimorio(R): lib(R,0,0,0,0,1.45,'241014');z=mt('g',lambda:gema('a01020'));ico(.032,4,z,(0,0,.05));aro(0,0,.048,.045,.007,OR());[box('e',.05,.05,.012,(a*.105,b*.15,.044),OR(),(0,0,0),.004) for a in(-1,1) for b in(-1,1)];[box('b',.03,.06,.05,(.135,s*.09,.024),OR(),(0,0,0),.004) for s in(-1,1)]
d('grimorio_oscuro',.36,.44,grimorio)
def rollos(R,n,sx,sy):
    for i in range(n): a=R.normal(0,.35);x,y=R.normal(0,sx),R.normal(0,sy);l=R.uniform(.22,.34);r=R.uniform(.018,.028);z=r+.03*(i%3);cyl(r,l,cz('c4aa74'),(x,y,z),(P2_,0,a+P2_),seg=20);cyl(r+.003,.018,cz('6a1712'),(x,y,z),(P2_,0,a+P2_),seg=20)
d('pergaminos_monton',.7,.6,lambda R:rollos(R,11,.09,.09));d('pergaminos_rollo',.42,.2,lambda R:rollos(R,1,.0,.0))
def cesto_p(R):
    cyl(.17,.3,mt('cu',cuerda),(0,0,.15),seg=40);cyl(.155,.01,cz('1c130a'),(0,0,.295),seg=40);aro(0,0,.3,.165,.016,mt('cu',cuerda))
    for i in range(9): a=i*.7;q=.09*(i>0);t=(R.normal(0,.12),R.normal(0,.12),0);cyl(.026,.4,cz('c4aa74'),(q*math.cos(a),q*math.sin(a),.32),t,seg=20);cyl(.010,.402,cz('6d5730'),(q*math.cos(a),q*math.sin(a),.322),t,seg=12)
d('pergaminos_cesto',.5,.5,cesto_p)
def globo(R):
    cyl(.17,.04,W(0,1),(0,0,.02),seg=40);n=220;a=np.linspace(0,6.2832,n);b=np.linspace(0,math.pi,n//2);A,B=np.meshgrid(a,b);X,Y,Z=np.sin(B)*np.cos(A),np.sin(B)*np.sin(A),np.cos(B);h_=np.array([noise.fractal(Vector((x*1.6+3,y*1.6,z*1.6)),1,2,5) for x,y,z in zip(X.ravel(),Y.ravel(),Z.ravel())]).reshape(X.shape);C=np.where((h_>.06)[...,None],lerp(c_('7a6a34'),c_('b59a5c'),((h_-.06)*3).clip(0,1)),lerp(c_('1a3a4a'),c_('3f6f78'),(h_*1.5+.9).clip(0,1)));C=np.where((np.abs(h_-.06)<.012)[...,None],c_('3a2a14'),C);o=grid(X*.2,Y*.2,Z*.2+.3,C,mt('gl',lambda:colmat(.35)));aro(0,0,.3,.235,.012,OR(),(.0,.0,0));aro(0,0,.3,.225,.009,OR(),(1.2,.3,0))
d('globo_terraqueo',.56,.56,globo)
def esc_lib(R): [box('l',.05,1.5,.06,(s*.22,0,.55),W(1),(.6,0,0)) for s in(-1,1)];[box('p',.42,.07,.03,(0,-.52+i*.17,.2+i*.118),W()) for i in range(7)]
d('escalera_de_mano',.6,1.5,esc_lib)
def papeles(R,n,sx,sy,z=.0):
    for i in range(n):
        x,y,a=R.normal(0,sx),R.normal(0,sy),R.uniform(0,6.28);c,s=math.cos(a),math.sin(a);box('p',.15,.21,.003,(x,y,z+.003*i),cz(['cfc2a0','c4b48c','d8cdb0'][i%3]),(0,0,a),.0005)
        for j in range(8): l=R.uniform(.06,.11);u,v=-.055+l/2,.075-j*.02;box('t',l,.003,.001,(x+u*c-v*s,y+u*s+v*c,z+.003*i+.002),cz('3a2a1c'),(0,0,a),.0002)
d('papeles_sueltos',.8,.7,lambda R:papeles(R,7,.13,.10));d('papel',.24,.3,lambda R:papeles(R,1,0,0))
def esc_cosas(R):
    mueble(R,1.6,.8,.75,1,3);grupo(lambda:papeles(R,5,.10,.06),(-.4,.02,.775));grupo(lambda:abierto(R),(.1,-.05,.775),.1);grupo(lambda:inst2(R),(.42,.0,.78));cyl(.03,.045,cz('1a1c22'),(.42,.0,.80),seg=20);[lib(R,.62,.2,.775+i*.046,R.normal(0,.3),.9) for i in range(3)];grupo(lambda:(plato(R,OR(),.06),vela(R,0,0,.01,.09,.022)),(-.66,.27,.775))
d('escritorio_con_papeles',1.8,1.0,esc_cosas)
def mesa_lec(R):
    mesa_r(R,2.2,1.0,1);[lib(R,x,y,.73+z*.046,R.normal(0,.5)) for x,y,z in((-.8,.2,0),(-.8,.2,1),(-.78,.21,2),(-.45,-.25,0),(.75,.28,0),(.76,.27,1))];grupo(lambda:abierto(R),(-.1,.18,.73),.15);grupo(lambda:abierto(R),(.42,-.22,.73),-2.9);grupo(lambda:candel(R),(.3,.2,.73))
d('mesa_de_lectura',2.4,1.2,mesa_lec)
def reloj(R):
    [cyl(.075,.02,W(0,1),(0,z,.075),(P2_,0,0),seg=36) for z in(-.12,.12)];[cyl(.007,.24,OR(),(.055*math.cos(a),0,.075+.055*math.sin(a)),(P2_,0,0),seg=10) for a in(.6,2.5,4.7)];g=mt('vr',lambda:vid('b8c8c4'));[cyl(.05,.11,g,(0,s*.057,.075),(s*P2_,0,0),r2=.008,seg=36) for s in(-1,1)];cyl(.042,.05,cz('c9a35a'),(0,-.085,.09),(P2_,0,0),r2=.02,seg=30)
d('reloj_de_arena',.24,.32,reloj)
def lupa(R): aro(0,.05,.02,.065,.010,OR());cyl(.06,.006,mt('vl',lambda:vid('a8c4c8')),(0,.05,.02),seg=48);cyl(.012,.13,W(2,1,3),(0,-.085,.02),(P2_,0,0),seg=16)
d('lupa',.2,.34,lupa)
def carta(R): box('c',.2,.13,.006,(0,0,.004),cz('cfbf98'),(0,0,0),.002);[box('l',.12,.003,.001,(s*.05,.02,.0075),cz('8f7d55'),(0,0,-s*.62),.0003) for s in(-1,1)];cyl(.022,.008,cz('7a1410'),(0,-.012,.01),seg=24);cyl(.013,.004,cz('5a0c0a'),(0,-.012,.015),seg=20)
d('carta_sellada',.26,.2,carta)
def lampara(R): cyl(.06,.03,OR(),(0,0,.015),seg=36);ico(.05,4,OR(),(0,0,.05),None,(1.5,1,.7));cyl(.014,.08,OR(),(.09,0,.06),(0,1.1,0),r2=.008,seg=16);aro(-.085,0,.055,.03,.007,OR(),(P2_,0,0));llama(R,.135,0,.085,.055,(.5,.1,.8),3)
d('lampara_aceite',.4,.24,lampara)
# alquimia
def pocion(R,x,y,z,c,r=.045,f=0):
    g=mt('po'+c,lambda:poc(c));
    if f==0: ico(r,4,g,(x,y,z+r))
    elif f==1: cyl(r*.95,.07,g,(x,y,z+.035),r2=r*.35,seg=32)
    else: box('b',r*1.5,r*1.5,.08,(x,y,z+.04),g,(0,0,.4),.012)
    cyl(r*.36,r*1.1,mt('vp',lambda:vid('c0ccc8')),(x,y,z+r*2.05),seg=20);cyl(r*.33,.02,cz('9a744a'),(x,y,z+r*2.7),seg=16)
def poc(c): g=M('p').base(c,.05);g.p.inputs['Coat Weight'].default_value=1;g.p.inputs['Emission Color'].default_value=(*S(c),1);g.p.inputs['Emission Strength'].default_value=.45;return g.m
for n,c,f in(('roja','b01018',0),('azul','1548b8',1),('verde','2a9a28',2),('morada','7a1aa8',0),('dorada','d09a18',1)): d('pocion_'+n,.18,.18,lambda R,c=c,f=f:pocion(R,0,0,0,c,.055,f))
def mal(R):
    mesa_r(R,1.8,.85,1);[pocion(R,-.75+i*.13,.28+R.normal(0,.02),.73,c,.04+.01*(i%2),i%3) for i,c in enumerate(('b01018','1548b8','2a9a28','7a1aa8','d09a18'))];grupo(lambda:mortero(R),(.62,-.2,.73));grupo(lambda:abierto(R),(-.45,-.12,.73),.2);cyl(.045,.02,PL(),(.1,.0,.74),seg=30);aro(.1,0,.82,.05,.006,HI());ico(.07,4,mt('po2a9a28',lambda:poc('2a9a28')),(.1,0,.92));rope([(.1,0,1.0),(.18,.06,1.06),(.34,.10,1.0),(.42,.1,.9)],.010,mt('vr2',lambda:vid('b8c8c4')));cyl(.05,.09,mt('po1548b8',lambda:poc('1548b8')),(.43,.1,.78),r2=.03,seg=30);papeles2(R)
def papeles2(R): grupo(lambda:papeles(R,2,.04,.03),(.72,.22,.73))
def mortero(R): m=mt('mo',lambda:pr(*GRIS));cyl(.055,.08,m,(0,0,.04),r2=.08,seg=40);aro(0,0,.08,.072,.011,m);cyl(.062,.004,cz('5f7a34'),(0,0,.078),seg=32);cyl(.014,.16,m,(.05,.03,.12),(0,.9,.5),r2=.022,seg=16)
d('mesa_de_alquimia',2.0,1.05,mal);d('mortero',.3,.26,mortero)
def caldero(R,c='3f9a1e',fu=1):
    if fu: [cyl(.045,.7,mt('le',lambda:wood('0d0a08','2a1d14','5d432c',2,2)),(.16*math.cos(a),.16*math.sin(a),.05),(0,P2_,a),seg=14) for a in(0,1.05,2.1)];b=mt('br',brasa);[rock(i+1,R.uniform(.02,.04),b,(R.normal(0,.2),R.normal(0,.2),.06),2) for i in range(40)]
    ico(.36,5,HI(),(0,0,.32),lambda v:1 if v.z<.55 else .55/v.z,(1,1,.9));aro(0,0,.50,.31,.032,HI());m=mt('ca'+c,lambda:poc(c));cyl(.295,.01,m,(0,0,.5),seg=64)
    for i in range(26): a=R.uniform(0,6.28);q=.26*math.sqrt(R.random());ico(R.uniform(.012,.04),3,m,(q*math.cos(a),q*math.sin(a),.505))
    [aro(s*.36,0,.45,.05,.011,HI(),(P2_,0,P2_)) for s in(-1,1)];cyl(.013,.55,W(2,0,3),(.12,.12,.62),(-.5,.8,0),seg=12)
d('caldero_verde',1.0,1.0,caldero);d('caldero_morado',1.0,1.0,lambda R:caldero(R,'7a1aa8'))
def bola(R): cyl(.10,.04,W(0,1),(0,0,.02),seg=36);aro(0,0,.05,.085,.018,OR());g=mt('bo',lambda:poc('7a8ae0'));ico(.11,5,g,(0,0,.13))
d('bola_de_cristal',.32,.32,bola)
def cran_v(R): craneo(mt('hu',hueso),0,0,.12,.75,0);vela(R,0,.03,.22,.07,.024);[ico(.015,2,cz('d8ccb0'),(.02*i-.03,.03+.03*(i%2),.22-.01*i)) for i in range(4)]
d('craneo_con_vela',.4,.45,cran_v);d('craneo',.42,.5,lambda R:craneo(mt('hu',hueso),0,0,.13,1,0))
def hierbas(R):
    n=700;P=np.c_[R.normal(0,.04,n),R.uniform(-.02,.2,n),.02+np.abs(R.normal(0,.015,n))];P[:,0]*=.4+P[:,1]*5;leaves(P,R.normal(0,.5,(n,3))+[0,0,1],.032,R,pal(R,n,['3f5a24','6f8a3a','9a9a50']),leafmat(.2),.45);[rope([(R.normal(0,.008),-.17,.02),(R.normal(0,.008),-.02,.025),(R.normal(0,.05),.12,.02)],.003,cz('6a6a34')) for _ in range(9)];aro(0,-.06,.02,.016,.006,mt('cu',cuerda),(P2_,0,0))
d('hierbas_manojo',.35,.5,hierbas)
# armas
AC=lambda:mt('ac',lambda:metal('a7a5a1',.22))
def hoja_(L,w,z=.02): 
    me=bpy.data.meshes.new('h');v=[(-w/2,0,z),(0,0,z+.012),(w/2,0,z),(-w/2*.8,L*.9,z),(0,L*.9,z+.012),(w/2*.8,L*.9,z),(0,L,z)];me.from_pydata(v,[],[(0,1,4,3),(1,2,5,4),(3,4,6),(4,5,6)]);link(me,AC())
def espada(R,L=.82,w=.055,g='8a6a2c'):
    hoja_(L,w);box('g',.2,.035,.035,(0,-.012,.022),OR(),(0,0,0),.01);cyl(.015,.17,cz('3a1a10'),(0,-.11,.022),(P2_,0,0),seg=16);ico(.026,3,OR(),(0,-.205,.022))
d('espada',.3,1.2,lambda R:grupo(lambda:espada(R),(0,-.3,0)));d('espadon',.4,1.7,lambda R:grupo(lambda:grupo(lambda:espada(R,.95,.07),(0,0,0),0,1.3),(0,-.52,0)));d('daga',.2,.5,lambda R:grupo(lambda:grupo(lambda:espada(R,.42,.055),(0,0,0),0,.6),(0,-.07,0)))
def hacha(R,dob=1): cyl(.017,.85,W(2,0,3),(0,0,.03),(P2_,0,0),seg=14);[ico(1,4,AC(),(s*.075,.32,.03),lambda v:1-.25*max(0,.4-abs(v.x)),(.085,.13,.014)) for s in((-1,1) if dob else(1,))];box('c',.045,.10,.045,(0,.32,.03),HI(),(0,0,0),.008)
d('hacha_doble',.42,.95,hacha);d('hacha',.36,.95,lambda R:hacha(R,0))
def lanza(R): cyl(.015,1.8,W(2,0,3),(0,-.12,.02),(P2_,0,0),seg=12);grupo(lambda:hoja_(.26,.07,.015),(0,.76,0));cyl(.02,.08,HI(),(0,.75,.02),(P2_,0,0),seg=14)
d('lanza',.2,2.15,lanza)
def martillo(R): cyl(.019,.75,W(2,0,3),(0,-.05,.05),(P2_,0,0),seg=14);box('m',.24,.12,.11,(0,.33,.055),mt('ma',lambda:metal('5a5752',.35)),(0,0,0),.018);aro(0,.25,.05,.024,.008,OR(),(P2_,0,0))
d('martillo_guerra',.34,.9,martillo)
def arco(R): rope([(.0,-.62,.02),(.08,-.56,.02),(.20,-.28,.02),(.17,0,.02),(.20,.28,.02),(.08,.56,.02),(.0,.62,.02)],.013,W(1,1,3));cyl(.017,.14,cz('3a1a10'),(.175,0,.02),(P2_,0,0),seg=16);rope([(.0,-.62,.02),(.0,.62,.02)],.0025,cz('d8d0b8'))
d('arco',.36,1.35,arco)
def flecha(R,x=0,y=0,a=0,z=.01):
    def f():
        cyl(.005,.7,W(2,2,4),(0,0,z),(P2_,0,0),seg=8);cyl(.013,.05,AC(),(0,.37,z),(-P2_,0,0),r2=.001,seg=4,smooth=False);[box('p',.026,.09,.002,(s*.013,-.29,z),cz(['8a1a14','cfc6b0'][s>0]),(0,s*.3,0),.0008) for s in(-1,1)]
    grupo(f,(x,y,0),a)
d('flecha',.12,.85,flecha);d('flechas_monton',.5,.95,lambda R:[flecha(R,R.normal(0,.05),R.normal(0,.03),R.normal(0,.14),.01+.01*i) for i in range(8)])
def escudo_r(R):
    cyl(.4,.03,W(0,0,1.6),(0,0,.05),seg=80);[box('g',.004,.72,.002,(-.28+i*.14,0,.066),cz('170e08'),(0,0,0),.0003) for i in range(5)];aro(0,0,.055,.395,.022,HI());ico(.09,4,HI(),(0,0,.06),None,(1,1,.65));[ico(.013,2,PL(),(.395*math.cos(i*.524),.395*math.sin(i*.524),.075)) for i in range(12)]
d('escudo_redondo',.9,.9,escudo_r)
def casco(R): m=mt('ca',lambda:metal('8d8a84',.28));ico(1,5,m,(0,0,.1),None,(.12,.15,.13));aro(0,0,.09,.13,.012,OR()).scale=(1,1.18,1);box('c',.016,.28,.03,(0,.01,.225),OR(),(0,0,0),.006);box('v',.17,.03,.05,(0,-.14,.10),cz('0c0b0a'),(0,0,0),.008);box('n',.018,.035,.09,(0,-.155,.10),m,(0,0,0),.006)
d('casco',.38,.42,casco)
def armadura(R):
    cyl(.2,.03,W(0,0),(0,0,.015),seg=40);m=mt('ca',lambda:metal('8d8a84',.28));ico(1,5,m,(0,0,.9),None,(.25,.17,.3));[ico(1,4,m,(s*.27,0,1.12),None,(.11,.13,.10)) for s in(-1,1)];[cyl(.055,.3,m,(s*.31,-.03,.9),(.15,0,0),seg=24) for s in(-1,1)];ico(1,5,m,(0,0,1.38),None,(.11,.135,.13));box('c',.014,.24,.03,(0,0,1.51),OR(),(0,0,0),.005);[ico(.028,3,OR(),(s*.2,.0,1.2)) for s in(-1,1)];rope([(0,.12,1.46),(0,.2,1.45),(0,.32,1.3)],.035,cz('7a1410'))
d('armadura_en_soporte',.9,.75,armadura)
def soporte(R):
    grupo(lambda:cas_armas(R))
def cas_armas(R):
    import cas;cas.fit=lambda *a,**k:0;cas.armas()
d('estante_de_armas',1.7,1.7,soporte)
def diana(R):
    cyl(.5,.12,mt('pj',lambda:colmat2('b8923e')),(0,0,.1),seg=80);[cyl(r,.004,cz(c),(0,0,.16+i*.004),seg=80) for i,(r,c) in enumerate(((.47,'cfc6b0'),(.37,'8a1a14'),(.27,'cfc6b0'),(.17,'8a1a14'),(.07,'d9a21e')))]
d('diana',1.1,1.1,diana)
def lingotes(R,c): m=mt('lg'+c,lambda:metal(c,.28,.95));[box('l',.22,.085,.05,((i%3-1)*.095 if z%2 else 0,(i-1)*.1 if not z%2 else 0,.025+z*.052) if 0 else((0,(i-1)*.1,.025+z*.052) if z%2==0 else((i-1)*.08,0,.025+z*.052)),m,(0,0,0 if z%2==0 else P2_),.014) for z in range(3) for i in range(3-(z==2))]
d('lingotes_oro',.4,.42,lambda R:lingotes(R,'d09a2c'));d('lingotes_hierro',.4,.42,lambda R:lingotes(R,'8a8682'))
def afilar(R): m=mt('mo',lambda:pr(*GRIS));cyl(.32,.10,m,(0,0,.5),(P2_,0,0),seg=80);[box('m',.8,.06,.06,(0,s*.12,.5),W()) for s in(-1,1)];[box('p',.06,.35,.06,(s*.38,0,.45),W(1)) for s in(-1,1)];cyl(.02,.42,HI(),(0,0,.5),(P2_,0,0),seg=16);rope([(0,-.21,.5),(.10,-.21,.55),(.10,-.30,.55)],.013,HI())
d('piedra_de_afilar',1.0,.75,afilar)
# campamento
def tienda(R,c=('6a5a3a','a08c60','c4b184'),L=2.6,W_=2.0,H=1.3):
    n=300;X,Y=np.meshgrid(np.linspace(-L/2,L/2,n),np.linspace(-W_/2,W_/2,n));q=np.abs(Y)/(W_/2);Z=H*(1-q)+.035*np.sin(X/L*2*math.pi*2.0+P2_)*np.sin(q*math.pi)+.012*nz((n,n),14,3);k=(.5+.13*nz((n,n),30,4)+.05*nz((n,n),2,5)-.12*(np.abs((X+L/2)%.65-.325)>.315)).clip(0,1);C=lerp(c_(c[0]),c_(c[2]),k);grid(X,Y*(1+.04*np.cos(X*9)*q),Z,C,mt('tc'+c[0],lambda:colmat(.95,.5,90,.1)));cyl(.028,L+.3,W(2,0),(0,0,H+.0),(0,P2_,0),seg=16)
    for x in(-L/2+.05,0,L/2-.05):
        for s in(-1,1): rope([(x,s*W_/2*.98,.05),(x,s*(W_/2+.32),.0)],.009,mt('cu',cuerda));cyl(.018,.12,W(2,0),(x,s*(W_/2+.33),.04),(s*.4,0,0),seg=10)
d('tienda_campana',3.1,2.9,tienda);d('tienda_campana_verde',3.1,2.9,lambda R:tienda(R,('26351e','4a5f38','6f8658')));d('tienda_campana_roja',3.1,2.9,lambda R:tienda(R,('4a100c','7a2018','a03a2c')))
def pabellon(R):
    n=360;X,Y=np.meshgrid(np.linspace(-1.9,1.9,n),np.linspace(-1.9,1.9,n));r=np.hypot(X,Y);a=np.arctan2(Y,X);k=16;q=np.abs(((a/(2*math.pi)*k)%1)-.5)*2;Z=2.2*(1-r/1.8)**1.25*(r<1.8)+.04*q*r if 0 else 2.2*np.clip(1-r/1.8,0,1)**1.2+.05*q*r;C=np.where((((a/(2*math.pi)*k)%2)<1)[...,None],c_('7a1a14'),c_('c4b48c'));C=np.where((r>1.62)[...,None],c_('a8842f'),C)*(1+.06*nz((n,n),3,4))[...,None];grid(X,Y,Z,C,mt('pb',lambda:colmat(.9,.4,90,.1)),r<1.78+.04*np.cos(a*k));ico(.09,4,OR(),(0,0,2.25))
d('pabellon_redondo',3.9,3.9,pabellon)
def saco_d(R,c='3a4a2a'): cojin(R,0,-.05,.07,.36,.92,.07,c);cojin(R,0,.72,.12,.27,.15,.06,'cfc6b0');tela(-.37,.37,-.97,.42,lambda X,Y:.205-.17*(np.abs(X)/.37)**8,lambda X,Y:np.where((Y>.32)[...,None],c_('b8a880'),np.where((np.abs(X-.22)<.008)[...,None],c_('8a6a2c'),c_(c)*(1.2-.35*((Y*5)%1))[...,None])),4,amp=.018)
d('saco_dormir_verde',.9,2.1,saco_d);d('saco_dormir_marron',.9,2.1,lambda R:saco_d(R,'5a3d22'))
def mochila(R): cojin(R,0,0,.2,.21,.25,.17,'5a3d1e');cojin(R,0,-.17,.24,.15,.10,.13,'6a4824');[box('c',.03,.42,.02,(s*.10,-.0,.365),cz('2e1c0e'),(0,0,0),.006) for s in(-1,1)];[box('h',.045,.035,.02,(s*.10,-.15,.375),OR(),(0,0,0),.006) for s in(-1,1)];cyl(.075,.44,cz('4a5a34'),(0,.25,.3),(0,P2_,0),seg=30)
d('mochila',.55,.72,mochila)
def cuerda_e(R): m=mt('cu',cuerda);[aro(0,0,.03+.012*(i//3)*2,.13+.022*(i%3),.013,m) for i in range(9)];rope([(.17,0,.03),(.24,-.08,.02),(.22,-.2,.02),(.3,-.24,.02)],.013,m)
d('cuerda_enrollada',.66,.6,cuerda_e)
def farol_m(R): cyl(.07,.02,HI(),(0,0,.01),seg=30);m=mt('fl',lambda:neon('ffb040',1.2));cyl(.05,.14,m,(0,0,.09),seg=24);[cyl(.006,.16,HI(),(.062*math.cos(a),.062*math.sin(a),.09),seg=8) for a in np.arange(6)*1.047];aro(0,0,.17,.055,.012,HI());aro(0,.0,.2,.045,.006,HI(),(.6,0,0))
d('farol_de_mano',.26,.26,farol_m)
def pala(R): cyl(.017,.95,W(2,0,3),(0,-.12,.03),(P2_,0,0),seg=12);ico(1,4,AC(),(0,.46,.03),None,(.10,.155,.012));cyl(.014,.14,W(2,0,3),(0,-.6,.03),(0,P2_,0),seg=12)
d('pala',.3,1.4,pala)
def pico(R): cyl(.018,.85,W(2,0,3),(0,-.05,.03),(P2_,0,0),seg=12);rope([(-.33,.24,.03),(-.17,.34,.03),(0,.37,.03),(.17,.34,.03),(.33,.24,.03)],.022,HI());box('c',.06,.07,.06,(0,.36,.03),HI(),(0,0,0),.01)
d('pico',.8,1.05,pico)
def antorcha_s(R): cyl(.022,.5,W(2,0,3),(0,-.12,.04),(P2_,0,0),r2=.03,seg=14);ico(.055,4,cz('2a1c12'),(0,.15,.05));llama(R,0,.18,.06,.2,(0,.9,.45),7)
d('antorcha_en_suelo',.4,1.05,antorcha_s)
def bote(R,L=3.0,B=1.15):
    n=200;u=np.linspace(-1,1,n);v=np.linspace(-1,1,90);U,V=np.meshgrid(u,v);wv=B/2*np.sqrt(np.clip(1-np.abs(U)**2.6,0,1));X=U*L/2;Y=V*wv;Z=.42*np.abs(V)**2.4+.10*np.abs(U)**3;t=(V*4.5)%1;C=lerp(c_('5a3a20'),c_('9a7044'),(.5+.12*nz((90,n),(1,18),3)+.1*nz((90,n),8,4)).clip(0,1));C=np.where((t<.07)[...,None],c_('1c110a'),C);grid(X,Y,Z,C,mt('bt',lambda:colmat(.8,.3,40)));[rope([(x*L/2,s*B/2*math.sqrt(max(0,1-abs(x)**2.6)),.44+.10*abs(x)**3) for x in np.linspace(-1,1,40)],.032,W(0,1)) for s in(-1,1)];[box('a',.2,2*B/2*math.sqrt(1-abs(x)**2.6)-.03,.04,(x*L/2,0,.33),W(1)) for x in(-.5,.05,.55)]
d('bote_de_remos',3.2,1.35,bote);d('bote_vertical',1.35,3.2,lambda R:grupo(lambda:bote(R),(0,0,0),P2_))
def remo(R): cyl(.019,1.5,W(2,0,3),(0,-.15,.03),(P2_,0,0),seg=12);ico(1,4,W(1,0),(0,.76,.03),None,(.075,.24,.014))
d('remo',.24,2.1,remo)
def ancla(R): rope([(-.3,-.12,.03),(-.22,-.28,.03),(0,-.36,.03),(.22,-.28,.03),(.3,-.12,.03)],.03,HI());cyl(.028,.75,HI(),(0,.0,.03),(P2_,0,0),seg=16);cyl(.022,.36,HI(),(0,.24,.03),(0,P2_,0),seg=14);aro(0,.43,.03,.055,.014,HI());[cyl(.055,.11,HI(),(s*.31,-.08,.03),(-P2_,0,-s*.25),r2=.004,seg=4,smooth=False) for s in(-1,1)]
d('ancla',.85,1.05,ancla)
def escombro(R,m,n,r): [losa(R,R.uniform(.05,.22),R.uniform(.05,.18),R.uniform(.04,.12),(R.normal(0,r),R.normal(0,r*.75),.04+R.uniform(0,.12)*max(0,1-i/n)),m,R.uniform(0,3),.012,.016,None,.3) for i in range(n)]
d('escombros_piedra',1.7,1.4,lambda R:escombro(R,mt('mo',lambda:pr(*GRIS)),60,.27))
def caja_r(R): [tabla(R,R.uniform(.3,.7),.09,.02,(R.normal(0,.17),R.normal(0,.14),.02+.015*i),R.uniform(0,3.1),mats=[W()]) for i in range(11)];box('l',.6,.03,.3,(0,.3,.15),W());box('l',.03,.5,.3,(-.3,.05,.15),W(1))
d('caja_rota',1.3,1.2,caja_r)
def lapida(R): m=mt('mo',lambda:pr(*GRIS,moss=.35));losa(R,.62,.2,.7,(0,.78,.3),m,0,.05);box('t',.8,1.6,.08,(0,-.1,.0),cz('3a2a1b'),(0,0,0),.04);n=200;X,Y=np.meshgrid(np.linspace(-.42,.42,n),np.linspace(-.92,.68,n));Z=.16*np.clip(1-(np.abs(X)/.42)**2.5,0,1)*np.clip(1-(np.abs(Y+.12)/.8)**6,0,1)+.012*nz((n,n),4,3)+.01*nz((n,n),1.2,5);C=lerp(c_('33241a'),c_('7a5f42'),(.45+.16*nz((n,n),7,6)+.1*nz((n,n),1.5,7)).clip(0,1));grid(X,Y,Z,C,mt('ti',lambda:colmat(.95,.6,40,.2)),Z>.03)
d('tumba_con_lapida',1.0,2.0,lapida)
def ataud(R):
    P=[(-.2,.95),(.2,.95),(.33,.5),(.2,-.95),(-.2,-.95),(-.33,.5)];
    for k,(s,z0,z1,t) in enumerate(((1,.0,.34,0),(1.04,.34,.40,1),(.82,.40,.43,1))): me=bpy.data.meshes.new('a');v=[(x*s,y*(1 if k<2 else .94),z) for z in(z0,z1) for x,y in P];me.from_pydata(v,[],[tuple(range(5,-1,-1)),tuple(range(6,12))]+[(i,(i+1)%6,(i+1)%6+6,i+6) for i in range(6)]);o=link(me,W(1,t));b=o.modifiers.new('b','BEVEL');b.width=.012
    box('x',.05,.62,.02,(0,.25,.44),OR(),(0,0,0),.006);box('x',.27,.05,.02,(0,.38,.44),OR(),(0,0,0),.006)
d('ataud',.85,2.1,ataud)
def cepo(R): tabla(R,1.5,.10,.05,(0,.07,.8),mats=[W()]);tabla(R,1.5,.10,.05,(0,-.045,.8),mats=[W()]);[cyl(r,.06,cz('0a0806'),(x,.012,.80),seg=36) for x,r in((0,.085),(-.4,.045),(.4,.045))];[box('p',.10,.26,.85,(s*.72,0,.43),W(1),(0,0,0),.012) for s in(-1,1)];tabla(R,1.7,.7,.06,(0,-.05,.05),mats=[W()])
d('cepo',1.8,.85,cepo)
def jaula(R): [cyl(.014,.9,HI(),(x,y,.45),seg=10) for i in range(9) for x,y in((-.6+i*.15,-.6),(-.6+i*.15,.6),(-.6,-.6+i*.15),(.6,-.6+i*.15))];[box('b',1.24,.03,.03,(0,y,.9),HI(),(0,0,0),.005) for y in np.linspace(-.6,.6,7)];[box('b',.03,1.24,.03,(x,0,.9),HI(),(0,0,0),.005) for x in np.linspace(-.6,.6,7)];box('s',1.2,1.2,.04,(0,0,.02),W())
d('jaula',1.35,1.35,jaula)
def ajedrez(R):
    box('b',.5,.5,.03,(0,0,.015),W(0,1),(0,0,0),.008);[box('c',.055,.055,.004,(-.1925+i*.055,-.1925+j*.055,.031),cz('c4aa74' if (i+j)%2 else '3a2214'),(0,0,0),.0005) for i in range(8) for j in range(8)]
    for c,ys in(('d8cdb0',(0,1)),('1f1612',(7,6))):
        for y in ys:
            for x in range(8):
                if R.random()<.2: continue
                X,Y=-.1925+x*.055,-.1925+y*.055;q=cz(c);cyl(.018,.012,q,(X,Y,.04),seg=20);cyl(.012,.04,q,(X,Y,.06),r2=.007,seg=16);ico(.011+(.004 if y in(0,7) else 0),3,q,(X,Y,.085))
d('ajedrez',.6,.6,ajedrez)
def dados(R): [(box('d',.035,.035,.035,(x,y,.018),cz('d8cdb0'),(0,0,a),.005),[cyl(.004,.001,cz('1a1210'),(x+u,y+v,.0362),seg=10) for u,v in p]) for x,y,a,p in((-.04,.02,0,[(0,0),(-.01,.01),(.01,-.01),(.01,.01),(-.01,-.01)]),(.04,-.02,0,[(-.01,.01),(0,0),(.01,-.01)]))]
d('dados',.2,.14,dados)
def cartas(R): [box('c',.063,.09,.0015,(R.normal(0,.05),R.normal(0,.035),.002+i*.002),cz(['cfc6b0','7a1a14'][i%2]),(0,0,R.uniform(0,3)),.0005) for i in range(9)];[cyl(.016,.004,mt('mon',moneda),(.14+R.normal(0,.02),R.normal(0,.03),.004+i*.003),seg=20) for i in range(8)]
d('cartas_y_monedas',.45,.32,cartas)
def laud(R): ico(1,5,W(1,2),(0,-.18,.05),lambda v:1-.18*max(0,v.y),(.17,.24,.05));cyl(.045,.004,cz('140c06'),(0,-.12,.101),seg=36);aro(0,-.12,.1,.048,.005,W(0,1));box('m',.045,.42,.03,(0,.24,.085),W(1,1),(0,0,0),.006);box('c',.06,.11,.03,(0,.48,.075),W(1,1),(.3,0,0),.006);box('p',.10,.015,.015,(0,-.29,.10),W(0,1),(0,0,0),.003);[rope([(x,-.29,.112),(x*.8,.45,.108)],.0012,cz('d8d0b8')) for x in(-.015,-.005,.005,.015)]
d('laud',.42,1.05,laud)
def tambor(R): cyl(.22,.3,cz('7a1a14'),(0,0,.15),seg=60);cyl(.205,.006,cz('d3c6a4'),(0,0,.302),seg=60);aro(0,0,.3,.215,.016,OR());[cyl(.009,.34,W(2,2,3),(x,.02,.32),(P2_,0,a),seg=10) for x,a in((-.04,.35),(.05,-.3))]
d('tambor',.52,.52,tambor)
def corona(R):
    cyl2=sector(.085,.095,0,6.2832,0,.05,OR());[(cyl(.017,.05,OR(),(.09*math.cos(a),.09*math.sin(a),.072),r2=.002,seg=12),ico(.011,3,mt('gm%d'%(i%3),lambda i=i:gema(['b01224','1248a8','128a48'][i%3])),(.099*math.cos(a+.39),.099*math.sin(a+.39),.03)),ico(.009,3,PL(),(.09*math.cos(a),.09*math.sin(a),.1))) for i,a in enumerate(np.arange(8)*.7854)];cojin(R,0,0,-.03,.16,.16,.05,'4a1030')
d('corona_en_cojin',.42,.42,corona)
def joyero(R): grupo(lambda:cofre_ab2(R),(0,0,0),0,.5)
def piel(R):
    n=300;X,Y=np.meshgrid(np.linspace(-1,1,n),np.linspace(-1.1,1.1,n));a=np.arctan2(Y,X);r=np.hypot(X/1.0,Y/1.15);lim=.62+.20*np.abs(np.sin(2*a))**3+.05*np.sin(5*a+1)+.02*nz((n,n),4,3);P=np.c_[R.uniform(-1,1,(90000,2)),np.zeros(90000)];P[:,1]*=1.1;aa=np.arctan2(P[:,1],P[:,0]);rr=np.hypot(P[:,0],P[:,1]/1.15);li=.62+.20*np.abs(np.sin(2*aa))**3+.05*np.sin(5*aa+1);P=P[rr<li];blades(P,R,.055,.006,['4a3220','7a5a3a','b0906a'],lean=1.3);grid(X,Y,0*X+.004,np.broadcast_to(c_('3a281a'),(n,n,3)),mt('pi',lambda:colmat(1)),r<lim)
d('alfombra_de_piel',2.0,2.3,piel)
def hamaca(R): tela(-1.0,1.0,-.42,.42,lambda X,Y:.35+.25*(X/1.0)**2+.12*(np.abs(Y)/.42)**2,lambda X,Y:np.where((((X+1)*5)%1<.35)[...,None],c_('8a3a1e'),c_('c4b48c')),3,amp=.02);[rope([(s*1.0,-.4+i*.133,.62),(s*1.35,0,.7)],.006,mt('cu',cuerda)) for s in(-1,1) for i in range(7)];[(cyl(.06,.75,W(2,0),(s*1.42,0,.37),seg=20)) for s in(-1,1)]
d('hamaca',3.1,1.0,hamaca)
def espejo(R): cyl(.33,.03,OR(),(0,0,.02),seg=64).scale=(1,1.35,1);m=mt('es',lambda:metal('c8d4d8',.04,1,0));cyl(.28,.034,m,(0,0,.022),seg=64).scale=(1,1.38,1)
d('espejo',.8,1.0,espejo)
def biombo(R): [grupo(lambda:(box('m',.7,.05,.6,(0,0,.3),W(0,1),(0,0,0),.008),box('t',.6,.055,.5,(0,0,.32),cz('8a2a1e'))),((i-1)*.62,.10*(-1)**i,0),(.45 if i%2 else -.45)) for i in range(3)]
d('biombo',2.2,.75,biombo)
def trampa(R): aro(0,0,.03,.22,.018,HI());cyl(.07,.02,HI(),(0,0,.02),seg=30);[cyl(.018,.075,AC(),(.2*math.cos(a),.2*math.sin(a),.05),(0,-.6,a),r2=.002,seg=5,smooth=False) for a in np.arange(18)*.349];[box('r',.2,.035,.012,(s*.33,0,.02),HI(),(0,0,0),.005) for s in(-1,1)]
d('trampa_de_oso',.95,.55,trampa)
def altar_s(R): m=mt('mo',lambda:pr(*GRIS,moss=.2));losa(R,1.9,1.0,.5,(0,0,.25),m,0,.03);losa(R,2.05,1.15,.12,(0,0,.56),m,0,.03)
d('mesa_de_piedra',2.2,1.3,altar_s)
def pozo_s(R): m=mt('mo',lambda:pr(*GRIS,moss=.2));[losa(R,.3,.2,.3,(.62*math.cos(a),.62*math.sin(a),.15),m,a+P2_) for a in np.arange(13)*.4833];cyl(.56,.01,cz('050607'),(0,0,.01),seg=60)
d('agujero_con_borde',1.5,1.5,pozo_s)
def puente_c(R,vert=0):
    def f():
        x=-1.5
        while x<1.49: w=min(R.uniform(.13,.2),1.5-x);box('t',w-.012,1.1+R.uniform(-.05,.05),.05,(x+w/2,R.uniform(-.02,.02),.2+R.uniform(-.01,.01)),W(1,R.integers(2)),(0,0,R.normal(0,.01)),.008);x+=w
        for s in(-1,1): [cyl(.045,.5,W(2,0),(q,s*.56,.35),seg=18) for q in(-1.35,0,1.35)];rope([(-1.5,s*.56,.52),(-1.35,s*.56,.55),(-.67,s*.60,.42),(0,s*.56,.55),(.67,s*.60,.42),(1.35,s*.56,.55),(1.5,s*.56,.52)],.017,mt('cu',cuerda))
    grupo(f,(0,0,0),P2_ if vert else 0)
d('puente_cueva_horizontal',3.0,1.5,puente_c);d('puente_cueva_vertical',1.5,3.0,lambda R:puente_c(R,1))
def pasos(R): m=mt('mo2',lambda:pr('2f2923','544a3f','7a6d5d'));[rock(i+40,R.uniform(.2,.27),m,(-1.2+i*.6,R.normal(0,.12),.0),5,(1,.85,.35)) for i in range(5)]
d('piedras_para_cruzar',3.0,1.0,pasos)
def poc_ac(R,c,f):
    g=mt('po'+c,lambda:poc(c));v=mt('vp',lambda:vid('c0ccc8'));r=.062
    if f==0: ico(r,5,g,(0,-.05,r));cyl(.02,.07,v,(0,.035,r),(P2_,0,0),seg=24);z=.072
    elif f==1: cyl(r*1.15,.11,g,(0,-.05,r),(-P2_,0,0),r2=.022,seg=40);cyl(.02,.06,v,(0,.03,r),(P2_,0,0),seg=24);z=.06
    else: box('b',.10,.12,.09,(0,-.05,.05),g,(0,0,0),.018);cyl(.02,.06,v,(0,.035,.05),(P2_,0,0),seg=24);z=.066
    zz=r if f<2 else .05;aro(0,z-.004,zz,.021,.005,v,(P2_,0,0));cyl(.017,.035,cz('9a744a'),(0,z+.017,zz),(P2_,0,0),seg=20);ico(1,3,cz('f4f8fa'),(-.022,-.07,zz+.052),None,(.010,.022,.004),(0,0,.4))
    if f==2: box('e',.06,.05,.002,(0,-.055,.0965),cz('cdbd95'),(0,0,0),.0005)
for n,c,f in(('roja','b01018',0),('azul','1548b8',1),('verde','2a9a28',2),('morada','7a1aa8',0),('dorada','d09a18',1)): d('pocion_'+n,.2,.3,lambda R,c=c,f=f:grupo(lambda:poc_ac(R,c,f),(0,-.02,0)))
def bola2(R):
    cyl(.15,.03,W(0,1),(0,0,.015),seg=48);[ico(.03,3,OR(),(.125*math.cos(a),.125*math.sin(a),.04)) for a in np.arange(4)*1.571+.785];aro(0,0,.05,.115,.016,OR());n=150;a=np.linspace(0,6.2832,2*n);b=np.linspace(0,1.6,n);A_,B_=np.meshgrid(a,b);X,Y,Z=np.sin(B_)*np.cos(A_),np.sin(B_)*np.sin(A_),np.cos(B_);h_=np.array([noise.fractal(Vector((x*2.2+y*1.5+4,y*2.2-x,z*2)),1,2,5) for x,y,z in zip(X.ravel(),Y.ravel(),Z.ravel())]).reshape(X.shape);C=lerp(c_('160a34'),c_('7a5ad0'),(.35+.9*h_).clip(0,1));C=lerp(C,c_('d8e8ff'),((h_-.35)*3).clip(0,.9));m=M('bo');k=m.n('ShaderNodeVertexColor',layer_name='col');m.base(k.outputs[0],.04);m.p.inputs['Coat Weight'].default_value=1;m.l(k.outputs[0],m.p.inputs['Emission Color']);m.p.inputs['Emission Strength'].default_value=.4;grid(X*.105,Y*.105,Z*.105+.13,C,m.m);ico(1,3,cz('f6f9ff'),(-.04,.045,.215),None,(.018,.010,.003),(0,0,.7))
d('bola_de_cristal',.36,.36,bola2);del O['biombo']
O['caldero_verde']=(1.3,1.1,O['caldero_verde'][2]);O['caldero_morado']=(1.3,1.1,O['caldero_morado'][2])
import parche,sys as _s
parche.poner();ico,cyl,aro=parche.ico,parche.cyl,parche.aro
if __name__=='__main__':
    ks=[k for k in O if not sys.argv[1:] or k in sys.argv[1:]]
    ks.sort(key=lambda k:-O[k][1]);lote=18
    for i in range(0,len(ks),lote):
        t=time.time()
        print('lote',i,time.strftime('%H:%M:%S'),flush=True)
        try: hoja([('cosa_'+k,O[k][0],O[k][1],O[k][2]) for k in ks[i:i+lote]],spp=32,ancho=11,mar=.3,seed=31+i,ss=2 if O[ks[i]][1]<1.15 else 1.2)
        except Exception: import traceback;traceback.print_exc()
        print('## lote',i,round(time.time()-t),flush=True)
