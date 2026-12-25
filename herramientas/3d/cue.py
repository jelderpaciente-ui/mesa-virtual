from maz import *
PC=lambda:[pr(*CUEVA,moss=.05,sc=1.2),pr('2b2723','4a4037','6e6354',sc=1.1),pr('38302a','5f5346','857664',sc=1.3)]
def suelo():
    n=900;g=np.linspace(-1.15,1.15,n);X,Y=np.meshgrid(g,g);k=512
    sm=lambda a:map_coordinates(a,[((Y+1)/2*k)%k,((X+1)/2*k)%k],order=1,mode='grid-wrap');N=[sm(nz((k,k),s,i+3,True)) for i,s in enumerate((60,26,10,4,1.4))]
    cr=np.exp(-(N[1]/.045)**2)*(N[0]>-.3);cr2=np.exp(-(N[2]/.05)**2)*.4;Z=.05*N[0]+.045*N[1]+.022*N[2]+.009*N[3]+.004*N[4]-.006*cr-.006*cr2
    C=lerp(c_('2d2620'),c_('86755f'),(.45+.13*N[0]+.1*N[1]+.09*N[2]+.07*N[3]+.05*N[4]-.07*cr-.06*cr2).clip(0,1));grid(X,Y,Z,C,colmat(.92,.6,30,.2));R=np.random.default_rng(4);M_=PC()
    for i in range(70):
        x,y=R.uniform(-1,1,2);r=R.uniform(.008,.032);s=int(R.integers(9999));m=M_[i%3]
        for dx in(-2,0,2):
            for dy in(-2,0,2):
                if abs(x+dx)<1.1 and abs(y+dy)<1.1: o=rock(s,r,m,(x+dx,y+dy,.05),3);o.color=(.3+.5*(i%7)/7,.4,.2,1)
    fit('cueva_suelo_roca',768,view=(2,2),cap=1536)
def pared(nm,curve):
    R=np.random.default_rng(5+curve);m=PC();n=140 if curve else 105
    for i in range(n):
        u=R.uniform(-.05,1.05);q=R.uniform(-.24,.30);x,y=strip(curve,np.array(u),np.array(q));e=1-abs(q)/.42;r=R.uniform(.10,.19)*(.75+.4*e);col(rock(int(R.integers(9999)),r,m[i%3],(float(x),float(y),.1+.45*max(0,q+.24)+R.uniform(0,.12)),5),R)
    for i in range(45): u=R.uniform(-.02,1.02);x,y=strip(curve,np.array(u),np.array(-.30-abs(R.normal(0,.05))));col(rock(int(R.integers(9999)),R.uniform(.02,.06),m[i%3],(float(x),float(y),.02),4),R)
    fit(nm,480,view=(2.5,2.5) if curve else(2.5,1.0))
def entrada():
    R=np.random.default_rng(8);m=PC();g=np.linspace(-1,1,200);X,Y=np.meshgrid(g,g);em=M('n');em.base('050403',1);grid(X*.72,Y*.75-.1,0*X-.3,np.ones((*X.shape,3)),em.m,(X**2+(Y.clip(0,1))**2)<1)
    for ring,(rr,z,n) in enumerate(((.78,.25,17),(1.0,.55,20),(1.22,.35,24),(1.42,.12,26))):
        for i in range(n): a=-.25+i*(3.64)/(n-1);q=rr*R.uniform(.94,1.08);col(rock(int(R.integers(9999)),R.uniform(.15,.24),m[R.integers(3)],(q*math.cos(a),q*math.sin(a)*.95-.1,z+R.uniform(-.05,.1)),5),R)
    for i in range(30): col(rock(i+9,R.uniform(.025,.08),m[i%3],(R.uniform(-1.3,1.3),-.75-abs(R.normal(0,.14)),.02),4),R)
    fit('cueva_entrada')
def estalag():
    R=np.random.default_rng(3);m=PC()
    for x,y,r,h in((0,0,.26,1.0),(.42,.12,.19,.7),(-.36,.18,.2,.75),(.15,-.36,.15,.5),(-.25,-.3,.17,.55),(.52,-.25,.11,.35),(-.6,-.08,.10,.3),(.1,.42,.13,.45)):
        n,k=120,200;t=np.linspace(0,1,n);a=np.linspace(0,6.2832,k);A,T=np.meshgrid(a,t);f=lambda s,g:(lambda z:z/z.std())(gaussian_filter(np.random.default_rng(int(r*9e3)+s).normal(size=(n,k)),g,mode=('reflect','wrap')));rr=r*((1-T)**1.25*.82+.03+.22*np.exp(-T*9))*(1+.10*f(1,(3,9))+.05*f(2,(4,3)));C=lerp(c_('3a3027'),c_('a08c72'),(.35+.4*T+.12*f(1,(3,9))).clip(0,1));o=grid(rr*np.cos(A)+x+.10*T**2*h,rr*np.sin(A)+y-.10*T**2*h,T*h,C,colmat(.6,.5,30))
    for i in range(22): a=R.uniform(0,6.28);q=R.uniform(.3,.75);rock(i+2,R.uniform(.02,.06),m[i%3],(q*math.cos(a),q*math.sin(a),.02),4)
    fit('cueva_estalagmitas',520)
