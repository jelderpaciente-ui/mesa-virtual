# Naves espaciales: cada una con su silueta, su pintura y su plano. S=hojas
from nave import *
from scipy.ndimage import zoom
def pul(*P): return Polygon(P).buffer(0)
def franja(x0,x1,y0=-9,y1=9): return rect(x0,y0,x1,y1)
def fl(f): return lambda:f
# ---------------- exploradora ----------------
def exploradora():
    C=suave(esp([(5.5,0),(5.35,.75),(4.6,1.55),(3.2,2.05),(1.5,2.25),(.2,3.5),(-2.2,3.95),(-3.1,3.5),(-3.25,2.1),(-4.2,1.85),(-4.4,0)]),.14)
    pu=esp([(4.95,0),(4.8,.62),(4.15,1.25),(2.95,1.62),(2.95,0)]);A=[(pu,'hexa'),(rect(-.15,-1.7,2.65,1.7),'claro'),(rect(-2.55,-.8,-.45,.8),'placa'),(rect(-2.55,1.1,-.55,3.35),'claro'),(rect(-2.55,-3.35,-.55,-1.1),'claro'),(rect(-3.95,-1.45,-2.85,1.45),'reja')]
    D=[rect(2.6,-.5,3.0,.5),rect(-.5,-.5,-.1,.5),rect(-2.05,.75,-1.05,1.15),rect(-2.05,-1.15,-1.05,-.75),rect(-2.9,-.5,-2.5,.5)];F=[rect(.75,1.65,1.75,2.9)]
    W,H=14,9.2;zon=[(franja(-1.9,-1.45),'b4541e'),(franja(-1.38,-1.30),'b4541e'),(C.difference(C.buffer(-.34)).intersection(franja(1.6,6)),'2f4650')]
    def ex(R,z):
        ext(pu.buffer(.30).difference(pu.buffer(.10)).intersection(franja(3.2,6)),z,z+.10,MET('2a2d31'),.03)
        disco(-1.2,2.0*0-3.62+.0,z+.05,.42) if 0 else disco(1.0,-2.05,z,.36);antena(-2.9,3.2,z,1.2);antena(-2.9,-3.2,z,1.)
        for s in(-1,1): tripas(R,rect(-3.2,min(s*1.7,s*3.0),-2.75,max(s*1.7,s*3.0)),z,12);balizas([(.1,s*3.42)],z+.04,'ff3a20' if s>0 else '30ff60');box('al',1.7,.10,.12,(-1.3,s*3.72,z),MET('3a3e43'),(0,0,-s*.12),.02)
        balizas([(5.2,.35),(5.2,-.35)],z+.02,'fff0c8',.05)
    return nave('astro_exploradora',.0,C,A,D,F,lambda:casco_tex('exp',W,H,120,11,'b9bab3','7d8486','8f3f16',zon),lambda:piso_tex('expP',W,H,120,3,A+[(unary_union(D),'oscuro'),(unary_union(F),'carga')]),1.,extra=ex,led='8fdcff',mot=[(-4.25,1.15,.55,.46),(-4.25,-1.15,.55,.46),(-3.1,2.75,.5,.52,1.1),(-3.1,-2.75,.5,.52,1.1)])

