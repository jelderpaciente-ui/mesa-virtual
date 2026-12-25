from pue import *
PPU=200
def F(n,glow=()):
    fit(n,PPU*2,glow,cap=99999);p=f'out/{n}.png';im=Image.open(p);im.resize((max(1,round(im.width/2)),max(1,round(im.height/2))),Image.LANCZOS).save(p)
wd=lambda ax=0,sc=1.6,t=0:wood(*[('3a2718','6f4d2f','a07a50'),('2a180d','52301a','7c4e2c'),('5a4023','9a7443','c9a470')][t],ax,sc)
plata=lambda:metal('9a9791',.3);oro=lambda:metal('b8892e',.3,.95);hie=lambda:metal('35322f',.5);barro=lambda c='8a4a2a':colmat2(c)
def pieza(fn): return lambda R:fn(R)
def mesa_r(R,L=1.8,W=.9,t=0):
    n=max(3,round(W/.15));[tabla(R,L,W/n-.004,.05,(0,-W/2+(i+.5)*W/n,.7),mats=[wd(0,1.3,t)]) for i in range(n)]
    for x in(-1,1): box('t',.07,W-.02,.03,(x*(L/2-.12),0,.735),wd(1,1.5,t),(0,0,0),.008)
def mesa_o(R,r=.6,t=0):
    cyl(r,.05,wd(0,1.3,t),(0,0,.7),seg=128);k=colmat2('140c07');n=max(2,round(2*r/.17))
    for i in range(1,n): y=-r+i*2*r/n;l=2*math.sqrt(max(0,(r-.03)**2-y*y));box('g',l,.006,.004,(0,y,.7255),k,(0,0,0),.0005)
    aro(0,0,.703,r-.012,.026,wd(0,2,t))
def silla_(R,t=0):
    for i in range(4): tabla(R,.44,.10,.04,(0,-.17+i*.106,.42),mats=[wd(0,2,t)])
    tabla(R,.46,.05,.14,(0,.245,.50),mats=[wd(0,2,t)])
    for x in(-.205,.205): cyl(.028,.18,wd(2,2,t),(x,.245,.5),seg=16);cyl(.024,.03,wd(2,2,t),(x,-.20,.435),seg=16)
def cojin(R,x,y,z,sx,sy,sz,h,rot=0): return ico(1,5,colmat2(h),(x,y,z),lambda v:(abs(v.x)**5+abs(v.y)**5+abs(v.z)**2.2)**-.2*(1+.02*noise.noise(v*3+Vector((x*9,y*7,0)))),(sx,sy,sz),(0,0,rot))
def plato(R,m=None,r=.14,x=0,y=0,z=0): m=m or barro('c9bda2');cyl(r,.012,m,(x,y,z+.006),seg=64);aro(x,y,z+.014,r-.012,.011,m);aro(x,y,z+.012,r*.66,.004,m)
def pan_(x,y,z,s=.09,rot=0): ico(s,5,colmat2('a86c2e'),(x,y,z),lambda v:1+.05*noise.noise(v*3)-.10*math.exp(-((v.x*3)%1-.5)**2*60)*max(0,v.z),(1.35,.8,.62),(0,0,rot))
def vaso(R,x,y,z,m,liq='5a2a0c',r=.045,h=.12,asa=1):
    cyl(r,h,m,(x,y,z+h/2),seg=32);cyl(r*.84,.004,colmat2(liq),(x,y,z+h+.002),seg=32);aro(x,y,z+h,r*.93,.006,m)
    if asa: aro(x+r*1.35,y,z+h*.55,r*.55,.009,m,(1.3,0,0))
def fuentec(R,r,m): plato(R,m,r)
def pollo(R):
    fuentec(R,.21,plata());k=M('p').base('9a4a12',.35);k.bump(k.noise(k.coord(),40,5),.4,.01);m=k.m;ico(1,5,m,(0,.0,.07),lambda v:1+.05*noise.noise(v*3),(.105,.135,.08))
    for s in(-1,1): ico(1,4,m,(s*.075,-.09,.065),None,(.04,.075,.042),(0,0,s*.35));cyl(.011,.06,hueso(),(s*.105,-.175,.06),(1.57,0,s*.35),seg=12);ico(.017,3,hueso(),(s*.115,-.205,.06));ico(1,4,m,(s*.105,.03,.07),None,(.027,.07,.03),(0,0,-s*.3))
    H=colmat2('4d7a26');[ico(1,3,H,(.165*math.cos(a),.165*math.sin(a),.03),None,(.03,.014,.008),(0,0,a+1)) for a in np.linspace(0,6,17)]
def queso(R,entero=1):
    n,k=2,70;m=colmat2('d79a2a');i=colmat2('e8c266');cyl(.13,.07,m,(0,0,.035),seg=64)
    for a in range(1): pass
    ks=colmat2('caa04a');grupo(lambda:(box('q',.12,.06,.06,(.06,0,.03),i,(0,0,0),.006),),(.12,-.13,0),.6);box('c',.13,.004,.002,(.06,.02,.071),ks,(0,0,.4),.0005);box('c',.13,.004,.002,(.06,-.02,.071),ks,(0,0,-.35),.0005)
