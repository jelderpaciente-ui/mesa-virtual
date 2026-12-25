from mina import *
# Tramos que se repiten a lo largo de una linea dibujada. Los "s_" son piezas sueltas (durmiente, tabla, poste)
MA=.35 # sobrante a cada lado para cortar limpio
def durm(v):
    return lambda R:box('d',.205,1.376+R.uniform(-.03,.03),.11,(0,0,.055),WV(1) if v or R.random()<.34 else WY(int(R.integers(2))),(0,0,R.normal(0,.012)),.018,.009,R)
def tabl(R): box('t',.205,1.32+R.uniform(-.04,.04),.07,(0,0,.3),WY(int(R.integers(2))) if R.random()<.8 else WV(1),(R.normal(0,.006),R.normal(0,.012),0),.01,.004,R);[clavo(R.uniform(-.03,.03),y,.34) for y in(-.52,.52)]
def pos(R): poste(0,0,.5)
def posc(R): bar_p(0,0)
def poscer(R): cyl(.085,.7,WV(2),(0,0,.35),r2=.075,seg=18);cyl(.074,.012,CORTE(),(0,0,.704),seg=18)
def poshi(R): box('p',.12,.12,.8,(0,0,.4),NE(),(0,0,0),.02);ico(.075,4,NE(),(0,0,.86))
def rie(ox):
    def f(R):
        m=mt('oxi',lambda:metal('5b3a26',.75,.5)) if ox else None
        for y in(-.432,.432): riel(rec(-2-MA,y,2+MA,y),.11,m)
    return f
def largs(R): [viga(R,-2-MA,y,2+MA,y,.13,.16,.17,1) for y in(-.45,0,.45)]
def cab(R):
    import mina;v=mina.via;mina.via=lambda *a,**k:None
    try: caballete(R,rec(-4+2/3,0,4+2/3,0))
    finally: mina.via=v
def escm(R): # escalera de madera: baja hacia +x
    p=.28
    for i in range(-7,7):
        x=(i+.5)*p;z=1.2-i*.17;box('c',.03,1.18,.17,(x+p/2-.03,0,z-.10),WY(1));box('e',p+.02,1.22,.06,(x,0,z),WY(int(i%8 in(1,4,6))),(0,0,0),.014,.004,R);[clavo(x-.02,y,z+.035) for y in(-.5,.5)]
    for y in(-.66,.66): box('l',4,.11,.3,(0,y,1.28),WX(1),(0,math.atan2(.17,p),0),.014,.003,R)
def escp(R): # escalera de piedra gastada
    p=.4
    for i in range(-6,6):
        z=1.4-i*.2;x=(i+.5)*p;k=int(i%6);q=np.random.default_rng(50+k);c=sorted([-.8,.8,*(q.uniform(-.45,-.1),q.uniform(.15,.5))]);c=c if k%2 else [-.8,q.uniform(-.2,.2),.8]
        for a,b in zip(c[:-1],c[1:]): box('e',p+.05,b-a-.012,.4,(x,(a+b)/2,z-.2+q.uniform(-.008,.008)),mt('pi%d'%int(q.integers(3)),lambda:stone(*[('4c4a46','78746b','9d988c'),('55514a','837d72','aaa394'),('45443f','6f6c65','938f86')][len(C_)%3])),(0,0,q.normal(0,.006)),.03,.012,q)
    for s in(-1,1):
        for i in range(-6,6): z=1.5-i*.2;q=np.random.default_rng(90+int(i%6)+10*s);box('l',p-.015,.24,.6,((i+.5)*p,s*.91,z-.05),mt('bl',lambda:stone('4a4843','706d65','928e84')),(0,0,q.normal(0,.012)),.035,.016,q)