def cristal(nm,h1,h2,gl,seed):
    R=np.random.default_rng(seed);k=M('cr');l=k.n('ShaderNodeLayerWeight');l.inputs[0].default_value=.4;c=k.ramp(l.outputs[1],[(0,h2),(.8,h1)]);k.base(c,.06);k.p.inputs['Coat Weight'].default_value=.6;k.l(c,k.p.inputs['Emission Color']);k.p.inputs['Emission Strength'].default_value=.35;m=PC()
    for i in range(13): a=i*.4833;q=.24+R.uniform(0,.12);rock(i+4,R.uniform(.09,.17),m[i%3],(q*math.cos(a),q*math.sin(a),.02),5)
    for i in range(17):
        a=i*2.4;t=.12+.85*(i/17);l_=R.uniform(.45,.75)*(1.1-.4*t);r=R.uniform(.05,.085)*(1.25-.5*t);d=Vector((math.sin(t)*math.cos(a),math.sin(t)*math.sin(a),math.cos(t)));q=d.to_track_quat('Z','Y').to_euler();o=Vector((.10*t*math.cos(a),.10*t*math.sin(a),0))
        cyl(r*.85,l_,k.m,o+d*l_*.5,q,r2=r,seg=6,smooth=False);cyl(r,r*1.7,k.m,o+d*(l_+r*.85),q,r2=.003,seg=6,smooth=False)
    fit(nm,560,[(0,0,1.0,gl,.5)])
def hongos(nm,h,gl,seed,luz=1):
    R=np.random.default_rng(seed);k=M('h');v=k.coord();c=k.mix(k.ramp(k.noise(v,26,2,.4),[(.57,(0,0,0)),(.62,(1,1,1))]),h,'e8e4d0');k.base(c,.35);st=colmat2('b8ab90')
    if luz:k.l(c,k.p.inputs['Emission Color']);k.p.inputs['Emission Strength'].default_value=.45
    P=[]
    for i in range(400):
        x,y=R.normal(0,.2,2);r=R.uniform(.05,.16)
        if len(P)<15 and all(math.hypot(x-a,y-b)>(r+c)*.72 for a,b,c in P):P.append((x,y,r))
    for x,y,r in P:
        z=.1+r*1.6;cyl(r*.22,z,st,(x,y,z/2),seg=16);o=ico(r,5,k.m,(0,0,0),lambda v:1+.03*noise.noise(v*3+Vector((x*9,y*9,0))),(1,1,.55));o.location=(x,y,z);o.rotation_euler=(y*1.2,-x*1.2,R.uniform(0,6))
    m=PC();[rock(i,R.uniform(.02,.05),m[i%3],(*R.normal(0,.27,2),.01),4) for i in range(14)];fit(nm,560,[(0,0,.85,gl,.45)] if luz else())
def charco(nm,seed,lava=0):
    R=np.random.default_rng(seed);ph=R.uniform(0,6.28,4);fn=lambda a:1+.13*np.sin(2*a+ph[0])+.09*np.sin(3*a+ph[1])+.05*np.sin(5*a+ph[2])+.02*np.sin(9*a+ph[3])
    if lava:
        n=700;N1,N2,N3=nz((n,n),17,3),nz((n,n),5,4),nz((n,n),30,5);cr=np.exp(-(np.abs(N1)/.20))+.5*np.exp(-(np.abs(N2)/.16))*(N3>0);t=(cr*.8+.12*N3).clip(0,1);C=lerp(c_('120806'),np.array([.85,.10,.004]),(t*1.7).clip(0,1));C=lerp(C,np.array([1,.42,.03]),((t-.6)*2.4).clip(0,1));k=M('la');v=k.n('ShaderNodeVertexColor',layer_name='col');k.base(v.outputs[0],.8);k.l(v.outputs[0],k.p.inputs['Emission Color']);k.p.inputs['Emission Strength'].default_value=.6;g=np.linspace(-1.17,1.17,n);X,Y=np.meshgrid(g,g);r=np.hypot(X,Y)/(.9*fn(np.arctan2(Y,X)));grid(X,Y,.05-.035*t,C,k.m,r<1.03)
    else:
        n=400;k=M('ag');v=k.n('ShaderNodeVertexColor',layer_name='col');k.base(v.outputs[0],.06);k.bump(k.noise(k.coord(),5,2,.4,.6),.12,.04);g=np.linspace(-1.17,1.17,n);X,Y=np.meshgrid(g,g);r=np.hypot(X,Y)/(.9*fn(np.arctan2(Y,X)));grid(X,Y,0*X+.03,lerp(c_('0f2f33'),c_('5d7c70'),(r**3+.05*nz((n,n),12,2)).clip(0,1)),k.m,r<1.03)
    m=PC() if not lava else[pr('1d1a19','35302d','504945'),pr('24201e','3e3733','5a5049')]
    for i in range(105): a=i*6.283/105+R.normal(0,.03);q=.9*float(fn(np.array(a)))*(1+R.normal(.045,.035));col(rock(int(R.integers(9999)),R.uniform(.045,.12),m[i%len(m)],(q*math.cos(a),q*math.sin(a),.03),4),R)
    fit(nm,480,[(0,0,1.75,'ff5a10',.5)] if lava else())