def fruta(R,z=.03,r0=.1,n=17):
    C=[('a01810',.036),('5f8a22',.036),('c97a12',.038),('c9a81e',.034),('4a1438',.014)]
    for i in range(n):
        c,r=C[i%5];q=r0*math.sqrt(R.random());a=R.uniform(0,6.28)
        if c=='4a1438':
            for j in range(12): ico(r,3,M('u').base(c,.25).m,(q*math.cos(a)+R.normal(0,.022),q*math.sin(a)+R.normal(0,.022),z+.035+R.uniform(0,.02)))
        else: ico(r,4,M('f').base(c,.3).m,(q*math.cos(a),q*math.sin(a),z+.02+.04*(1-q/r0)),lambda v:1-.10*max(0,v.z-.8)*5)
def cuenco(R,m,r,liq,cosas=0):
    bpy.ops.mesh.primitive_cone_add(vertices=64,radius1=r*.6,radius2=r,depth=r*.7,location=(0,0,r*.35));bpy.context.object.data.materials.append(m);aro(0,0,r*.7,r*.97,.012,m)
    if liq: cyl(r*.9,.004,M('l').base(liq,.15).m,(0,0,r*.705),seg=48)
    for i in range(cosas): a=R.uniform(0,6.28);q=r*.7*math.sqrt(R.random());ico(.018,3,colmat2(['c96a1a','6f8a32','d8c28a','8a3a1a'][i%4]),(q*math.cos(a),q*math.sin(a),r*.71),None,(1,.8,.5))
def libro(R,x=0,y=0,z=0,c='5a1712',rot=0,s=1):
    def f(): box('l',.18*s,.24*s,.045,(0,0,.0225),colmat2(c),(0,0,0),.006);box('d',.12*s,.004,.002,(0,.07*s,.046),oro(),(0,0,0),.0005);box('d',.12*s,.004,.002,(0,-.07*s,.046),oro(),(0,0,0),.0005);ico(.016*s,3,oro(),(0,0,.045),None,(1,1,.3));box('p',.006,.23*s,.034,(.0885*s,0,.0225),colmat2('cdbd95'),(0,0,0),.001)
    grupo(f,(x,y,z),rot)
def abierto(R):
    p=colmat2('cbb98d');box('l',.40,.27,.015,(0,0,.008),colmat2('4a1a10'),(0,0,0),.005);t=colmat2('3a2a1c')
    for s in(-1,1):
        box('p',.185,.25,.03,(s*.095,0,.03),p,(0,-s*.07,0),.008)
        for i in range(12): l=R.uniform(.10,.14);box('t',l,.0035,.001,(s*.095-(.14-l)/2,.10-i*.0175,.0465+(.002)),t,(0,-s*.07,0),.0002)
def pergamino(R,mapa=0):
    n=240;X,Y=np.meshgrid(np.linspace(-.24,.24,n),np.linspace(-.17,.17,n));C=lerp(c_('9c8150'),c_('d3bc88'),(.55+.13*nz((n,n),14,5)-1.2*np.exp(-np.minimum(.24-np.abs(X),.17-np.abs(Y))/.012)*.3).clip(0,1))
    if mapa:
        h=nz((n,n),26,31);C=np.where((h>.1)[...,None],C*.82,C);C=np.where((np.abs(h-.1)<.05)[...,None],c_('4a3018'),C);C=np.where((np.abs(nz((n,n),34,9))<.03)[...,None]&(h>.1)[...,None],c_('8a1c12'),C)
    else:
        for i in range(12): e=R.uniform(.08,.19);C[(np.abs(Y-(.115-i*.02))<.0018)&(X<e)&(X>-.19)&(np.sin(X*160+i)>-.6)]=c_('3a2614')
    grid(X,Y,.01+.004*nz((n,n),40,3)+.06*(np.abs(X)/.24)**9,C,colmat(.9));
    for s in(-1,1): cyl(.017,.35,colmat2('b99c64'),(s*.245,0,.03),(1.5708,0,0),seg=20)
def cama_(R,W,h1,h2,seed,t=0):
    L=2.05;k=wd(0,1.6,t);k1=wd(1,1.6,t);box('c',W+.06,.07,.7,(0,L/2,.35),k);box('c',W+.06,.07,.5,(0,-L/2,.25),k)
    for s in(-1,1): box('l',.06,L,.3,(s*W/2,0,.2),k1);[cyl(.045,.75 if y>0 else .55,k,(s*(W/2+.0),y*L/2,.38 if y>0 else .28),seg=20) for y in(-1,1)]
    cojin(R,0,0,.34,W/2-.03,L/2-.05,.10,'c9bfa6')
    np_=1 if W<1.2 else 2
    for i in range(np_): cojin(R,(i-(np_-1)/2)*W*.47,L/2-.25,.51,min(.33,W*.22 if np_==2 else .33),.17,.075,'ddd6c4',R.normal(0,.05))
    w=W/2+.015;tela(-w,w,-L/2+.06,.50,lambda X,Y:.535-.20*(np.abs(X)/w)**12,lambda X,Y:np.where((Y>.36)[...,None],c_('c9bd9c'),np.where((np.abs((Y*3.5)%1-.5)<.06)[...,None],c_(h2),c_(h1))),seed,amp=.018)