PIS=lambda n,W,H,A,D,F,sd=3,ppu=110:(lambda:piso_tex(n,W,H,ppu,sd,A+([(unary_union(D),'oscuro')] if D else [])+([(unary_union(F),'carga')] if F else [])))
def esp2(g): return unary_union([g,affinity.scale(g,1,-1,origin=(0,0))])
def misil(x,y,z,g=0,c='8f2f1c'): grupo_r(lambda:(cyl(.075,1.1,MET('b9bab3',.45),(0,0,0),(0,PI/2,0),seg=20),cyl(.075,.26,MET(c,.5),(.68,0,0),(0,PI/2,0),r2=.012,seg=20),[box('a',.26,.22,.012,(-.42,0,0),MET('3a3e43'),(q,0,0),.004) for q in(0,PI/2)]),(x,y,z),(0,0,g))
def canon_l(x,y,z,L=1.6,s=1.): grupo_r(lambda:(cyl(.10,L*.45,MET('3a3e43'),(0,0,0),(0,PI/2,0),seg=22),cyl(.05,L,MET('24272b',.3),(L*.5,0,0),(0,PI/2,0),r2=.042,seg=20),[aro(L*q,0,0,.062,.014,MET('6a6f73'),(0,PI/2,0)) for q in(.45,.6,.75,.98)],box('m',L*.4,.16,.10,(-.05,0,-.08),MET('565b60'),(0,0,0),.02)),(x,y,z),(0,0,0)).__setattr__('scale',(s,)*3)
# ---------------- interceptor ----------------
def interceptor():
    C=suave(esp([(3.7,0),(3.55,.14),(2.2,.36),(1.0,.62),(.25,.98),(-.35,2.35),(.55,2.95),(.75,3.10),(.62,3.28),(-1.7,3.30),(-2.05,3.0),(-1.75,1.15),(-2.35,.98),(-2.45,0)]),.04);ca=esp([(1.55,0),(1.35,.30),(.55,.46),(-.45,.50),(-.55,0)]);A=[(ca,'oscuro')];W,H=9,8;al=C.difference(rect(-9,-1.05,9,1.05))
    zon=[(al.intersection(affinity.rotate(rect(-9,2.0,9,2.45),0)),'23303e'),(al.intersection(rect(-9,-2.45,9,-2.0)),'23303e'),(esp([(3.7,0),(3.5,.4),(2.5,.5),(2.2,0)]),'a8481f'),(C.intersection(rect(-9,2.95,9,9)),'a8481f'),(C.intersection(rect(-9,-9,9,-2.95)),'a8481f')]
    def ex(R,z):
        lo=esp([(1.75,0),(1.5,.44),(.6,.66),(-.55,.70),(-1.9,.42),(-2.0,0)]).difference(ca.buffer(.05));ext(lo,z,z+.22,mt('txint',None),.09,4);n=70;u,v=np.meshgrid(np.linspace(-.02,1,n),np.linspace(-1,1,n));w=np.interp(1.62-u*1.15,[.45,1.35,1.62],[.50,.34,.02]);grid(1.62-u*1.15,v*w,z+.20+.28*np.sqrt((1-v**2).clip(0,1))*np.sin((u.clip(0,1)*.62+.12)*PI),np.ones((*u.shape,3)),VID('0f2c38',.42));soga([(.47,q*.52,z+.24+.27*math.sqrt(max(0,1-q*q))) for q in np.linspace(-1,1,20)],.026,MET('2a2d31'),suave=0)
        for s in(-1,1): canon_l(.15,s*3.16,z+.10,1.9,.9);canon_l(1.2,s*.72,z-.12,1.2,.6);misil(-.7,s*1.55,z+.10);misil(-.95,s*1.95,z+.10);tripas(R,rect(-1.6,min(s*.6,s*1.05),-.3,max(s*.6,s*1.05)),z,9,sim=0);box('t',1.5,.05,.55,(-1.75,s*.82,z+.25),mt('txint',None),(s*.35,0,0),.02);balizas([(-1.75,s*3.05)],z+.03,'ff3a20' if s>0 else '30ff60',.04)
    return nave('astro_interceptor',.6,C,A,(),(),lambda:casco_tex('int',W,H,150,21,'a9aeb0','6f777d','a8481f',zon,mn=.42),PIS('intP',W,H,A,(),(),ppu=150),.62,extra=ex,led=None,mot=[(-2.1,.55,.42,.40,.95),(-2.1,-.55,.42,.40,.95)],chapas=.35)
# ---------------- carguero ----------------
def carguero():
    cu=rect(-8.3,-4.3,5.0,4.3).difference(unary_union([pul((5.1,-4.4),(5.1,-2.9),(3.6,-4.4)),pul((5.1,4.4),(5.1,4.0),(4.7,4.4)),pul((-8.4,-4.4),(-8.4,-3.5),(-7.5,-4.4)),pul((-8.4,4.4),(-8.4,3.5),(-7.5,4.4))]));cab=pul((4.6,.85),(6.0,.95),(8.6,1.25),(9.7,1.95),(9.9,2.75),(9.6,3.6),(8.6,4.25),(6.0,4.5),(4.6,4.3));C=unary_union([cu,cab,rect(-9.4,-3.3,-8.0,3.3)]).buffer(0)
    A=[(rect(-5.6,-3.55,4.0,1.35),'carga'),(rect(-5.6,1.95,4.0,3.55),'placa'),(pul((6.1,1.55),(8.4,1.75),(9.15,2.3),(9.25,2.8),(9.05,3.35),(8.4,3.75),(6.1,3.95)),'hexa'),(rect(-8.0,-3.0,-6.2,3.0),'reja')];D=[rect(-1.6,1.2,.4,2.1),rect(-6.4,-2.2,-5.4,-1.0),rect(-6.4,2.1,-5.4,3.0),rect(3.9,2.3,6.3,3.3)];F=[rect(-2.6,-4.9,1.0,-3.4)];W,H=24,12
    zon=[(franja(-6.05,-5.7),'9a7420'),(franja(4.15,4.5),'9a7420'),(cab.buffer(0),'9a7420'),(rect(-6,-4.4,4.5,-3.95),'5a5e60')]
    def ex(R,z):
        tripas(R,rect(-9.3,-3.1,-8.2,3.1),z,34,alto=.34);tripas(R,rect(-5.5,3.72,3.9,4.2),z,40,alto=.12);tripas(R,rect(4.2,-2.6,4.9,.7),z,16);disco(4.55,-1.2*0+1.0*0-.95,z+.25,.55);antena(7.0,4.2,z,1.4)
        for x in(-4.6,-2.9,2.0,3.4): box('co',.34,1.1,.34,(x,-4.35,z*.62),MET('3a3e43'),(0,0,0),.04);box('cr',.12,.16,.9,(x,4.42,z*.6),MET('565b60'),(0,0,0),.03)
        for i,(x,c) in enumerate(((-6.95,'7a3218'),(-4.6+0,'2f4a5c'))): pass
        for s in(-1,1): tubo([(-8.2,s*3.75,z+.10),(-6.6,s*3.75,z+.10),(-6.4,s*3.98,z+.10),(-2.5,s*3.98,z+.10)] if s<0 else [(-8.2,3.85,z+.10),(-5.9,3.85,z+.10)],.07,MET('6a4a2a',.5))
        ext(pul((8.45,1.55),(9.35,2.15),(9.5,2.8),(9.25,3.5),(8.45,4.0),(8.6,3.9),(9.12,3.4),(9.33,2.8),(9.2,2.25),(8.6,1.72)),z,z+.10,MET('2a2d31'),.03);balizas([(9.75,2.4),(9.75,3.1)],z,'fff0c8',.07);balizas([(-2.75,-4.15),(1.15,-4.15)],z+.04,'ffa020',.05)
    return nave('astro_carguero',1.0,C,A,D,F,lambda:casco_tex('car',W,H,110,31,'8d8f8a','5f6468','2a2a28',zon,mn=.62,sim=0,sucio_=.85,oxi=.55),PIS('carP',W,H,A,D,F),1.25,extra=ex,led='ffd28a',mot=[(-9.2,y,.62,.78,1.3) for y in(-2.55,-.85,.85,2.55)],marco='3a3a38')