def escb(R): # escalera de marmol
    p=.42;m=mt('mb',lambda:(lambda k:(k.base(k.ramp(k.noise(k.coord(),2.2,9,.62,1.4),[(.3,'5f5a55'),(.46,'989189'),(.7,'b8b0a4')]),.3),k.m)[1])(M('mb')));mo=mt('mo',lambda:metal('b8892e',.3,.95))
    for i in range(-6,6): z=1.4-i*.2;x=(i+.5)*p;box('e',p+.05,1.72,.4,(x,0,z-.2),m,(0,0,0),.022);box('o',.022,1.5,.008,(x+p/2-.05,0,z+.002),mo,(0,0,0),.003)
    for s in(-1,1): box('l',6,.2,.5,(0,s*.93,1.75),m,(0,math.atan2(.2,p),0),.03)
def colg(R): # puente colgante
    n=16;p=4/n
    for i in range(-n//2-2,n//2+2):
        q=np.random.default_rng(200+i%n);box('t',p-.055,1.0+q.uniform(-.06,.06),.05,((i+.5)*p,q.uniform(-.02,.02),.3),mt('cv%d'%int(q.integers(3)),lambda:[WV(1),WY(1),WY(0)][len(C_)%3]),(q.normal(0,.02),q.normal(0,.02),q.normal(0,.028)),.01,.01,q)
    for y in(-.42,.42): rope([(x,y+.008*math.sin(x*PI*2),.345) for x in np.linspace(-2.6,2.6,60)],.026,CO())
    for y in(-.63,.63):
        rope([(x,y+.03*math.cos(x*PI),.8) for x in np.linspace(-2.6,2.6,90)],.034,CO())
        for i in range(-3,4): x=i*.8+.4 if 0 else i*1.0;rope([(x-.03,y+.03*math.cos(x*PI),.8),(x,y*.85,.5),(x+.02,y*.68,.33)],.016,CO())
def ppie(R): # puente de piedra con pretil
    T=lambda k:mt('pp%d'%k,lambda:stone(*[('55524b','827d72','a8a294'),('4d4b46','757169','9a958b'),('5c564c','8b8374','b0a794')][k]))
    fil=np.linspace(-.78,.78,7)
    for j,(a,b) in enumerate(zip(fil[:-1],fil[1:])):
        q=np.random.default_rng(300+j);w=q.uniform(.27,.46,12);w=w/w.sum()*4;x=-2+q.uniform(0,.35)
        for l in w:
            c=x+l/2;ro,kk,dz=q.normal(0,.015),int(q.integers(3)),q.uniform(-.015,.015);sd=int(q.integers(9999))
            for d in(-4,0,4):
                if abs(c+d)<2.6: box('l',l-.022,b-a-.02,.2,(c+d,(a+b)/2,.3+dz),T(kk),(0,0,ro),.04,.018,np.random.default_rng(sd))
            x+=l
    for s in(-1,1):
        q=np.random.default_rng(330+s);w=q.uniform(.42,.6,8);w=w/w.sum()*4;x=-2+.17
        for l in w:
            c=x+l/2;kk=int(q.integers(3));sd=int(q.integers(9999));ro=q.normal(0,.01)
            for d in(-4,0,4):
                if abs(c+d)<2.6: box('l',l-.02,.27,.6,(c+d,s*.92,.45),T(kk),(0,0,ro),.045,.018,np.random.default_rng(sd))
            x+=l
def adoq(R): # calle de adoquin con orillas disparejas
    T=lambda k:mt('ad%d'%k,lambda:stone(*[('5a5349','857a6a','aa9d89'),('4b4a48','74726c','98958c'),('5e5143','8d7a64','b39d82'),('55585a','7e8285','a2a6a6')][k]))
    fil=np.linspace(-.84,.84,8)
    for j,(a,b) in enumerate(zip(fil[:-1],fil[1:])):
        q=np.random.default_rng(400+j);w=q.uniform(.24,.40,12);w=w/w.sum()*4;x=-2+q.uniform(0,.35);bo=j in(0,6)
        for l in w:
            c=x+l/2;ro,kk,dz,dy=q.normal(0,.025),int(q.choice([0,1,1,2,3])),q.uniform(-.015,.015),q.uniform(-.05,.05) if bo else q.normal(0,.006);sd=int(q.integers(9999));x+=l
            for d in(-4,0,4):
                if abs(c+d)<2.6: box('l',l-.03,b-a-.03,.16,(c+d,(a+b)/2+dy,.08+dz),T(kk),(0,0,ro),.05,.016,np.random.default_rng(sd))
def pmet(R): # pasarela de metal con rejilla
    a=mt('ac',lambda:metal('565d64',.42));b=mt('ac2',lambda:metal('7f878f',.35));ne=mt('ng',lambda:(lambda m:(m.base('0b0d10',1),m.m)[1])(M('ng')));box('f',5,1.2,.02,(0,0,.05),ne)
    for i in range(-24,25): box('b',.026,1.2,.05,(i*.1,0,.2),a,(0,0,0),.004)
    for y in np.arange(-.5,.51,.1): box('b',5,.026,.05,(0,y,.215),a,(0,0,0),.004)
    for s in(-1,1): box('l',5,.13,.16,(0,s*.62,.24),b,(0,0,0),.02);box('am',5,.03,.012,(0,s*.62,.326),mt('ama',lambda:colmat2('c9981c')),(0,0,0),.002)
    for i in range(-2,3): box('t',.12,1.24,.08,(i*1.0,0,.23),b,(0,0,0),.012);[cyl(.02,.02,NE(),(i*1.0,y,.28),seg=10) for y in(-.4,.4)]
def bvig(R): viga(R,-2-MA,.0,2+MA,.0,.075,.06,.5,0);viga(R,-2-MA,.035,2+MA,.035,.06,.06,.28,1)
def cvig(R):
    for y,z in((-.02,.55),(.03,.3)): cyl(.043,4+2*MA,WV(0),(0,y,z),(0,PI/2,0),seg=14)
def rejh(R): # reja de hierro con puntas
    for y,z in((0,.7),(.0,.2)): box('b',4+2*MA,.05,.04,(0,y,z),NE(),(0,0,0),.006)
    for i in range(-11,12): cyl(.026,.95,NE(),(i*.2+.1,0,.48),seg=10);cyl(.045,.13,NE(),(i*.2+.1,0,1.0),r2=.004,seg=8)
def cuer(R): rope([(x,0,.6) for x in np.linspace(-2-MA,2+MA,40)],.032,CO())
def losa_(R):
    n=7;a=np.sort(R.uniform(0,TA,n)+0);a=np.linspace(0,TA,n,endpoint=False)+R.uniform(-.25,.25,n);r=R.uniform(.82,1.08,n);P=[(.34*r[i]*math.cos(a[i]),.46*r[i]*math.sin(a[i])) for i in range(n)]
    v=[(x,y,0) for x,y in P]+[(x,y,.11) for x,y in P];f=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)];me=bpy.data.meshes.new('l');me.from_pydata(v,[],f);o=link(me,mt('lj%d'%int(R.integers(3)),lambda:stone(*[('5a574f','8a8578','aea896'),('514f4a','7b776e','9f9a8f'),('5f584c','8f8674','b5ab96')][len(C_)%3],moss=.3)));b=o.modifiers.new('b','BEVEL');b.width=.04;b.segments=3