def mueble(R,W,D,h,t=0,puertas=0):
    n=max(2,round(D/.14));[tabla(R,W,D/n-.003,.04,(0,-D/2+(i+.5)*D/n,h),mats=[wd(0,1.5,t)]) for i in range(n)];box('b',W-.05,D-.04,h-.02,(0,.01,h/2),wd(0,1.5,t))
    for i in range(puertas): x=(i-(puertas-1)/2)*(W/puertas);box('d',W/puertas-.03,.02,h-.1,(x,-D/2-.0,h/2),wd(0,1.5,t));ico(.018,3,oro(),(x+(.06 if i%2==0 else -.06),-D/2-.025,h*.8))
def estante_(R,W,D,que):
    k=wd(0,1.6);box('b',W,D,.04,(0,0,.4),k);box('b',W,.035,.42,(0,D/2-.018,.5),k);[box('b',.035,D,.42,(x,0,.5),wd(1,1.6)) for x in(-W/2+.018,W/2-.018)];box('b',W,.03,.1,(0,-D/2+.015,.43),k)
    if que=='libros':
        x=-W/2+.05
        while x<W/2-.09:
            w=R.uniform(.028,.055);d=R.uniform(.20,.26);c=['4a1512','1d3324','1e2c4a','5a3d18','3a2140','6b5a34','2a2522'][R.integers(7)]
            if R.random()<.07:x+=.06;continue
            box('l',w-.003,d,.26,(x+w/2,D/2-.04-d/2,.56),colmat2(c),(0,0,0),.005);x+=w
    if que=='frascos':
        x=-W/2+.10
        while x<W/2-.07:
            r=R.uniform(.035,.055);y=R.uniform(-.03,.05);h=['3a8a5a','8a2a7a','2a5a9a','b0801a','a02a1a','6a8a2a'][R.integers(6)];g=M('v').base(h,.05);g.p.inputs['Coat Weight'].default_value=.8;ico(r,4,g.m,(x,y,.47));cyl(r*.4,r*1.2,g.m,(x,y,.47+r*1.1),seg=20);cyl(r*.36,.02,colmat2('9a744a'),(x,y,.47+r*1.75),seg=16);x+=2*r+R.uniform(.015,.05)
    if que=='comida':
        x=-W/2+.12
        for i in range(int(W/.2)):
            if i%3==0: pan_(x,0,.47,.075,1.4)
            elif i%3==1: cyl(.075,.06,colmat2('d79a2a'),(x,0,.45),seg=40)
            else: cyl(.065,.2,barro(),(x,0,.52),seg=32,r2=.045);cyl(.04,.01,colmat2('caa878'),(x,0,.625),seg=24)
            x+=W/int(W/.2)*.93
def chimenea_(R):
    m=pr(*GRIS);[losa(R,.32,.28,.9,(-.8+i*.32,.33,.45),m) for i in range(6)];[losa(R,.28,.3,.8,(s*.82,y,.4),m) for s in(-1,1) for y in(.05,-.22)];[losa(R,.34,.22,.1,(-.67+i*.335,-.46,.05),m) for i in range(5)];box('f',1.36,.62,.04,(0,-.05,.05),colmat2('15110e'));b=wood('0d0a08','2a1d14','5d432c',0,2)
    for y,a in((-.08,.12),(.06,-.1),(-.01,.35)): cyl(.055,.85,b,(0,y,.14),(0,1.5708,a),seg=16)
    e=brasa();[rock(i+1,R.uniform(.025,.05),e,(R.normal(0,.2),R.normal(0,.09),.10),3) for i in range(70)];llama(R,0,0,.17,.24,(0,-.25,.95),9)
def cocina_(R):
    m=pr(*GRIS);[losa(R,.35,.42,.8,(-.7+i*.35,.22,.4),m) for i in range(5)];[losa(R,.35,.42,.8,(-.7+i*.35,-.22,.4),m) for i in range(5)];ir=hie()
    for x in(-.42,.2):
        cyl(.21,.015,ir,(x,0,.81),seg=48);aro(x,0,.82,.21,.012,ir);aro(x,0,.82,.12,.008,ir)
    box('b',.35,.7,.02,(.68,0,.81),wd(1,2),(0,0,0),.01)
