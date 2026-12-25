from ext import *
def mosaico(nm,mats,filas=6,wr=(.28,.5),seed=1,base='2a2622',wob=.01,hmul=1):
    R=np.random.default_rng(seed);h=2/filas;box('b',2.6,2.6,.1,(0,0,-.09),pr(base,'39342d','4d463c'),(0,0,0),.001)
    for j in range(filas):
        off=R.uniform(0,.3);ws=[]
        while sum(ws)<2-wr[0]*.9: ws.append(R.uniform(*wr))
        ws=[w*2/sum(ws) for w in ws];a=-1+off
        for w in ws:
            cc=(*R.random(3),1);z=R.uniform(-.012,.012);sd=int(R.integers(1e9));mt=mats[R.integers(len(mats))]
            for dx in(-2,0,2):
                for dy in(-2,0,2):
                    x,y=a+w/2+dx,-1+(j+.5)*h+dy
                    if abs(x)<1.35 and abs(y)<1.35: losa(np.random.default_rng(sd),w-.02,h-.02,.09,(x,y,z),mt,0,.018,wob,cc)
            a+=w
    fit(nm,768,view=(2,2),cap=1536)
def suelo_losas(): mosaico('mazmorra_suelo_losas',[pr(*GRIS,moss=.12),pr('3b3a38','615f5b','838079')])
def suelo_oscuro(): mosaico('mazmorra_suelo_oscuro',[pr(*OSC),pr('302c28','4c4640','6a625a')],5,(.36,.44),4)
def suelo_madera():
    R=np.random.default_rng(3);W=[wood('33241a','644a33','8d6d4b',0,1.2),wood('3a2819','70502f','987347',0,1.2)];box('b',2.6,2.6,.1,(0,0,-.09),W[0])
    for j in range(-2,16):
        y=-1+(j+.5)*2/14;a=-1.4+R.uniform(-.6,0)
        while a<1.4: w=R.uniform(.8,1.5);box('t',w-.008,2/14-.008,.05,(a+w/2,y,R.uniform(-.004,.004)),W[R.integers(2)],(0,0,0),.006,.002,R);a+=w
    fit('mazmorra_suelo_madera',768,view=(2,2),cap=1536)
MM=lambda:pr(*GRIS,moss=.2)
def muro_recto(): muro(np.random.default_rng(1),2.4,.4,mat=MM());fit('mazmorra_muro_recto')
def muro_corto(): muro(np.random.default_rng(5),1.0,.4,mat=MM());fit('mazmorra_muro_corto')
def muro_esquina():
    R=np.random.default_rng(2);m=MM();muro(R,1.4,.4,.0,.5,mat=m);muro(R,1.0,.4,-.5,-.2,1.5708,mat=m);fit('mazmorra_muro_esquina')
def muro_t():
    R=np.random.default_rng(3);m=MM();muro(R,2.0,.4,0,.5,mat=m);muro(R,1.0,.4,0,-.2,1.5708,mat=m);fit('mazmorra_muro_en_T')
def puerta():
    R=np.random.default_rng(4);m=MM()
    for s in(-1,1):
        for k in(-.13,.13): losa(R,.26,.25,.8,(s*.72,k,.4),m)
    W=wood('3a2617','6b4a2b','94703f',0,1.6);ir=metal('35322f');box('d',1.16,.15,.72,(0,0,.38),W,(0,0,0),.02);box('d',1.16,.03,.03,(0,0,.745),ir)
    for x in(-.4,0,.4): box('h',.06,.185,.03,(x,0,.745),ir,(0,0,0),.008)
    for s in(-1,1): aro(.42,s*.11,.66,.05,.012,ir,(1.2*s,0,0))
    fit('mazmorra_puerta_cerrada')