# terreno: borde repetible, se cose al final
def ondas(X,s,k=1): q=np.random.default_rng(s).uniform(0,TA,5);return k*sum(a*np.sin(TA*n*X/4+f) for a,n,f in zip((.05,.045,.035,.02,.012),(1,2,3,5,9),q))
def grie(R):
    W=5.2;H=2.4;n=1300;X,Y=np.meshgrid(np.linspace(-W/2,W/2,n),np.linspace(H/2,-H/2,int(n*H/W)));up=.98+ondas(X,3);lo=-.98+ondas(X,8);d=np.minimum(up-Y,Y-lo);V=d/.44;ladera(R,X,Y,X,V,1.0,9,23,1.0,(V>-.06)&(V<1.03));ne=mt('neg',lambda:(lambda m:(m.base('010101',1),setattr(m.p.inputs['Specular IOR Level'],'default_value',0),m.m)[2])(M('neg')));grid(X,Y,0*X-.05,np.zeros((*X.shape,3)),ne,V>.9)
    for s,q in((3,1),(8,-1)):
        for x in R.uniform(-2,2,34):
            y=q*.98+float(ondas(np.array(x),s))+q*R.normal(.02,.035);sd=int(R.integers(9999));r=R.uniform(.035,.12);k=int(R.integers(3))
            for dd in(-4,0,4):
                if abs(x+dd)<2.6: col(rock(sd,r,RC(k),(x+dd,y,1.0),4),np.random.default_rng(sd))