def tina(R):
    k=wd(2,2);n=26
    for i in range(n): a=i*6.283/n;box('t',.155,.03,.5,(.78*math.cos(a)*.98,.42*math.sin(a)*1.0,.25),k,(0,0,math.atan2(.78*math.sin(a+1.5708),.42*0+ -.78*math.sin(a)) if 0 else math.atan2(.42*math.cos(a),-.78*math.sin(a))),.006)
    n=200;X,Y=np.meshgrid(np.linspace(-.78,.78,n),np.linspace(-.42,.42,n));w=M('a');w.base('4a7d80',.06);w.bump(w.noise(w.coord(),6,2,.5,1),.2,.04);grid(X,Y,0*X+.38,np.ones((n,n,3)),w.m,(X/.76)**2+(Y/.40)**2<1)
    for z in(.42,): rope([(.80*math.cos(a),.44*math.sin(a),z) for a in np.linspace(0,6.4,60)],.012,hie())
def cubo(R,agua=1):
    k=wd(2,3);bpy.ops.mesh.primitive_cone_add(vertices=40,radius1=.11,radius2=.15,depth=.28,location=(0,0,.14),end_fill_type='NOTHING');bpy.context.object.data.materials.append(k);aro(0,0,.28,.148,.012,k);aro(0,0,.24,.15,.007,hie());cyl(.138,.004,M('a').base('3f7378' if agua else '2a1a0e',.08 if agua else .9).m,(0,0,.22),seg=40);rope([(-.15,0,.27),(-.12,.10,.29),(0,.155,.30),(.12,.10,.29),(.15,0,.27)],.007,hie())
def planta(R,cs=('24481c','44702c','74a048'),fl=None):
    global INNER
    m=barro('9a4f2c');cyl(.15,.26,m,(0,0,.13),r2=.18,seg=48);aro(0,0,.26,.18,.02,m);cyl(.165,.01,colmat2('2a1a10'),(0,0,.25),seg=40);H=[hojam2(i,cs) for i in range(3)]
    for i in range(24): t=i/24;inst(H[i%3],(0,0,.26+.10*t),(.25+.85*t,0,i*2.4),(.32-.16*t))
    for h in H: bpy.data.objects.remove(h)
    if fl:
        for i in range(9): a=i*2.4;q=.03+.018*i;[ico(.022,3,M('f').base(fl,.5).m,(q*math.cos(a)+.026*math.cos(k*1.257),q*math.sin(a)+.026*math.sin(k*1.257),.50),None,(1,.7,.3),(0,0,k*1.257)) for k in range(5)];ico(.012,3,colmat2('d9a21e'),(q*math.cos(a),q*math.sin(a),.51))
def hojam2(i,cs):
    from cul import hojam
    return hojam(.42,1,.45,.35,.02,i,cs)
def barra(R,L,esq=0):
    def f(l): [tabla(R,l,.165,.06,(0,-.165+i*.168,1.0),mats=[wd(0,1.2,1)]) for i in range(3)];box('b',l-.06,.44,.95,(0,0,.48),wd(0,1.2));cyl(.022,l,oro(),(0,-.29,.9),(0,1.5708,0),seg=16)
    f(L)
    if esq: grupo(lambda:f(1.4),(-L/2+.25,-.95,0),1.5708)
def escalera_m(R,n=11):
    for i in range(n): box('e',1.0,.265,.05,(0,-1.3+i*.255,.2+i*.17),wd(0,1.6),(R.normal(0,.004),0,0),.012)
    for s in(-1,1): box('l',.07,2.95,.08,(s*.54,0,1.25),wd(1,1.6),(math.atan2(.17,.255),0,0));[cyl(.045,.6,wd(2),(s*.54,-1.36+i*1.36,.5+i*.9),seg=16) for i in range(3)]
def puerta_s(R):
    for i in range(6): box('t',.148,.05,.09,(-.375+i*.15,0,.05),wd(0,1.6),(0,0,0),.006)
    box('b',.9,.052,.02,(0,0,.1),wd(0,1.6),(0,0,0),.004);[box('h',.05,.075,.115,(x,0,.055),hie(),(0,0,0),.006) for x in(-.33,.33)];[aro(.30,s*.05,.09,.035,.007,hie(),(1.2*s,0,0)) for s in(-1,1)]
def banco_i(R):
    for i in range(3): tabla(R,2.4,.13,.05,(0,-.13+i*.135,.45),mats=[wd(0,1.3,1)])
    tabla(R,2.4,.06,.2,(0,.24,.6),mats=[wd(0,1.3,1)]);[box('l',.07,.52,.22,(x,.03,.58),wd(1,1.3,1)) for x in(-1.2,1.2)]
def sillon(R,h='5a1816'):
    cojin(R,0,-.04,.42,.31,.31,.13,h);cojin(R,0,.33,.55,.40,.12,.22,h);[cojin(R,s*.36,-.02,.5,.10,.36,.16,h) for s in(-1,1)];[ico(.022,3,oro(),(x,.33,.765),None,(1,1,.4)) for x in(-.2,0,.2)]
def alf_r(R):
    n=600;X,Y=np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,n));r=np.hypot(X,Y);a=np.arctan2(Y,X);C=np.where((((r*7)%1)<.5)[...,None],c_('23405a'),c_('6d1c18'));C=np.where((np.abs(r-.93)<.02)[...,None]|(np.abs(r-.62-.03*np.cos(a*12))<.013)[...,None],c_('b59650'),C);C=np.where((r<.28+.06*np.cos(a*8))[...,None],c_('b59650'),C);C=np.where((r<.17+.04*np.cos(a*8))[...,None],c_('23405a'),C);grid(X,Y,.015+.005*nz((n,n),22,3),C*(1+.07*nz((n,n),1.2,4))[...,None],colmat(.95,.6,140,.1),r<.985+.0*X)