def puerta_ab():
    R=np.random.default_rng(4);m=MM()
    for s in(-1,1):
        for k in(-.13,.13): losa(R,.26,.25,.8,(s*.72,k,.4),m)
    W=wood('3a2617','6b4a2b','94703f',1,1.6);ir=metal('35322f');box('d',.15,1.14,.72,(-.52,-.62,.38),W,(0,0,.12),.02)
    for y in(-1.0,-.62,-.25): box('h',.185,.06,.03,(-.52+(-.62-y)*.12*-1*-1,y,.745),ir,(0,0,.12),.008)
    fit('mazmorra_puerta_abierta')
def reja():
    R=np.random.default_rng(6);m=MM();ir=metal('403c38',.5)
    for s in(-1,1):
        for k in(-.13,.13): losa(R,.26,.25,.8,(s*.72,k,.4),m)
    for y in(-.035,.035): box('r',1.2,.03,.05,(0,y,.72),ir,(0,0,0),.006)
    for i in range(9): cyl(.032,.85,ir,(-.52+i*.13,0,.42),seg=16);cyl(.032,.08,ir,(-.52+i*.13,0,.88),r2=.002,seg=16)
    fit('mazmorra_reja')
def antorcha():
    R=np.random.default_rng(7);W=wood(axis=2,sc=2.5);ir=metal('35322f');d=Vector((0,-.75,.66));q=d.to_track_quat('Z','Y').to_euler()
    box('p',.16,.06,.3,(0,.30,.3),ir,(0,0,0),.01);cyl(.034,.62,W,(0,.06,.32),q,r2=.045,seg=20)
    for t in(-.12,.05): p=Vector((0,.06,.32))+d*t;aro(*p,.05,.013,ir,q)
    p=Vector((0,.06,.32))+d*.27;ico(.075,4,colmat2('2a1c12'),p,lambda v:1+.12*noise.noise(v*5));p+=d*.06;llama(R,*p,.27,(0,-.85,.6),9);fit('mazmorra_antorcha',520,[(0,-.38,1.05,'ff8a20',.75)])
def colmat2(h): m=M('x').base(h,.95);m.bump(m.noise(m.coord(),25,8),.6,.02);return m.m
def antorcha_pie():
    R=np.random.default_rng(8);ir=metal('35322f')
    for a in(0,2.094,4.189): rope([(.05*math.cos(a),.05*math.sin(a),.5),(.12*math.cos(a),.12*math.sin(a),.15),(.27*math.cos(a),.27*math.sin(a),.02)],.022,ir)
    aro(0,0,.55,.15,.02,ir);aro(0,0,.45,.12,.018,ir);b=brasa()
    for i in range(26): a=R.uniform(0,6.28);r=.12*math.sqrt(R.random());rock(i+1,R.uniform(.025,.045),b,(r*math.cos(a),r*math.sin(a),.5),3)
    llama(R,0,0,.55,.24,(.35,.45,.7),8);fit('mazmorra_brasero_de_pie',520,[(.05,.06,1.05,'ff8a20',.75)])
def brasero():
    R=np.random.default_rng(9);ir=metal('3a3632',.45);s=pr(*GRIS)
    for i in range(8): a=i*.7854;losa(R,.27,.2,.3,(.36*math.cos(a),.36*math.sin(a),.15),s,a+1.5708)
    aro(0,0,.33,.31,.035,ir);disco(.31,.24,colmat2('17110d'));b=brasa()
    for i in range(90): a=R.uniform(0,6.28);r=.27*math.sqrt(R.random());rock(i+1,R.uniform(.03,.055),b,(r*math.cos(a),r*math.sin(a),.27),3)
    llama(R,0,0,.32,.36,(.3,.4,.8),11);fit('mazmorra_brasero_piedra',480,[(.05,.06,1.4,'ff8a20',.75)])