# ---------------- fragata ----------------
def fragata():
    C=suave(esp([(13.8,0),(13.4,.42),(9.2,1.35),(6.9,2.15),(5.9,3.25),(1.4,3.75),(-1.2,4.85),(-7.4,5.05),(-9.3,4.2),(-9.5,2.75),(-11.3,2.5),(-11.6,0)]),.05).difference(esp2(pul((-3.2,5.2),(-3.0,4.55),(-5.4,4.6),(-5.6,5.2))));A=[(esp([(8.7,0),(8.4,.72),(7.2,1.15),(5.5,1.45),(5.5,0)]),'hexa'),(rect(-6.1,-.72,4.9,.72),'placa'),(rect(1.15,1.2,4.75,2.95),'oscuro'),(rect(1.15,-2.95,4.75,-1.2),'claro'),(rect(-2.3,1.2,.65,3.35),'claro'),(rect(-6.1,1.2,-2.8,4.1),'claro'),(rect(-6.1,-4.1,-.2,-1.2),'carga'),(rect(-8.9,-2.4,-6.7,2.4),'reja')]
    D=[rect(4.7,-.5,5.7,.5),rect(2.4,.6,3.4,1.4),rect(2.4,-1.4,3.4,-.6),rect(-1.3,.6,-.3,1.4),rect(-5.0,.6,-4.0,1.4),rect(-4.2,-1.4,-2.2,-.6),rect(-6.9,-.5,-5.9,.5)];F=[rect(-2.75,-5.3,-.75,-3.9)];W,H=30,12
    zon=[(esp([(-1.4,3.2),(-1.4,6),(-1.9,6),(-1.9,3.2)]) if 0 else esp2(rect(-7.6,4.35,-1.2,6)),'5e1f18'),(esp([(13.8,0),(13.4,.5),(11.6,1.0),(11.3,0)]),'5e1f18'),(franja(5.0,5.35),'5e1f18')]
    def ex(R,z):
        ext(esp([(12.6,0),(12.3,.22),(9.4,.80),(9.1,0)]),z,z+.16,mt('txfra',None),.05);torreta(10.5,0,z+.14,0,.95);[torreta(-8.0,s*3.55,z,s*.35,1.05,'3a2c2a') for s in(-1,1)];[torreta(5.4,s*2.35,z,s*.25,.72) for s in(-1,1)]
        for s in(-1,1):
            canon_l(1.5,s*3.45,z+.12,2.4,.9);tripas(R,rect(-9.2,min(s*2.55,s*3.05),-6.4,max(s*2.55,s*3.05)),z,18);tripas(R,rect(-11.2,min(s*.9,s*2.3),-9.3,max(s*.9,s*2.3)),z,26,alto=.3);balizas([(-6.6,s*4.75),(1.2,s*3.6)],z+.05,'ff3a20',.045);ext(pul((-6.4,s*4.35),(-3.2 if s>0 else -3.2,s*4.35),(-3.4,s*4.52),(-6.2,s*4.52)),z,z+.14,mt('txfra',None),.03)
            for i in range(5): misil(-.9+.0*i,s*0+(0),-9) if 0 else box('ti',.30,.22,.03,(7.0-.42*i,s*(1.72+.13*i),z+.02),NEG(),(0,0,-s*.30),.02)
        tripas(R,rect(-11.2,-.8,-9.3,.8),z,14,alto=.3);disco(-7.7,-4.35*0,z,.01) if 0 else antena(-1.7,4.1,z,1.3)
    return nave('astro_fragata',.9,C,A,D,F,lambda:casco_tex('fra',W,H,104,41,'474e56','2f353c','8f8a7a',zon,mn=.58,sucio_=.6,oxi=.15,met=.5),PIS('fraP',W,H,A,D,F),1.3,extra=ex,led='ff6a4a',mot=[(-11.3,0,.65,.95,1.5),(-11.1,1.75,.62,.62,1.2),(-11.1,-1.75,.62,.62,1.2),(-9.2,3.5,.62,.55,1.1),(-9.2,-3.5,.62,.55,1.1)],marco='23262a')