def pesebre(R):
    k=wd(0,1.6);[box('p',1.6,.05,.35,(0,s*.26,.35),k) for s in(-1,1)];[box('p',.05,.55,.35,(s*.8,0,.35),wd(1,1.6)) for s in(-1,1)];n=7000;P=np.c_[R.uniform(-.76,.76,n),R.uniform(-.23,.23,n),R.uniform(.36,.47,n)];a=R.uniform(0,6.28,n);l=R.uniform(.05,.13,n)[:,None];d=np.c_[np.cos(a),np.sin(a),R.normal(0,.2,n)]*l;d[:,1]*=.6;b=np.c_[-np.sin(a),np.cos(a),0*a]*.003;quads('p',np.stack([P-d/2-b,P-d/2+b,P+d/2+b,P+d/2-b],1),pal(R,n,['8a6a24','c4a04a','e4cc88'],.2),leafmat(.15))
def muela(R):
    m=pr('6b665c','989183','bfb7a6',sc=2);cyl(.75,.25,m,(0,0,.12),seg=96);cyl(.68,.2,m,(0,0,.35),seg=96);k=colmat2('4d483f')
    for i in range(16): a=i*.3927;box('s',.48,.018,.01,(.39*math.cos(a),.39*math.sin(a),.452),k,(0,0,a+.25),.002)
    cyl(.09,.02,colmat2('0d0b09'),(0,0,.45),seg=32);aro(0,0,.455,.10,.018,hie());box('p',1.9,.09,.09,(.35,0,.6),wd(0,1.5),(0,0,.5),.015);n=9000;a=R.uniform(0,6.28,n);r=.72+np.abs(R.normal(0,.05,n));P=np.c_[r*np.cos(a),r*np.sin(a),np.full(n,.26)];leaves(P,R.normal(size=(n,3))+[0,0,2],.016,R,np.full((n,3),.75),colmat(.9),.9)
def telar(R):
    k=wd(0,1.6);k1=wd(1,1.6);[box('l',.07,1.3,.1,(s*.6,0,.7),k1) for s in(-1,1)];[cyl(.045,1.3,k,(0,y,.72),(0,1.5708,0),seg=20) for y in(-.55,.0,.55)];tela(-.5,.5,-.53,-.05,lambda X,Y:.76+0*X,lambda X,Y:np.where((((X+Y)*9)%1<.5)[...,None]^(((X-Y)*9)%1<.5)[...,None],c_('7a1c18'),c_('c9b47e')),4,amp=.003);w=colmat2('d3c6a4');[box('h',.004,.6,.004,(x,.26,.76),w,(0,0,0),.0005) for x in np.linspace(-.5,.5,46)];tabla(R,1.1,.25,.05,(0,-.95,.45),mats=[k])
def trabajo(R):
    mesa_r(R,1.9,.75,0);a=plata();h=wd(0,3,2);cyl(.016,.28,h,(-.6,.05,.76),(0,1.5708,.5),seg=14);box('m',.045,.11,.045,(-.72,-.02,.765),hie(),(0,0,.5),.006);n=60;box('s',.42,.09,.006,(.05,.13,.75),a,(0,0,-.1),.001);box('s',.12,.12,.025,(.30,.105,.755),h,(0,0,-.1),.02);box('c',.26,.022,.008,(.1,-.15,.75),a,(0,0,.2),.002);cyl(.014,.12,h,(.28,-.115,.755),(0,1.5708,.2),seg=12);[box('v',R.uniform(.1,.3),.05,.03,(.62+R.uniform(-.05,.1),-.2+i*.1,.755),wd(0,2,2),(0,0,R.uniform(-.5,.5)),.004) for i in range(4)]
    n=500;P=np.c_[R.uniform(-.85,.85,n),R.uniform(-.33,.33,n),np.full(n,.735)];leaves(P,R.normal(size=(n,3))+[0,0,1],.018,R,pal(R,n,['a07a44','dcc08c']),leafmat(.1),.5)
def candel(R):
    m=oro();cyl(.09,.02,m,(0,0,.01),seg=40);cyl(.018,.25,m,(0,0,.13),seg=16);[(rope([(0,0,.2),(.08*math.cos(a),.08*math.sin(a),.17),(.14*math.cos(a),.14*math.sin(a),.24)],.009,m),cyl(.03,.01,m,(.14*math.cos(a),.14*math.sin(a),.25),seg=24),vela(R,.14*math.cos(a),.14*math.sin(a),.25,.08,.015)) for a in(0,2.094,4.189)];vela(R,0,0,.27,.1,.017)