def cofre_base(R,tapa=True):
    W=[wood('3c2614','6e4722','9a6c38',0,1.8),wood('432c18','7a5029','a67640',0,1.8)];ir=metal('8a6a2c',.35);f=metal('3b3733')
    if tapa:
        box('c',.9,.56,.3,(0,0,.15),W[0])
        for i in range(9): a=-1.35+i*2.7/8;box('t',.9,.1,.03,(0,.27*math.sin(a),.3+.2*math.cos(a)),W[i%2],(-a,0,0),.008)
        for x in(-.36,0,.36):
            for i in range(12): a=-1.5+i*3.0/11;box('b',.075,.09,.02,(x,.285*math.sin(a),.3+.222*math.cos(a)),f,(-a,0,0),.004)
        box('k',.13,.05,.14,(0,-.31,.3),ir,(0,0,0),.012)
def cofre(): cofre_base(np.random.default_rng(1));fit('mazmorra_cofre_cerrado',620)
def moneda(): m=metal('d09a2c',.25,1,0);return m
def monton(R,n,x,y,z,sx,sy,h,r=.03,mat=None):
    g=mat or moneda();c=cyl(r,.008,g,(0,0,-9),seg=20,smooth=False);b=[ico(.035,2,mm,(0,0,-9)) for mm in(gema('b01224'),gema('1248a8'),gema('128a48'))]
    for i in range(n):
        a=R.uniform(0,6.28);q=math.sqrt(R.random());inst(c,(x+q*sx*math.cos(a),y+q*sy*math.sin(a),z+h*(1-q*q)*R.uniform(.75,1.05)),(R.normal(0,.35),R.normal(0,.35),0))
        if i%30==0: inst(b[i//30%3],(x+q*sx*math.cos(a),y+q*sy*math.sin(a),z+h*(1-q*q)+.02),(R.random()*3,R.random()*3,0))
    for o in[c]+b: bpy.data.objects.remove(o)
def gema(h): m=M('g').base(h,.08);m.p.inputs['Coat Weight'].default_value=.8;m.p.inputs['Emission Color'].default_value=(*S(h),1);m.p.inputs['Emission Strength'].default_value=.35;return m.m
def cofre_ab():
    R=np.random.default_rng(2);W=wood('3c2614','6e4722','9a6c38',0,1.8);W2=wood('3c2614','6e4722','9a6c38',1,1.8);f=metal('3b3733');box('c',.84,.5,.12,(0,0,.06),W)
    for y in(-.27,.27): box('c',.9,.04,.32,(0,y,.16),W)
    for x in(-.44,.44): box('c',.04,.5,.32,(x,0,.16),W2)
    for x in(-.36,.36):
        for y in(-.285,.285): box('b',.075,.03,.33,(x,y,.165),f)
    for i in range(7): box('t',.9,.075,.03,(0,.36+i*.07,.42-.02*(i-3)**2*.5+.03),W,(.15*(i-3)*-.6,0,0),.008)
    for x in(-.36,0,.36): box('b',.075,.5,.02,(x,.57,.47),f,(0,0,0),.006)
    monton(R,620,0,0,.16,.40,.23,.17);monton(R,45,.1,-.42,.0,.3,.12,.01);fit('mazmorra_cofre_tesoro',620)
def tesoro(): R=np.random.default_rng(3);monton(R,1500,0,0,0,.62,.5,.32);monton(R,130,0,0,0,.85,.7,.01);fit('mazmorra_monton_de_oro',560)
def columna():
    R=np.random.default_rng(1);m=pr(*GRIS,sc=1.2);losa(R,.8,.8,.12,(0,0,.06),m,0,.03);cyl(.34,.12,m,(0,0,.17),seg=64);cyl(.27,1.2,m,(0,0,.7),seg=64);aro(0,0,1.27,.28,.03,m);cyl(.33,.09,m,(0,0,1.34),seg=64);cyl(.25,.05,pr(*ARENA),(0,0,1.40),seg=64);fit('mazmorra_columna',520)
def columna_rota():
    R=np.random.default_rng(2);m=pr(*GRIS,moss=.25,sc=1.2);losa(R,.8,.8,.12,(0,0,.06),m,0,.03);cyl(.34,.12,m,(0,0,.17),seg=64);ico(.29,6,m,(0,0,.2),lambda v:min(1.1,1/max(.25,math.hypot(v.x,v.y))) *(1+.05*noise.fractal(v*3,1,2,4)),(1,1,.8))
    for i,(x,y,a) in enumerate(((.95,.12,.2),(1.5,.28,.45))): cyl(.27,.48,m,(x,y,.27),(0,1.5708,a),seg=48)
    for i in range(16): rock(i+3,R.uniform(.03,.1),m,(R.uniform(-.3,1.8),R.uniform(-.55,.55),.03),4)
    fit('mazmorra_columna_rota')
def escalera():
    R=np.random.default_rng(3);n=9
    for i in range(n):
        v=1-.09*i;m=pr(*['%02x%02x%02x'%tuple(int(int(h[k:k+2],16)*v) for k in(0,2,4)) for h in GRIS])
        a=-.5
        while a<.49: w=min(R.uniform(.28,.45),.5-a);w=w if .5-a-w>.12 else .5-a;losa(R,w-.01,.215,.2,(a+w/2,.9-i*.2,-.1-i*.12),m,0,.015,.005,None,.004);a+=w
    m=MM();
    for s in(-1,1): muro(R,1.9,.22,s*.62,.1,1.5708,.12,m)
    fit('mazmorra_escaleras')
def sarcofago():
    R=np.random.default_rng(4);m=pr(*GRIS,sc=1.1);losa(R,.95,1.9,.12,(0,0,.06),m,0,.03);losa(R,.78,1.7,.4,(0,0,.3),m);losa(R,.86,1.78,.12,(.03,-.02,.55),m,.025,.035);losa(R,.66,1.55,.06,(.03,-.02,.63),m,.025,.03);d=pr('56524c','857f76','aaa499')
    losa(R,.11,1.1,.06,(.03,-.05,.68),d,.025,.02);losa(R,.42,.11,.06,(.03,.22,.68),d,.025,.02);aro(.03,.22,.69,.14,.022,d);fit('mazmorra_sarcofago')
def pinchos():
    R=np.random.default_rng(5);f=pr(*OSC);ir=metal('b5b0a8',.4,.25);h=colmat2('0b0a09');box('b',1.0,1.0,.06,(0,0,.0),h)
    for i in range(5):
        for j in range(5): x,y=-.36+i*.18,-.36+j*.18;cyl(.045,.32,ir,(x,y,.18),(.12,-.12,0),r2=.002,seg=24)
    for s in(-1,1):
        losa(R,1.16,.1,.1,(0,s*.53,.05),f);losa(R,.1,.96,.1,(s*.53,0,.05),f)
    for i in range(4):
        q=-.27+i*.18;box('g',.03,.96,.03,(q,0,.045),ir2(),(0,0,0),.004);box('g',.96,.03,.03,(0,q,.045),ir2(),(0,0,0),.004)
    fit('mazmorra_trampa_pinchos',560)
def ir2(): return metal('46413c',.55)
HU=lambda:hueso()
def hueso(): m=M('hu');v=m.coord();m.base(m.ramp(m.noise(v,5,8,.7),[(.3,'8a7a5c'),(.6,'d3c7a8')]),.7).bump(m.noise(v,22,6),.35,.01);return m.m
def hueson(m,x,y,z,l,a,r=.022):
    cyl(r,l,m,(x,y,z),(0,1.5708,a),seg=16)
    for s in(-1,1):
        for t in(-1,1): ico(r*1.55,3,m,(x+s*l/2*math.cos(a)-t*r*math.sin(a),y+s*l/2*math.sin(a)+t*r*math.cos(a),z))
def craneo(m,x,y,z,s,a):
    def f():
        k=colmat2('0c0907')
        ico(1,5,m,(0,.05,0),lambda v:1+.06*max(0,v.y)-.12*max(0,-v.y-.4)-(.05 if abs(v.x)>.75 else 0),(.165,.19,.15));ico(1,4,m,(0,-.135,.03),None,(.105,.085,.10));ico(1,4,m,(-.09,-.045,.075),None,(.06,.035,.05));ico(1,4,m,(.09,-.045,.075),None,(.06,.035,.05))
        for q in(-1,1): ico(1,4,k,(q*.063,-.035,.118),None,(.043,.040,.042))
        ico(1,3,k,(0,-.103,.128),None,(.017,.028,.02))
        for i in range(6): box('d',.018,.03,.02,(-.052+i*.021,-.192,.095),m,(0,0,0),.004)
    grupo(f,(x,y,z),a,s)
def huesos():
    R=np.random.default_rng(6);m=hueso();craneo(m,0,.05,.14,1.1,.3)
    for i in range(15): a=R.uniform(0,6.28);r=R.uniform(.15,.5);hueson(m,r*math.cos(a),r*math.sin(a),.03+R.uniform(0,.03),R.uniform(.22,.42),R.uniform(0,3.14),R.uniform(.014,.024))
    fit('mazmorra_huesos',620)
def esqueleto():
    m=hueso();craneo(m,0,.78,.13,.85,.15);cyl(.02,.62,m,(0,.32,.06),(1.5708,0,0),seg=12)
    for i in range(9): ico(.032,3,m,(0,.6-i*.07,.07))
    for i in range(6):
        w=.2-.012*abs(i-2)*2;y=.53-i*.058
        for s in(-1,1): rope([(0,y,.08),(s*w*.7,y+.02,.13),(s*w,y-.04,.09),(s*w*.75,y-.10,.04)],.011,m)
    for s in(-1,1):
        hueson(m,s*.13,.58,.08,.2,.1*s,.014);hueson(m,s*.29,.40,.05,.30,1.5708+s*.25,.019);hueson(m,s*.36,.10,.05,.28,1.5708-s*.12 if s>0 else 1.2,.016)
        ico(1,4,m,(s*.075,.0,.06),None,(.085,.07,.045));hueson(m,s*.13,-.25,.05,.42,1.5708+s*.12,.025);hueson(m,s*.17,-.66,.05,.38,1.5708+s*.02,.021)
        for i in range(4): cyl(.009,.1,m,(s*(.16+i*.018)*1.0,-.91,.03),(1.5708,0,s*(i-1.5)*.13),seg=8);cyl(.007,.09,m,(s*(.37+(i-1.5)*.02),-.09,.03),(1.5708,0,(i-1.5)*.15),seg=8)
    fit('mazmorra_esqueleto',560)
def telarana():
    m=M('t').base('e6e6e0',.6).m;R=np.random.default_rng(3);A=np.linspace(0,1.5708,8);L=[R.uniform(.85,1.1) for _ in A]
    for a,l in zip(A,L): rope([(0,0,0),(l*.5*math.cos(a),l*.5*math.sin(a),.0),(l*math.cos(a),l*math.sin(a),0)],.0035,m)
    for k in range(1,12):
        r=.085*k*(1+.01*k)
        for i in range(7):
            if k>8 and R.random()<.3: continue
            a,b=A[i],A[i+1];p=min(r,L[i]);q=min(r,L[i+1]);c=(a+b)/2;rope([(p*math.cos(a),p*math.sin(a),0),((p+q)/2*.87*math.cos(c),(p+q)/2*.87*math.sin(c),0),(q*math.cos(b),q*math.sin(b),0)],.0026,m)
    fit('mazmorra_telarana',620)
def altar():
    R=np.random.default_rng(7);m=pr(*OSC);losa(R,1.7,1.0,.12,(0,0,.06),m,0,.03);losa(R,1.4,.72,.5,(0,0,.3),m);losa(R,1.55,.82,.1,(0,0,.6),m,0,.03)
    tela(-.26,.26,-.45,.45,lambda X,Y:.675-.3*(np.abs(Y)/.45)**14,lambda X,Y:np.where((np.abs(np.abs(X)-.21)<.018)[...,None],c_('a07c2c'),c_('4a0f12')),3,amp=.004);craneo(hueso(),0,.12,.79,.62,0)
    for x,y in((-.6,.22),(-.62,-.12),(-.48,.02),(.6,.2),(.5,-.05),(.63,-.18)): vela(R,x,y,.65,R.uniform(.07,.16))
    b=colmat2('3a1a10');p=colmat2('b9a67c');box('l',.3,.2,.03,(0,-.2,.69),b,(0,0,.08),.006);box('l',.135,.18,.03,(-.071,-.206,.71),p,(0,-.06,.08),.008);box('l',.135,.18,.03,(.071,-.194,.71),p,(0,.06,.08),.008);fit('mazmorra_altar',500,[(-.55,.05,.45,'ffa040',.35),(.58,.0,.45,'ffa040',.35)])
def mesa():
    R=np.random.default_rng(8);W=[wood(axis=0,sc=1.4),wood('46301d','7d5b3a','aa8a5f',0,1.4)];pl=metal('8d8a84',.35)
    for i in range(6): tabla(R,1.7,.125,.05,(0,-.325+i*.13,.6),mats=W)
    for y in(-.68,.68): tabla(R,1.5,.22,.05,(0,y,.36),mats=W)
    for x,y in((-.5,.2),(.35,.22),(-.2,-.2),(.55,-.18)): cyl(.1,.015,pl,(x,y,.635),seg=48);aro(x,y,.643,.095,.008,pl)
    pan=colmat2('9a6428');ico(.075,4,pan,(-.5,.2,.68),lambda v:1+.08*noise.noise(v*3),(1.2,.8,.6));ico(.06,4,colmat2('a3752e'),(.55,-.18,.67),None,(1,1,.6));ico(.05,4,colmat2('8a2015'),(.33,.24,.68));ico(.045,4,colmat2('5d7a22'),(.39,.19,.68))
    w=wood(axis=2,sc=3)
    for x,y in((-.68,.05),(.12,.12),(.0,-.27),(.74,.1)): cyl(.045,.12,w,(x,y,.69),seg=20);aro(x,y,.75,.043,.007,pl);cyl(.036,.004,colmat2('5a3410'),(x,y,.748),seg=20);aro(x+.055,y,.69,.03,.009,w,(1.57,0,0))
    vela(R,.0,.02,.63,.1);fit('mazmorra_mesa_con_comida',520,[(0,.02,.4,'ffa040',.3)])
def silla():
    R=np.random.default_rng(9);W=[wood(axis=0,sc=2)]
    for i in range(4): tabla(R,.42,.095,.04,(0,-.15+i*.1,.4),mats=W)
    tabla(R,.44,.045,.5,(0,.24,.6),mats=W)
    for x in(-.2,.2): cyl(.028,.95,W[0],(x,.24,.47),seg=16);cyl(.028,.42,W[0],(x,-.19,.21),seg=16)
    fit('mazmorra_silla',620)
def cama():
    R=np.random.default_rng(10);W=wood(axis=0,sc=1.6);W1=wood(axis=1,sc=1.6)
    for y in(-1,1): box('b',1.0,.08,.5 if y<0 else .8,(0,y*.98,.3),W)
    for x in(-.47,.47): box('b',.07,1.95,.25,(x,0,.25),W1)
    for x in(-.48,.48):
        for y in(-.98,.98): cyl(.055,.75 if y<0 else .95,W,(x,y,.4),seg=20)
    c=colmat2('c9bfa6');ico(1,5,c,(0,0,.38),lambda v:(max(abs(v.x),abs(v.y),abs(v.z)*1.0)**-1)*.98*(1+.01*noise.noise(v*4)),(.44,.93,.1));ico(1,5,colmat2('ddd6c4'),(0,.7,.52),lambda v:(abs(v.x)**4+abs(v.y)**4+abs(v.z)**2.2)**-.25*(1+.03*noise.noise(v*3)),(.32,.17,.08))
    tela(-.51,.51,-.93,.42,lambda X,Y:.525-.22*(np.abs(X)/.51)**10,lambda X,Y:np.where((Y>.28)[...,None],c_('c3b795'),np.where((np.abs((Y*4)%1-.5)<.07)[...,None],c_('8a7a48'),c_('26402f'))),5,amp=.016);fit('mazmorra_cama',480)
def estante():
    R=np.random.default_rng(11);W=wood(axis=0,sc=1.6);box('b',1.5,.42,.05,(0,0,.4),W);box('b',1.5,.04,.5,(0,.2,.5),W)
    for x in(-.74,.74): box('b',.04,.42,.5,(x,0,.5),W)
    C=[colmat2(h) for h in('4a1512','1d3324','1e2c4a','5a3d18','3a2140','6b5a34','2a2522')];x=-.70
    while x<.66:
        w=R.uniform(.03,.065);d=R.uniform(.22,.32)
        if R.random()<.1: x+=.1;continue
        k=C[R.integers(7)];box('l',w-.004,d,.3,(x+w/2,.17-d/2,.58+R.uniform(-.02,.04)),k,(0,R.normal(0,.03),0),.005);box('p',w-.016,d-.02,.004,(x+w/2,.17-d/2,.735),colmat2('b9a67c'),(0,0,0),.001) if R.random()<0 else None;x+=w
    fit('mazmorra_estante_libros',560)
def almacen():
    caja(-.5,.25,0,1.15,.08);caja(-.08,.3,0,1.0,-.1);barril(.4,.25,0,1.15);barril(.72,.05,0,1.05);barril(.35,-.13,0,1.05);caja(-.45,-.2,0,.9,.4);saco(-.02,-.17,.12,.17,1,'b39a6c');saco(.1,-.42,.11,.15,2,'a58b5e');fit('mazmorra_barriles_y_cajas')
def cadenas():
    R=np.random.default_rng(3);ir=metal('5a544d',.45);box('p',.3,.08,.3,(0,.5,.15),ir)
    for s in(-1,1):
        P=[Vector((s*(.08+.22*math.sin(t*2.2)),.45-t*.75,.03)) for t in np.linspace(0,1,13)]
        for i in range(12): d=P[i+1]-P[i];o=aro(*(P[i]+d/2),.036,.010,ir,(0,(i%2)*1.2,math.atan2(d.y,d.x)));o.scale=(1.25,.75,1)
        aro(P[-1].x,P[-1].y-.08,.03,.09,.019,ir)
    fit('mazmorra_cadenas',620)
def circulo():
    m=M('ci');m.base('1a0a10',1);m.p.inputs['Emission Color'].default_value=(.8,.006,.012,1);m.p.inputs['Emission Strength'].default_value=.8;c=m.m
    for r,t in((1,.016),(.88,.009),(.42,.009)): aro(0,0,0,r,t,c)
    P=[(.88*math.cos(1.5708+i*2.5133),.88*math.sin(1.5708+i*2.5133)) for i in range(6)]
    for a,b in zip(P[:-1],P[1:]): box('l',math.dist(a,b),.02,.012,((a[0]+b[0])/2,(a[1]+b[1])/2,0),c,(0,0,math.atan2(b[1]-a[1],b[0]-a[0])),.002)
    R=np.random.default_rng(3)
    for i in range(20):
        a=i*.314;x,y=.94*math.cos(a),.94*math.sin(a)
        for k in range(3): box('r',R.uniform(.03,.075),.011,.01,(x+R.uniform(-.018,.018),y+R.uniform(-.018,.018),0),c,(0,0,a+R.choice([0,.8,1.57,2.3])),.001)
    fit('mazmorra_circulo_magico',520,[(0,0,1.35,'d01020',.42)])
J={k:v for k,v in globals().items() if k in 'suelo_losas suelo_oscuro suelo_madera muro_recto muro_corto muro_esquina muro_t puerta puerta_ab reja antorcha antorcha_pie brasero cofre cofre_ab tesoro columna columna_rota escalera sarcofago pinchos huesos esqueleto telarana altar mesa silla cama estante almacen cadenas circulo'.split()}
if __name__=='__main__': correr(J)