# ---------------- platillo ----------------
def platillo():
    P=lambda r,n=96:Point(0,0).buffer(r,quad_segs=n//4);C=P(6.1);an=P(4.95).difference(P(3.55));A=[(P(2.35),'hexa'),(an,'claro')];D=[affinity.rotate(rect(2.2,-.55,3.7,.55),a,origin=(0,0)) for a in(45,165,285)];F=[rect(4.8,-.85,6.5,.85)];W=H=14
    def tx():
        m,pa=casco_tex('pla',W,H,120,51,'9aa0a2','868c8f','40605a',[(P(5.75).difference(P(5.62)),'2f4a44')],mn=1.6,sucio_=.45,oxi=.05,met=.85);return m,pa
    def tx2():
        L=Lienzo(W,H,120,51);y,x=np.mgrid[0:L.h,0:L.w].astype(np.float32);x=x/120-W/2;y=H/2-y/120;r=np.hypot(x,y);a=np.arctan2(y,x);L.C[:]=c_('8b9194');L.M[:]=.9;n1,n2=nz(r.shape,60,3),nz(r.shape,(2,2),4);k=24;se=np.floor((a/TA+.5)*k);t=(np.sin(se*12.9+np.floor(r/.62)*7.7)*43758.5)%1;L.C*=(.88+.2*t)[...,None];li=np.maximum((np.abs(((a/TA+.5)*k+.5)%1-.5)*TA/k*r<.012),np.abs((r/.62+.5)%1-.5)*.62<.012).astype(np.float32);L.Z-=li*1.3;L.C*=(1-.6*li)[...,None];br=nz(r.shape,1,5);L.C*=(1-.10*n1.clip(0,3)-.03*n2)[...,None];gl=(np.abs(r-5.68)<.05)|((np.abs(r-3.0)<.035));L.C=np.where(gl[...,None],c_('66ffb0'),L.C);L.M[gl]=0;return tex('pla',L,.26,.45,gl.astype(np.float32)*1.6),[]
    def ex(R,z):
        n=200;T,Q=np.meshgrid(np.linspace(0,1,30),np.linspace(0,TA,n),indexing='ij');r=5.95+.42*T;rr=grid(r*np.cos(Q),r*np.sin(Q),z*(.98-.62*T**1.6),np.ones((*T.shape,3)),MET('7d8386',.25),~((np.abs(np.arctan2(np.sin(Q),np.cos(Q)))<.15)))
        for i in range(32):
            a=(i+.5)*TA/32
            if abs(math.atan2(math.sin(a),math.cos(a)))>.2: ico(.10,4,LUZ('5affa0',5),(6.12*math.cos(a),6.12*math.sin(a),z*.80),None,(1,1,.6))
        for a in np.arange(3)*TA/3+math.radians(105): x,y=2.95*math.cos(a),2.95*math.sin(a);cyl(.40,.16,MET('565b60',.3),(x,y,z+.06),r2=.30,seg=40);ico(.22,5,LUZ('5affa0',3),(x,y,z+.14),None,(1,1,.6))
        for a in np.arange(6)*TA/6+.52: grupo_r(lambda:tripas(R,rect(-.55,-.16,.55,.16),0,8,alto=.08),(5.3*math.cos(a),5.3*math.sin(a),z),(0,0,a+PI/2))
    return nave('astro_platillo',.0,C,A,D,F,tx2,PIS('plaP',W,H,A,D,F),.9,extra=ex,led='7affc0',mot=[],filo_=(),marco='4a5053',chapas=0)
# ---------------- chatarrera ----------------
def chatarrera():
    g1=pul((-5.2,-2.6),(-4.6,-3.1),(1.2,-3.0),(1.9,-2.4),(2.3,2.0),(1.6,2.7),(-4.0,2.9),(-5.2,2.2));g2=pul((1.4,-1.9),(5.2,-1.6),(6.5,-.9),(6.9,.1),(6.3,1.1),(5.0,1.7),(1.4,1.8));g3=pul((-4.4,2.6),(-4.1,4.9),(-.9,5.0),(-.3,4.3),(-.2,2.5));g4=pul((-6.4,-1.6),(-5.0,-1.8),(-5.0,1.6),(-6.4,1.2));g5=pul((-3.4,-3.0),(-3.7,-4.2),(-1.2,-4.4),(-.8,-3.0));C=unary_union([g1,g2,g3,g4,g5]).buffer(0)
    A=[(rect(-4.4,-2.3,1.2,2.1),'placa'),(pul((2.4,-1.2),(5.1,-1.0),(6.0,-.45),(6.2,.1),(5.9,.65),(5.0,1.15),(2.4,1.2)),'oscuro'),(rect(-3.6,3.0,-1.0,4.4),'reja')];D=[rect(1.0,-.55,2.6,.55),rect(-2.9,1.9,-1.7,3.2)];F=[rect(-2.8,-4.8,-1.6,-2.1)];W,H=17,12
    zon=[(g2,'3e5a4c'),(g3,'7a5520'),(g5,'4a3b52'),(pul((-1.5,-3.2),(.5,-3.2),(.3,3),(-1.2,3)).difference(rect(-9,-2.3,9,2.1)),'6e2c1c')]
    def ex(R,z):
        ch=['5a3a22','4c5a5e','7a6a3a','44302a','66757a']
        for i in range(34):
            x,y=R.uniform(-5.4,6.2),R.uniform(-4.2,4.8);u,v=R.uniform(.3,.9),R.uniform(.25,.6);g=affinity.rotate(rect(x-u/2,y-v/2,x+u/2,y+v/2),R.normal(0,14))
            lib=C.buffer(-.05).difference(unary_union([a for a,_ in A]+D+F).buffer(.14))
            if lib.contains(g): m=HIERRO(ch[i%5],.85,.6,'pch%d'%(i%5));ext(g,z,z+R.uniform(.02,.06),m,.012);q=np.array(g.exterior.coords)[:4]*.86+np.array([x,y])*.14;[ico(.022,2,HIERRO(),(a,b,z+.055)) for a,b in q]
        tripas(R,g4.buffer(-.1),z,26,('5a3a22','3a3e43','6a5a3a'),.4);tripas(R,rect(-4.2,-2.95,-3.0,-2.45),z,8)
        # brazo de grua, bidones y cables
        def br(): cyl(.38,.20,MET('8a6a20',.5),(0,0,.1),seg=30);box('b1',2.3,.24,.18,(1.05,0,.38),HIERRO('8a6a20',.5,.55,'gr'),(0,0,0),.03);box('b2',1.5,.18,.16,(2.65,.45,.42),HIERRO('8a6a20',.5,.55,'gr'),(0,0,.65),.03);cyl(.15,.26,IRO(),(2.1,0,.42),seg=24);[soga([(3.25,.88,.42),(3.5,.88+s*.16,.36),(3.7,.95+s*.10,.3),(3.8,1.0+s*.02,.25)],.045,IRO(),lados=8) for s in(-1,1)]
        grupo_r(br,(-4.4,-2.7*0+2.5*0-2.65,z),(0,0,-1.9));tubo([(-3.9,2.45,z+.08),(-1.0,2.45,z+.09),(-.4,2.62,z+.1),(1.45,2.42,z+.08),(1.75,1.2,z+.09),(1.6,.8,z+.07)],.045,CABO(('1a1412','6a2418','8a3a26')));tubo([(-4.6,2.4,z+.08),(-4.65,1.0,z+.10),(-4.75,-.6,z+.08),(-4.7,-2.2,z+.08)],.06,MET('2a2c30'));antena(5.0,1.5,z,1.);disco(1.75,2.05,z+.1,.34);balizas([(6.75,.35),(6.7,-.35)],z,'ffdca0',.06)
        cyl(.26,1.2,HIERRO('7a3218',.7,.55,'tq'),(-.3,2.45*0+2.42,z+.24),(0,PI/2,0),seg=30) if 0 else [cyl(.24,1.1,HIERRO(c_h,.7,.55,'tq'+c_h),(-5.65,q,z+.26),(0,PI/2,0),seg=30) for q,c_h in()]
    return nave('astro_chatarrera',.6,C,A,D,F,lambda:casco_tex('cha',W,H,120,61,'6e6a60','4c4a44','c0b090',zon,mn=.5,sim=0,sucio_=1.0,oxi=1.0,met=.45),PIS('chaP',W,H,A,D,F),1.05,extra=ex,led='ffb060',mot=[(-6.1,-.3,.6,.95,1.4),(-4.1,3.9,.55,.42,1.0),(-3.45,-3.65,.55,.36,.9)],filo_=('33291f',),chapas=.42,marco='3a2f26')
# ---------------- capsula ----------------
def capsula():
    C=suave(esp([(2.0,0),(1.85,.65),(1.2,1.2),(.2,1.42),(-1.1,1.35),(-1.6,.95),(-1.7,0)]),.2);A=[(esp([(1.35,0),(1.2,.5),(.7,.82),(-.95,.82),(-.95,0)]),'claro')];F=[rect(-.45,.7,.55,1.75)];W,H=6,5
    def ex(R,z):
        for s in(-1,1): tripas(R,rect(-1.45,min(s*.5,s*1.0),-1.02,max(s*.5,s*1.0)),z,6);cyl(.11,.6,MET('b04a20',.5),(-.2,-1.22,z+.06),(0,PI/2,0),seg=20) if s<0 else 0;balizas([(1.55,s*.62)],z,'ffa020',.05)
    return nave('astro_capsula',.3,C,A,(),F,lambda:casco_tex('cap',W,H,170,71,'b04a20','c2bfb6','f0e8d8',[(franja(-.75,-.45),'c2bfb6'),(franja(.95,1.1),'c2bfb6')],mn=.42),PIS('capP',W,H,A,(),F,ppu=170),.8,extra=ex,led='ffe0b0',mot=[(-1.55,0,.42,.42,.7)],chapas=.2)
# ---------------- nave viva ----------------
def viva():
    """casco de placas de quitina que se enciman, camaras blandas y venas con luz"""
    from scipy.ndimage import distance_transform_edt as edt
    def f(R):
        bpy.context.scene.collection.objects.link(bpy.data.objects.new('REF',None));E=lambda x,y,a,b,g=0:affinity.rotate(affinity.scale(Point(0,0).buffer(1,quad_segs=24),a,b),g,origin=(0,0)).__class__(affinity.translate(affinity.rotate(affinity.scale(Point(0,0).buffer(1,quad_segs=24),a,b),g),x,y))
        cu=unary_union([E(.8,0,5.2,2.7),E(-3.0,0,3.6,2.9),E(4.9,0,2.6,1.35),E(-4.2,2.3,3.0,1.0,-18),E(-4.2,-2.3,3.0,1.0,18),E(6.7,.75,1.5,.42,-14),E(6.7,-.75,1.5,.42,14),E(1.2,2.5,2.6,.9,12),E(1.2,-2.5,2.6,.9,-12),E(-.4,3.3,1.9,.55,24),E(-.4,-3.3,1.9,.55,-24)]);C=suave(cu,.18)
        sa=[(E(3.5,0,1.9,1.15),'carne'),(E(-.2,0,2.1,1.65),'carne'),(E(-3.7,0,1.5,1.55),'carne'),(E(-3.6,2.35*0+0,.1,.1),'carne')][:3];D=[suave(rect(1.2,-.55,2.6,.55),.1),suave(rect(-2.8,-.5,-1.7,.5),.1)];F=[suave(rect(-.75,1.3,.35,4.2),.1)];de=unary_union([a for a,_ in sa]+D+F);de=suave(de,.12)
        W,H,pp=17.,10.,78;L=Lienzo(W,H,pp,81);mk=L.pol(C)>.5;mi=L.pol(de)>.5;d=edt(mk)/pp;di=edt(mi)/pp;do=edt(~mi)/pp;y,x=np.mgrid[0:L.h,0:L.w].astype(np.float32);x=x/pp-W/2;y=H/2-y/pp
        n1,n2,n3=nz(x.shape,34,1),nz(x.shape,9,2),nz(x.shape,2,3);u=x-.32*np.abs(y)**1.25+.08*n1;pl=(u/.92)%1;lomo=np.minimum(1,d/1.15)**.55;ce=np.exp(-(y/.10)**2)*np.clip((x+7)/2,0,1);Z=1.15*lomo*(1-.0*x)+.20*(pl**1.6)*np.minimum(1,d*2.2)*(1-.0)+.02*n2+.007*n3+.13*ce*(.5+.5*np.sin(u*TA/.46));estr=.012*np.sin(y*46+n2*1.4)*np.minimum(1,d*3);Z+=estr
        lab=np.exp(-(do/.17)**2)*(~mi);Z=Z*(1-.35*lab)+.95*.35*lab+.10*np.exp(-((do-.10)/.07)**2)*(~mi);pr=.16+.035*nz(x.shape,20,7)+.008*nz(x.shape,6,8);bw=np.clip(di/.24,0,1);bw=bw*bw*(3-2*bw);Z=np.where(mi,.95*(1-bw)+pr*bw,Z)
        t=(.42+.30*pl+.10*n1+.07*n2+.05*np.sin(y*46+n2*1.4)).clip(0,1);C1=lerp(c_('0c1418'),c_('2f4a4c'),t);iri=(.5+.5*np.sin(x*.9+np.abs(y)*1.4+n1*.8))[...,None];C1=C1*(1-.55*iri)+lerp(c_('1a0f22'),c_('5a3358'),t)*.55*iri;C1=C1*(1-.72*np.exp(-(pl/.07)**2))[...,None]+(lerp(c_('5c6a58'),c_('a8ac8c'),(.5+.2*n2).clip(0,1))*(np.exp(-((pl-.97)/.05)**2)*.42)[...,None]);C2=lerp(c_('1c1216'),c_('5e4442'),(.46+.13*nz(x.shape,20,9)+.07*nz(x.shape,7,10)+.04*n3).clip(0,1));ve=np.abs(nz(x.shape,15,11));C2=C2*(1-.45*np.exp(-(ve/.12)**2))[...,None];la=lerp(c_('3a1e28'),c_('7e5250'),(.5+.2*n2).clip(0,1));C=np.where(mi[...,None],C2*bw[...,None]+la*(1-bw[...,None]),C1);C=C*(1-lab[...,None]*.75)+la*lab[...,None]*.75
        mt_=mt('bio',lambda:(lambda m:(m.base(m.mix(1.,m.n('ShaderNodeVertexColor',layer_name='col').outputs[0],ao(m,.22,.7),'MULTIPLY'),.34),setattr(m.p.inputs['Coat Weight'],'default_value',.45),setattr(m.p.inputs['Coat Roughness'],'default_value',.22),m.bump(m.noise(m.coord(),16,8,.7),.25,.02),m.m)[4])(M('bio')));grid(x,y,Z,C.clip(0,1),mt_,mk&(di<.22));grid(x,y,Z,C.clip(0,1),mt('bio2',lambda:(lambda m:(m.base(m.mix(1.,m.n('ShaderNodeVertexColor',layer_name='col').outputs[0],ao(m,.22,.6),'MULTIPLY'),.62),m.bump(m.noise(m.coord(),12,8,.7),.3,.02),m.m)[2])(M('bio2'))),di>=.20)
        # venas y organos con luz, espinas y antenas
        g=lambda px,py:float(Z[int(np.clip((H/2-py)*pp,0,L.h-1)),int(np.clip((px+W/2)*pp,0,L.w-1))]);lu=LUZ('38d8c8',2.2)
        for s in(-1,1):
            for P in ([(5.6,.5),(4.6,1.15),(3.2,1.75),(1.8,2.15),(.2,2.3),(-1.6,2.25),(-3.2,2.35),(-4.8,2.75),(-6.2,3.05)],[(-1.2,2.4),(-.8,3.0),(.2,3.4),(.9,3.7)],[(2.4,2.0),(3.0,2.7),(3.4,3.0)]):
                q=soga([(a,s*b,g(a,s*b)+.015) for a,b in P],.020,lu,lados=8)
            for a,b in((5.0,.95),(2.6,2.0),(-1.0,2.45),(-3.9,2.55),(-5.5,2.9)): ico(1,4,lu,(a,s*b,g(a,s*b)),None,(.17,.09,.06),(0,0,-s*.25))
            for i in range(7): a=-6.2+i*.62;b=2.35+.95*(1-abs(i-3)/3.6)*.55+.28;b=max(float(np.abs(y[mk&(np.abs(x-a)<.03)]).max())-.05,.3) if (mk&(np.abs(x-a)<.03)).any() else b;cyl(.085,.75,mt('esp',lambda:colmat2('8f8a70')),(a-.18,s*(b+.18),.55),(-s*1.35,0,s*.45),r2=.006,seg=10)
            soga([(7.4,s*.95,.5),(8.0,s*1.25,.6),(8.15,s*1.7,.5),(7.8,s*2.0,.4)],.05,mt('esp',lambda:colmat2('8f8a70')),lados=10)
            ico(1,5,mt('ojo',lambda:M('oj').base('0a1410',.05).m),(6.35,s*.30,g(6.35,s*.3)-.02),None,(.30,.15,.13),(0,0,-s*.3));ico(1,3,LUZ('b8ff70',2.),(6.45,s*.31,g(6.35,s*.3)+.085),None,(.09,.05,.03),(0,0,-s*.3))
        for a,b,r in((-6.35,0,.62),(-6.6,2.75,.42),(-6.6,-2.75,.42)):
            [aro(a-.10*i,b,.55,r*(1-.10*i),.09,mt('labio',lambda:colmat2('4a2430')),(0,PI/2,0)) for i in range(4)];ico(1,4,LUZ('38d8c8',1.6),(a-.15,b,.55),None,(.12,r*.6,r*.6))
        li=[];ce_=C_poly=suave(cu,.18)
        for p in pols(de.intersection(ce_).simplify(.04)):
            l=LineString(p.exterior.coords).difference(ce_.exterior.buffer(.12).intersection(F[0].buffer(.05)));l=shapely.line_merge(l) if l.geom_type=='MultiLineString' else l;li+=[pol(q.coords) for q in (l.geoms if hasattr(l,'geoms') else [l]) if q.length>.05]
        GEO['astro_viva']=dict(borde=li,piso=pol(ce_.simplify(.06).exterior.coords[:-1]),dx=.6,mot=[[-6.7,0,.5],[-6.9,2.75,.34],[-6.9,-2.75,.34]])
    return lambda R:grupo(lambda:f(R),(.6,0,0))
# ---------------- velero solar ----------------
def solar(abre):
    nom='astro_velero_solar'+('_velas' if abre else '')
    C=suave(esp([(7.6,0),(7.2,.35),(5.6,1.15),(3.2,1.85),(.4,2.15),(-2.8,2.05),(-4.8,1.6),(-5.8,1.0),(-6.1,0)]),.25);A=[(suave(esp([(5.6,0),(5.0,.75),(2.6,1.35),(2.6,0)]),.08),'laton'),(rect(-2.2,-1.55,2.1,1.55),'madera'),(suave(esp([(-2.8,0),(-2.8,1.45),(-4.4,1.1),(-5.0,.6),(-5.0,0)]),.06),'laton')];D=[rect(1.9,-.5,2.9,.5),rect(-3.1,-.5,-2.0,.5)];F=[rect(-.55,1.4,.55,2.6)];W,H=18,8
    def tela_s(R,x,s,z,L,a0,a1):
        """abanico de membrana reflectante entre varillas"""
        n=9;An=np.linspace(a0,a1,n);nu,nv=200,420;r,q=np.meshgrid(np.linspace(.06,1,nu),np.linspace(0,1,nv));a=a0+(a1-a0)*q;fe=np.abs(np.sin(q*PI*(n-1)));rr=r*L*(1-.10*fe*r);X=x+rr*np.cos(a);Y=s*(rr*np.sin(a)+.35);Zz=z+.10-.16*fe*r+.012*nz(r.shape,(9,9),3)+.05*r;k=(.5+.16*nz(r.shape,(30,30),4)+.10*np.cos(q*PI*(n-1))).clip(0,1);Cc=lerp(c_('8a5f1e'),c_('ecc878'),k);iri=(.5+.5*np.sin(r*5+q*7))[...,None];Cc=Cc*(1-.30*iri)+c_('b8607a')*.30*iri*k[...,None];ce=np.maximum((np.abs((r*L/.42+.5)%1-.5)<.035),0);Cc=Cc*(1-.42*ce)[...,None]
        m=mt('memb',lambda:(lambda m:(m.base(m.mix(1.,m.n('ShaderNodeVertexColor',layer_name='col').outputs[0],ao(m,.25,.4),'MULTIPLY'),.26),setattr(m.p.inputs['Metallic'],'default_value',.5),m.bump(m.noise(m.coord(),3.5,6,.6),.35,.05),m.m)[3])(M('me')));grid(X,Y,Zz,Cc.clip(0,1),m)
        for a in An: P=[(x+L*t*math.cos(a),s*(L*t*math.sin(a)+.35),z+.14+.05*t) for t in(.04,1.02)];soga(P,.034,LATON(),lados=10,suave=0);ico(.06,3,LUZ('ffd890',3),P[1])
        soga([(x+L*(1-.10*abs(math.sin(q*PI*(n-1))))*math.cos(a0+(a1-a0)*q),s*(L*(1-.10*abs(math.sin(q*PI*(n-1))))*math.sin(a0+(a1-a0)*q)+.35),z+.10) for q in np.linspace(0,1,130)],.018,LATON(),lados=6,suave=0)
    def ex(R,z):
        for s in(-1,1):
            for x,L,a0,a1 in((2.3,6.2,.95,1.95),(-2.4,5.6,1.45,2.55)):
                yy=1.72 if x>0 else 1.75;cyl(.30,.30,LATON(),(x,s*yy,z+.12),seg=36);aro(x,s*yy,z+.27,.24,.04,LATON());ico(.13,4,LUZ('ffd890',2.5),(x,s*yy,z+.30))
                if abre: tela_s(R,x,s,z+.12+(.06 if x<0 else 0),L,a0,a1) if 0 else grupo_r(lambda:tela_s(R,0,s,0,L,a0,a1),(x,s*(yy-.35),z+.14+(.10 if x<0 else 0)),(0,0,0))
                else:
                    for i in range(9): q=(i-4)*.045;b=(PI-.10 if x<0 else PI-.05)+q*.25;soga([(x-.1,s*(yy+q),z+.20+.012*i),(x+L*.78*math.cos(b),s*(yy+q*1.4+(.10 if x>0 else -.22)),z+.24+.012*(i%3))],.034,LATON() if i%2 else mt('pleg',lambda:metal('b88a3a',.35,.7)),lados=8,suave=0);
                    [soga([(x-L*.78*t,s*(yy+(.10 if x>0 else -.22)*t)-.26,z+.10),(x-L*.78*t,s*(yy+(.10 if x>0 else -.22)*t),z+.38),(x-L*.78*t,s*(yy+(.10 if x>0 else -.22)*t)+.26,z+.10)],.022,CABO()) for t in(.3,.6,.9)]
            soga([(7.4,s*.28,z*.8),(6.0,s*1.10,z+.06),(3.4,s*1.86,z+.06),(.4,s*2.14,z+.06),(-2.8,s*2.05,z+.06),(-5.0,s*1.5,z+.06)],.055,LATON(),lados=12);[soga([(xx+.34*math.cos(t)*(1-t/14),s*(yy_+.16*math.sin(t)*(1-t/14)),z+.05) for t in np.linspace(0,10,60)],.016,LATON(),lados=8) for xx,yy_ in((6.0,.55),(-5.35,.72))]
        ico(1,5,LATON(),(7.75,0,z*.75),None,(.42,.16,.16));ico(.12,4,LUZ('fff0c0',4),(8.12,0,z*.78));aro(-5.55,0,z+.10,.34,.05,LATON());ico(.24,5,LUZ('ffd890',2.5),(-5.55,0,z+.12))
    n_=nave(nom,-.0,C,A,D,F,lambda:casco_tex('sol',W,H,125,91,'d6cdb8','b3a27e','6a4a1a',[(C.difference(C.buffer(-.16)),'8a6428')],mn=.75,sucio_=.35,oxi=0,met=.15),PIS('solP',W,H,A+[(unary_union(D+F),'madera')],(),()),1.,extra=ex,led='ffe0a0',mot=[],filo_=('6b4c26',),marco='6b4c26',chapas=.12);return n_
LISTA=[('astro_exploradora',13.4,8.8,exploradora),('astro_interceptor',9.6,7.4,interceptor),('astro_carguero',24.4,11.,carguero),('astro_fragata',30.5,11.2,fragata),('astro_platillo',13.8,13.8,platillo),('astro_chatarrera',17.4,15.,chatarrera),('astro_capsula',6.0,3.9,capsula),('astro_viva',18.6,10.4,viva),('astro_velero_solar',17.4,17.,lambda:solar(0)),('astro_velero_solar_velas',17.4,17.,lambda:solar(1))]
if __name__=='__main__':
    spp,ppu=int(sys.argv[1]),float(sys.argv[2]);so=set(sys.argv[3:])
    for n,w,h,f in LISTA:
        if so and n.split('_',1)[1] not in so: continue
        hoja([(n,w,h,f())],spp,ppu if ppu>0 else 112,60,.4,sum(map(ord,n)))
        p='out/cascos.json';J=json.load(open(p));J.update(GEO);json.dump(J,open(p,'w'))