def botella(R):
    g=M('v').base('16301a',.05);g.p.inputs['Coat Weight'].default_value=1;m=g.m;cyl(.042,.2,m,(0,0,.042),(0,1.5708,0),seg=32);cyl(.042,.05,m,(.125,0,.042),(0,1.5708,0),r2=.015,seg=32);cyl(.015,.08,m,(.185,0,.042),(0,1.5708,0),seg=20);cyl(.012,.02,colmat2('a57b4a'),(.232,0,.042),(0,1.5708,0),seg=16);aro(.21,0,.042,.016,.004,m,(0,1.5708,0));box('e',.09,.06,.002,(-.01,0,.0845),colmat2('cdbd95'),(0,0,0),.0005)
def cubiertos(R):
    a=plata();box('m',.13,.022,.004,(.05,.045,.01),a,(0,0,0),.002);cyl(.010,.09,wd(0,4),(-.06,.045,.012),(0,1.5708,0),seg=12);box('t',.11,.009,.005,(-.03,0,.01),a,(0,0,0),.002);box('t',.012,.034,.005,(.035,0,.01),a,(0,0,0),.002);[box('t',.055,.005,.004,(.065,y,.01),a,(0,0,0),.001) for y in(-.0135,0,.0135)];cyl(.006,.12,a,(-.04,-.05,.01),(0,1.5708,0),seg=10);ico(1,4,a,(.045,-.05,.012),None,(.032,.021,.007))
def escoba(R):
    cyl(.016,1.2,wd(0,2,2),(-.3,0,.03),(0,1.5708,0),seg=14);n=900;P=np.c_[np.full(n,.28),R.normal(0,.03,n),.04+R.normal(0,.015,n)];d=np.c_[R.uniform(.25,.38,n),P[:,1]*3+R.normal(0,.02,n),R.normal(0,.01,n)];b=np.array([0,.0025,0]);quads('e',np.stack([P-b,P+b,P+d+b,P+d-b],1),pal(R,n,['7a5a1e','b8923e','dcc07a']),leafmat(.1));aro(.30,0,.04,.035,.01,cuerda(),(0,1.5708,0))
def olla(R,ll=1):
    ir=hie();bpy.ops.mesh.primitive_cone_add(vertices=64,radius1=.17,radius2=.20,depth=.22,location=(0,0,.11),end_fill_type='NGON');bpy.context.object.data.materials.append(ir);aro(0,0,.22,.195,.016,ir);[aro(s*.225,0,.19,.035,.009,ir) for s in(-1,1)];cyl(.18,.004,M('s').base('8a4a1a',.2).m,(0,0,.223),seg=48)
    for i in range(22): a=R.uniform(0,6.28);q=.15*math.sqrt(R.random());ico(.022,3,colmat2(['c96a1a','6f8a32','d8c28a','7a3a1a'][i%4]),(q*math.cos(a),q*math.sin(a),.225),None,(1,.8,.5))
    cyl(.009,.34,wd(0,4,2),(.13,.10,.27),(.0,1.25,.65),seg=12)