def rieles(nm,curve):
    R=np.random.default_rng(2);W=[wood('2a1d13','533b26','7a5b3c',1,1.5),wood('33241a','5f452d','856544',1,1.5)];ir=metal('6b645c',.35);n=9 if curve else 10
    for i in range(n): u=(i+.5)/n;x,y=strip(curve,np.array(u),np.array(0));box('d',.13,.86,.07,(float(x),float(y),.035),W[i%2],(0,0,(u*math.pi/2) +1.5708 if curve else R.normal(0,.03)),.012,.006,R)
    for q in(-.27,.27):
        for dz,w in((.08,.035),(.12,.02)):
            P=[strip(curve,np.array(u),np.array(q)) for u in np.linspace(-.02,1.02,40)];rope([(float(a),float(b),dz) for a,b in P],w*.8,ir)
    g=[pr('3a352f','5e574d','857c6e')];scatter(R,170,curve,lambda R:R.normal(0,.27).clip(-.45,.45) if hasattr(R.normal(0,1),'clip') else 0,.012,.035,g,.0);fit(nm,480,view=(2.5,2.5) if curve else(2.5,1.0))
def vagoneta():
    R=np.random.default_rng(3);ir=metal('5a5049',.5);f=metal('35322f');W=wood(axis=0,sc=1.6);box('b',1.0,.6,.05,(0,0,.3),ir)
    for y in(-.33,.33): box('l',1.12,.05,.4,(0,y,.45),ir);box('r',1.2,.07,.05,(0,y,.66),f)
    for x in(-.54,.54): box('l',.05,.66,.4,(x,0,.45),ir);box('r',.07,.74,.05,(x*1.04,0,.66),f)
    for x in(-.33,.33):
        for y in(-.40,.40): cyl(.15,.05,f,(x,y,.15),(1.5708,0,0))
    for s in(-1,1): aro(s*.66,0,.4,.055,.014,f)
    m=[pr('2f2e2f','555456','7d7c7e'),pr(*CUEVA)];o=metal('c08a2a',.3,.9)
    for i in range(75): x,y=R.uniform(-.44,.44),R.uniform(-.25,.25);col(rock(i+5,R.uniform(.055,.12),o if i%6==0 else m[i%2],(x,y,.52+.14*(1-(x/.5)**2)*(1-(y/.3)**2)+R.uniform(0,.05)),4),R)
    fit('cueva_vagoneta',560)
def veta(nm,h,met,seed):
    R=np.random.default_rng(seed);m=PC();o=metal(h,.28,met);rock(seed+2,.62,m[0],(0,0,0),6);col(rock(seed+3,.4,m[1],(.45,-.25,0),5),R);col(rock(seed+4,.33,m[2],(-.5,-.28,0),5),R);bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
    for i in range(120):
        a=R.uniform(0,6.28);b=[(0,0),(.25,.15),(-.2,-.2),(.4,-.25)][i%4];x,y=b[0]+R.normal(0,.10),b[1]+R.normal(0,.10);t=bpy.context.scene.ray_cast(dg,Vector((x,y,5)),Vector((0,0,-1)))
        if t[0]: rock(i+3,R.uniform(.025,.07),o,t[1],3)
    fit(nm,520)
J=dict(suelo=suelo,pared=lambda:pared('cueva_pared_recta',0),paredc=lambda:pared('cueva_pared_curva',1),entrada=entrada,estalag=estalag,cmor=lambda:cristal('cueva_cristales_morados','5a1a9a','c79aff','9a4cff',4),cazul=lambda:cristal('cueva_cristales_azules','0f4fa8','8fe0ff','3aa8ff',7),hazul=lambda:hongos('cueva_hongos_luminosos','1590a8','20d0e0',5),hrojo=lambda:hongos('cueva_hongos_rojos','8f1c12','ffffff',9,0),charco=lambda:charco('cueva_charco',2),lava=lambda:charco('cueva_lava',6,1),riel=lambda:rieles('cueva_rieles_rectos',0),rielc=lambda:rieles('cueva_rieles_curva',1),vagoneta=vagoneta,oro=lambda:veta('cueva_veta_oro','d09a2c',.9,3),hierro=lambda:veta('cueva_veta_hierro','a8623a',.6,8))
if __name__=='__main__': correr(J)