def desl(R):
    W=5.2;n=1150;g=np.linspace(-W/2,W/2,n);h=np.linspace(.75,-.75,330);X,Y=np.meshgrid(g,h);up=.44+ondas(X,4);lo=-.42+ondas(X,9);V=(up-Y)/(up-lo);ladera(R,X,Y,X,V,.95,5,11,.35,(V>-.05)&(V<1.0))
    for x in R.uniform(-2,2,42):
        y=-.42+float(ondas(np.array(x),9))+R.normal(-.01,.05);sd=int(R.integers(9999));r=R.uniform(.035,.12);k=int(R.integers(3))
        for dd in(-4,0,4):
            if abs(x+dd)<2.6: col(rock(sd,r,RC(k),(x+dd,y,.02),4),np.random.default_rng(sd))
def orr(R): # piedras sueltas en el borde de un abismo, repetibles
    for x in R.uniform(-2,2,95):
        y=R.normal(0,.085)+.03*math.sin(x*PI)+.04*math.sin(x*PI*1.5+1);r=float(np.clip(R.gamma(3,.017),.022,.13));sd=int(R.integers(9999));k=int(R.integers(3))
        for dd in(-4,0,4):
            if abs(x+dd)<2.35: col(rock(sd,r,RC(k),(x+dd,y,.0),4),np.random.default_rng(sd))
S_=[('s_dur%d'%i,.34,1.6,durm(0)) for i in range(8)]+[('s_durv%d'%i,.34,1.6,durm(1)) for i in range(8)]+[('s_tab%d'%i,.26,1.5,tabl) for i in range(12)]+[('s_pos%d'%i,.34,.34,pos) for i in range(3)]+[('s_posc%d'%i,.34,.34,posc) for i in range(3)]+[('s_poscer%d'%i,.34,.34,poscer) for i in range(3)]+[('s_poshi%d'%i,.34,.34,poshi) for i in range(1)]+[('s_losa%d'%i,.9,1.2,losa_) for i in range(8)]
L_=[('t_riel',4,1.2,rie(0)),('t_rielv',4,1.2,rie(1)),('t_largs',4,1.2,largs),('t_caba',4,2.4,cab),('t_escm',2.24,1.6,escm),('t_escp',2.4,2.2,escp),('t_escb',2.52,2.2,escb),('t_colg',4,1.6,colg),('t_ppie',4,2.3,ppie),('t_adoq',4,2,adoq),('t_pmet',2,1.5,pmet),('t_bvig',4,.3,bvig),('t_cvig',4,.3,cvig),('t_rejh',4,.3,rejh),('t_cuer',4,.2,cuer),('t_orr',4,.7,orr)]
G_=[('t_grie',4.6,2.6,grie),('t_desl',4.6,1.8,desl)]
if __name__=='__main__':
    q=sys.argv[1];spp=int(sys.argv[2]);ppu=int(sys.argv[3]);so=set(sys.argv[4:]);l=dict(S=S_,L=L_,G=G_)[q];l=[x for x in l if not so or x[0] in so]
    hoja(l,spp,ppu,14 if q=='S' else 9 if q=='L' else 6,.3 if q=='S' else 4.4 if q=='L' else 1.6,ord(q))