def sarten(R): ir=hie();cyl(.15,.03,ir,(0,0,.015),seg=64);aro(0,0,.035,.15,.010,ir);cyl(.013,.24,ir,(.27,0,.035),(0,1.5708,0),seg=14);[(ico(1,4,colmat2('e6e0d0'),(x,y,.034),lambda v:1+.18*noise.noise(v*1.5+Vector((x*40,0,0))),(.055,.05,.006)),ico(.02,4,M('y').base('e0980f',.2).m,(x,y,.04),None,(1,1,.6))) for x,y in((-.05,.035),(.055,-.03))]
O={}
def d(n,f,g=()): O[n]=(f,g)
d('mesa_rectangular',lambda R:mesa_r(R));d('mesa_grande',lambda R:mesa_r(R,3.0,1.1,1));d('mesa_cuadrada',lambda R:mesa_r(R,.9,.9));d('mesa_redonda',lambda R:mesa_o(R));d('mesa_redonda_grande',lambda R:mesa_o(R,.9,1));d('mesita',lambda R:mesa_r(R,.5,.45,1))
d('silla',lambda R:silla_(R));d('silla_oscura',lambda R:silla_(R,1));d('taburete',lambda R:(mesa_o(R,.19)));d('banco_largo',lambda R:[tabla(R,1.7,.145,.05,(0,-.075+i*.15,.45),mats=[wd(0,1.4)]) for i in range(2)]);d('sillon_rojo',lambda R:sillon(R));d('sillon_verde',lambda R:sillon(R,'24402a'));d('banco_iglesia',banco_i)
d('plato_vacio',lambda R:plato(R));d('plato_metal',lambda R:plato(R,plata()))
d('plato_carne',lambda R:(plato(R,plata()),ico(1,5,colmat2('6e2f14'),(.01,.01,.035),lambda v:1+.12*noise.noise(v*2),(.075,.055,.028)),cyl(.012,.09,hueso(),(.09,.04,.035),(0,1.5708,.4),seg=12),[ico(.018,3,colmat2('d9b56a'),(-.05+i*.03,-.075+.01*(i%2),.03)) for i in range(4)]))
d('plato_pan_queso',lambda R:(plato(R,wd(0,3)),pan_(-.035,.03,.045,.05,.4),box('q',.075,.045,.035,(.05,-.045,.035),colmat2('e0b048'),(0,0,.5),.006),box('q',.05,.04,.03,(-.01,-.075,.03),colmat2('e8c266'),(0,0,-.3),.006)))
d('plato_pescado',lambda R:(plato(R,None,.17),ico(1,5,metal('7d8a90',.3,.4),(-.01,0,.035),lambda v:1-.25*max(0,v.x-.3),(.115,.04,.024)),[box('c',.055,.012,.008,(.125,s*.018,.035),metal('5d6a70',.4,.4),(0,0,s*.6),.003) for s in(-1,1)],ico(.007,3,colmat2('0a0a0a'),(-.09,.015,.052)),[cyl(.025,.006,colmat2('d9c22e'),(.02+i*.035,-.085+i*.012,.025),seg=24) for i in range(3)]))
d('pollo_asado',pollo);d('queso',queso);d('pan',lambda R:pan_(0,0,.07,.13));d('cesta_pan',lambda R:(cyl(.19,.08,cuerda(),(0,0,.04),r2=.22,seg=48),[aro(0,0,.03+i*.025,.19+i*.012,.016,cuerda()) for i in range(4)],[pan_(.09*math.cos(a),.09*math.sin(a),.12,.075,a+1) for a in(0,1.57,3.14,4.71)],pan_(0,0,.17,.075,.5)))
d('frutero',lambda R:(cuenco(R,wd(0,3),.17,None),cyl(.15,.004,wd(0,3),(0,0,.10),seg=40),fruta(R,.10,.12,20)));d('cuenco_sopa',lambda R:cuenco(R,wd(0,4),.09,'9a4a14',9));d('cuenco_vacio',lambda R:(cuenco(R,barro('9a6a42'),.10,None),cyl(.088,.004,barro('6a4428'),(0,0,.045),seg=40)))
d('jarra_cerveza',lambda R:(vaso(R,0,0,0,wd(2,3),'d9a440',.06,.15),[ico(.013,3,colmat2('efe6cf'),(.045*math.sqrt(R.random())*math.cos(a),.045*math.sqrt(R.random())*math.sin(a),.153)) for a in np.linspace(0,6.2,34)]));d('vaso_madera',lambda R:vaso(R,0,0,0,wd(2,3),'4a1014',.042,.10,0));d('copa_oro',lambda R:(cyl(.035,.01,oro(),(0,0,.005),seg=32),vaso(R,0,0,.04,oro(),'5a0a18',.045,.09,0)))
d('jarra_barro',lambda R:(ico(1,5,barro(),(0,0,.11),None,(.10,.10,.12)),cyl(.05,.04,barro(),(0,0,.235),seg=40),aro(0,0,.255,.052,.014,barro()),cyl(.044,.004,colmat2('1a0c06'),(0,0,.257),seg=32),rope([(.05,0,.22),(.13,0,.22),(.11,0,.12)],.013,barro())))
d('botella_vino',botella);d('cubiertos',cubiertos);d('olla_guiso',olla);d('sarten_huevos',sarten);d('tabla_cortar',lambda R:(box('t',.36,.24,.025,(0,0,.013),wd(0,2,2),(0,0,0),.012),[cyl(.022,.01,colmat2('d0641a'),(-.10+i*.028,.05+.006*(i%2),.031),(0,.3,0),seg=20) for i in range(5)],box('c',.17,.045,.004,(.02,-.045,.03),plata(),(0,0,.15),.002),cyl(.011,.1,wd(0,4),(-.11,-.066,.035),(0,1.5708,.15),seg=12)))
d('vela',lambda R:(plato(R,oro(),.06),vela(R,0,0,.01,.09,.022)),[(0,0,.55,'ffa040',.4)]);d('candelabro',candel,[(0,0,.9,'ffa040',.45)])
d('libro_rojo',lambda R:libro(R));d('libro_azul',lambda R:libro(R,c='182a4a'));d('libro_abierto',abierto);d('libros_apilados',lambda R:[libro(R,R.normal(0,.012),R.normal(0,.012),i*.046,c,R.normal(0,.35)) for i,c in enumerate(('24402a','5a3d18','182a4a','5a1712'))]);d('pergamino',lambda R:pergamino(R));d('mapa',lambda R:pergamino(R,1));d('tintero_pluma',lambda R:(cyl(.03,.045,colmat2('1a1c22'),(0,0,.022),seg=6,smooth=False),cyl(.018,.004,M('t').base('050509',.05).m,(0,0,.047),seg=20),inst2(R)));d('bolsa_monedas',lambda R:(saco(0,0,.05,.075,2,'6a4526'),[cyl(.016,.005,moneda(),(.12+R.normal(0,.035),-.05+R.normal(0,.03),.004+i*.0012),(R.normal(0,.2),R.normal(0,.2),0),seg=20) for i in range(24)]))
d('cama_individual',lambda R:cama_(R,.95,'26402f','8a7a48',5));d('cama_doble',lambda R:cama_(R,1.6,'4a1416','a8842f',7,1));d('cama_pobre',lambda R:cama_(R,.9,'5d5040','463b2e',9));d('mesita_noche',lambda R:mueble(R,.5,.42,.55,0,1));d('armario',lambda R:mueble(R,1.3,.6,1.0,1,2));d('comoda',lambda R:mueble(R,1.1,.5,.7,0,3))
d('baul',lambda R:cofre_base(R));d('estante_vacio',lambda R:estante_(R,1.5,.36,''));d('estante_libros',lambda R:estante_(R,1.5,.36,'libros'));d('estante_pociones',lambda R:estante_(R,1.5,.32,'frascos'));d('estante_comida',lambda R:estante_(R,1.5,.32,'comida'))
d('alfombra_redonda',alf_r);d('barra_recta',lambda R:barra(R,2.6));d('barra_esquina',lambda R:barra(R,2.6,1));d('barril',lambda R:barril(0,0,0,1.9));d('caja',lambda R:caja(0,0,0,1.7));d('saco_harina',lambda R:saco(0,0,.2,.27,1,'cdbf9c'))
d('chimenea_encendida',chimenea_,[(0,-.05,1.9,'ff8a30',.45)]);d('cocina_piedra',cocina_);d('tina_bano',tina);d('cubo_agua',cubo);d('planta_maceta',lambda R:planta(R));d('planta_flores',lambda R:planta(R,fl='b03a5a'));d('jarron',lambda R:(ico(1,5,barro('2f5a6a'),(0,0,.16),None,(.13,.13,.17)),cyl(.06,.05,barro('2f5a6a'),(0,0,.335),seg=40),aro(0,0,.36,.062,.016,barro('2f5a6a')),cyl(.054,.004,colmat2('0c1214'),(0,0,.363),seg=32),aro(0,0,.24,.115,.006,oro())))
d('escoba',escoba);d('escalera_madera',escalera_m);d('puerta',puerta_s);d('escritorio',lambda R:mueble(R,1.4,.7,.75,1,3));d('atril',lambda R:(cyl(.2,.04,wd(0,2,1),(0,0,.02),seg=40),cyl(.03,1,wd(2,2,1),(0,0,.5),seg=20),grupo(lambda:(box('a',.5,.36,.03,(0,0,0),wd(0,2,1)),grupo(lambda:abierto(R),(0,0,.02))),(0,0,1.05))))
d('pesebre',pesebre);d('muela_molino',muela);d('telar',telar);d('mesa_trabajo',trabajo);d('altar_iglesia',lambda R:(losa(R,1.8,.8,.9,(0,0,.45),pr('7d766a','a49c8d','c4bcac'),0,.02),tela(-.95,.95,-.28,.28,lambda X,Y:.915-.3*(np.abs(X)/.95)**30,lambda X,Y:np.where((np.abs(np.abs(Y)-.23)<.015)[...,None],c_('b08a34'),c_('cfc8b6')),3,amp=.004),box('x',.045,.36,.03,(0,0,.94),oro(),(0,0,0),.006),box('x',.22,.045,.03,(0,.06,.94),oro(),(0,0,0),.006),vela(R,-.65,0,.92,.12),vela(R,.65,0,.92,.12)),[(-.65,0,.6,'ffa040',.35),(.65,0,.6,'ffa040',.35)])
def inst2(R):
    n=90;t=np.linspace(0,1,n);x=.02+.2*t;y=.02+.12*t+.03*np.sin(t*3);rope([(a,b,.05) for a,b in zip(x[::9],y[::9])],.0025,colmat2('c9c2b0'));k=1400;u=R.uniform(.35,1,k);s=R.choice([-1,1],k);P=np.c_[.02+.2*u,.02+.12*u+.03*np.sin(u*3),np.full(k,.05)];d_=np.c_[.028-.012*s*.5+0*u,s*.024*np.sin(np.pi*((u-.35)/.65)**.6+.15),0*u];b=np.array([.0016,.001,0]);P[:,2]+=np.linspace(0,.01,k);d_[:,2]=.004;quads('pl',np.stack([P-b,P+b,P+d_+b,P+d_-b],1),pal(R,k,['a9a596','e9e4d6'],.08),leafmat(.2))
def alf(h,L,W):
    import cas
    cas.fit=lambda *a,**k:0;cas.alfombra('x',h,L,W)
d('alfombra_roja',lambda R:alf('5a0f12',3.0,1.1));d('alfombra_azul',lambda R:alf('152a50',2.4,1.6));d('alfombra_verde',lambda R:alf('1f3a22',2.0,1.4))
if __name__=='__main__':
    for i,k in enumerate(sys.argv[1:] or O):
        t=time.time();f,g=O[k]
        try: reset(48);f(np.random.default_rng(i+11));F('objeto_'+k,g)
        except Exception: import traceback;traceback.print_exc()
        print('##',k,round(time.time()-t),flush=True)
