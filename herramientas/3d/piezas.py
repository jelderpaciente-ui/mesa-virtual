from plantas import *
import sys,time
import plantas
from scipy.ndimage import gaussian_filter,map_coordinates
def crown2(seed,cs,R0=1.,n=230000,size=.042):
    R=np.random.default_rng(seed);L=[];k=0
    while len(L)<26 and k<6000:
        k+=1;a=R.uniform(0,6.283);r=math.sqrt(R.random())*.76*R0;q=R.uniform(.24,.36)*R0;z=.95*R0*math.sqrt(max(0,1-(r/R0)**2))*R.uniform(.7,1.1);c=np.array([r*math.cos(a),r*math.sin(a),z])
        if all(np.hypot(*(c-d[0])[:2])>.24*R0 for d in L): L.append((c,q,R.uniform(.8,1.2)))
    C=[]
    for c,q,v in L:
        for i in range(10):
            d=R.normal(size=3);d[2]=abs(d[2])*.8;d/=np.linalg.norm(d);C.append((c+d*q*R.uniform(.55,.95)*np.array([1,1,.8]),q*R.uniform(.34,.52),v*R.uniform(.82,1.18)))
        ico(q*.3,3,INNER,tuple(c-np.array([0,0,q*.4])))
    A=np.array([c[1]**2 for c in C]);A/=A.sum();mat=leafmat(.3);Ps=[];Ns=[];Cs=[]
    for (c,q,v),f in zip(C,A):
        m=int(n*f);d=R.normal(size=(m,3));d[:,2]+=.35;d/=np.linalg.norm(d,axis=1,keepdims=True);rr=q*(R.random(m)**.35)*R.uniform(.85,1.18,m)
        Ps.append(c+d*rr[:,None]);Ns.append(d*.5+R.normal(size=(m,3))*.5+np.array([0,0,.6]));Cs.append(pal(R,m,cs)*v*(.55+.5*(rr/q).clip(0,1))[:,None]);ico(q*.3,2,INNER,tuple(c))
    leaves(np.concatenate(Ps),np.concatenate(Ns),size*R0,R,np.concatenate(Cs),mat,.6)
def tree2(name,seed,cs,inner='10180a'):
    global INNER
    reset(40);INNER=M('in').base(inner,1).m;crown2(seed,cs);render(name,1000,1000,2.5)
def nz(shape,s,seed,wrap=False):
    a=gaussian_filter(np.random.default_rng(seed).normal(size=shape),s,mode='wrap' if wrap else 'reflect');return a/a.std()
def grid(X,Y,Z,C,mat,keep=None,name='g'):
    h,w=X.shape;v=np.stack([X,Y,Z],-1).reshape(-1,3);i=np.arange(h*w).reshape(h,w);f=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1)
    if keep is not None: f=f[keep[:-1,:-1]]
    f=f.reshape(-1,4)
    a,b,c=v[f[0,0]],v[f[0,1]],v[f[0,2]]
    if np.cross(b-a,c-a)[2]<0: f=f[:,::-1]
    me=bpy.data.meshes.new(name);me.vertices.add(h*w);me.vertices.foreach_set('co',v.astype(np.float32).ravel());me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.astype(np.int32).ravel());me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,4,dtype=np.int32));me.update(calc_edges=True)
    at=me.color_attributes.new('col','FLOAT_COLOR','POINT');q=np.ones((h*w,4),np.float32);q[:,:3]=C.reshape(-1,3);at.data.foreach_set('color',q.ravel());return link(me,mat,smooth=True)
def colmat(r=.9,bump=0,sc=30,spec=.4):
    m=M('c');a=m.n('ShaderNodeVertexColor',layer_name='col');m.base(a.outputs[0],r);m.p.inputs['Specular IOR Level'].default_value=spec
    if bump: m.bump(m.noise(m.coord(),sc,10,.7),bump,.02)
    return m.m
def lerp(a,b,t): return a+(b-a)*t[...,None]
c_=lambda h:np.array(S(h))
def blades(P,R,h,w,cs,name='b',lean=.7,v=None):
    n=len(P);a=R.uniform(0,6.283,n);d=np.stack([np.cos(a),np.sin(a),0*a],1);b=np.stack([-d[:,1],d[:,0],0*a],1);H=(h*R.uniform(.55,1.25,n))[:,None];Lz=R.uniform(.35,1.1,n)[:,None]*lean;up=np.array([0,0,1.]);w=w*R.uniform(.7,1.3,(n,1))
    C=pal(R,n,cs,.22)
    if v is not None: C=C*v[:,None]
    m0=P+d*H*Lz*.35+up*H*.6;t=P+d*H*Lz+up*H*.85;mt=leafmat(.35,.5)
    quads(name,np.stack([P-b*w*.5,P+b*w*.5,m0+b*w*.42,m0-b*w*.42],1),C*.7,mt);quads(name+'2',np.stack([m0-b*w*.42,m0+b*w*.42,t+b*w*.05,t-b*w*.05],1),C,mt)
GR=['2f4a18','4a6a24','7d9340']
def suelo():
    reset(40);R=np.random.default_rng(5);n=512;d=nz((n,n),45,1,True);e=nz((n,n),14,2,True);g=np.linspace(-1.15,1.15,900);X,Y=np.meshgrid(g,g)
    sm=lambda a,x,y:map_coordinates(a,[((y+1)/2*n)%n,((x+1)/2*n)%n],order=1,mode='grid-wrap')
    f=nz((n,n),1.2,3,True);k=(sm(f,X,Y)*.13+.5).clip(0,1);grid(X,Y,.006*sm(f,X,Y),lerp(c_('3f301e'),c_('7d6442'),k),colmat())
    P=R.uniform(-1,1,(400000,2));den=sm(d,P[:,0],P[:,1])*.5+sm(e,P[:,0],P[:,1])*.35;P=P[R.random(len(P))<(1.55+den).clip(.05,1)];v=(1+.16*sm(d,P[:,0],P[:,1])+.08*sm(e,P[:,0],P[:,1])).clip(.6,1.4);h=np.ones(len(P))
    A=[P];V=[v]
    # bordes repetidos para que el mosaico encaje
    for dx in(-2,0,2):
        for dy in(-2,0,2):
            if dx or dy:
                q=P+[dx,dy];s=(np.abs(q)<1.13).all(1);A.append(q[s]);V.append(v[s])
    P=np.concatenate(A);V=np.concatenate(V);blades(np.c_[P,np.zeros(len(P))],R,.05,.0062,GR,v=V);render('suelo_hierba_real',2048,2048,2,crop=False)
def strip(curve,U,O):
    if curve: a=U*math.pi/2;r=1.5+O;return r*np.cos(a)-1.25,r*np.sin(a)-1.25
    return (U-.5)*2.5,O
def frame(name,curve): render(name,1000 if curve else 1250,1000 if curve else 500,2.5,crop=False)
def scatter(R,n,curve,o,rmin,rmax,mats,z=0):
    for _ in range(n):
        u=R.uniform(-.03,1.03);q=o(R);x,y=strip(curve,np.array(u),np.array(q));rock(int(R.integers(1,9999)),R.uniform(rmin,rmax),mats[R.integers(len(mats))],(float(x),float(y),z),3)
def camino(name,curve,seed):
    reset(40);R=np.random.default_rng(seed);nu,no=1100 if not curve else 1000,420;u=np.linspace(-.03,1.03,nu);o=np.linspace(-.48,.48,no);O,U=np.meshgrid(o,u);X,Y=strip(curve,U,O);env=np.sin(np.pi*U.clip(0,1))
    w1=nz((nu,no),30,seed);w2=nz((nu,no),7,seed+1);w3=nz((nu,no),1.3,seed+2);hw=.36+(.022*w1+.018*w2)*env
    rut=np.exp(-((np.abs(O)-.155+.012*w1*env)/.05)**2);crest=np.exp(-(O/.07)**2);Z=.012*w1+.008*w2+.003*w3-.045*rut-.12*(np.abs(O)/.4)**6
    k=(.5+.13*w1+.10*w2+.09*w3-.22*rut+.05*crest).clip(0,1);C=lerp(c_('5a4128'),c_('b0916a'),k);grid(X,Y,Z,C,colmat(.95,.6,40,.2),np.abs(O)<hw)
    st=[stone('5d5850','8a8378','b3aa9b'),stone('4a4540','746b60','99907f')];scatter(R,150,curve,lambda R:R.uniform(-.33,.33),.006,.02,st,-.005)
    m=26000;uu=R.uniform(-.02,1.02,m);s=R.choice([-1,1],m);oo=s*(.352+np.abs(R.normal(0,.05,m))*(.6+.6*R.random(m)));xx,yy=strip(curve,uu,oo);cl=nz((1200,2),12,seed+5);q=cl[((uu+.02)/1.04*1199).astype(int),(s>0).astype(int)];kp=(q+R.normal(0,.5,m))>-.1;blades(np.c_[xx,yy,np.full(m,-.05)][kp],R,.07,.0085,GR);frame(name,curve)
def agua(name,curve,seed):
    reset(48);R=np.random.default_rng(seed);nu,no=1400 if not curve else 1200,560;u=np.linspace(-.03,1.03,nu);o=np.linspace(-.5,.5,no);O,U=np.meshgrid(o,u);X,Y=strip(curve,U,O);env=np.sin(np.pi*U.clip(0,1))
    f=lambda a,b,s:(lambda q:q/q.std())(gaussian_filter(np.random.default_rng(s).normal(size=(nu,no)),(a,b)));a,b,c=f(60,25,seed),f(22,6,seed+1),f(9,2.6,seed+2)
    Zb=-.02+.12*((np.abs(O)/.43).clip(0,1.2))**3-.35*((np.abs(O)-.43).clip(0,1))**1*2+.012*f(4,4,seed+7)+.01*a*env;hb=.455+.018*f(20,20,seed+4)*env
    grid(X,Y,Zb,lerp(c_('3a2f22'),c_('8b7857'),(.5+.12*f(5,5,seed+6)+.1*a).clip(0,1)),colmat(.8,.6,40),np.abs(O)<hb)
    dep=(1-(np.abs(O)/.36)**2.2).clip(0,1)*(.86+.1*a);foam=((b*.6+c*.55-2.0)*1.3).clip(0,.8)+(((np.abs(O)-.325+.012*b)/.03).clip(0,1)*(.4+.3*c)).clip(0,.65);C=lerp(c_('6f8068'),c_('1f3d3c'),dep.clip(0,1));C=lerp(C,c_('eef6f5'),foam.clip(0,.9))
    m=M('w');at=m.n('ShaderNodeVertexColor',layer_name='col');m.base(at.outputs[0],.12);m.p.inputs['Specular IOR Level'].default_value=.6
    grid(X,Y,.055+.005*b+.0022*c+.001*f(3,2,seed+9),C,m.m,np.abs(O)<.385)
    st=[stone('3f4041','6d6e6b','98968e',.3),stone('4b4640','7a7265','a39a89'),stone('35383b','5d6163','888b8a',0,True)]
    sd=lambda R:R.choice([-1,1])*R.normal(.40,.022);scatter(R,230,curve,sd,.012,.045,st,.05);scatter(R,8,curve,lambda R:R.uniform(-.27,.27),.03,.06,st,.045);frame(name,curve)
def cascada():
    reset(56);R=np.random.default_rng(8);ny,nx=1500,800;y=np.linspace(1.75,-1.75,ny);x=np.linspace(-.85,.85,nx);X,Y=np.meshgrid(x,y);f=lambda a,b,s:(lambda q:q/q.std())(gaussian_filter(np.random.default_rng(s).normal(size=(ny,nx)),(a,b)))
    lip=.62+.05*f(1,60,1)[0]+.025*f(1,14,2)[0];foot=-.42+.05*f(1,50,3)[0];t=((lip-Y)/(lip-foot)).clip(0,1);H=1.5;Z=H*(1-t**1.5);fall=((t>0)&(t<1)).astype(float);fall=gaussian_filter(fall,(12,3))
    s1,s2,s3=f(130,3.2,4),f(60,1.5,5),f(200,16,6);r1,r2=f(24,7,7),f(8,3,9);b1,b2=f(9,9,10),f(3.5,3.5,11)
    Z+=fall*(.05*s1+.02*s2+.05*s3)+(1-fall)*(.006*r1+.0025*r2);dn=Y-foot;boil=np.exp(-((dn+.10)/.17)**2);trail=np.exp(-((-dn).clip(0,9)/.38))*(dn<0);Z+=boil*(.07+.045*b1+.02*b2)
    C=lerp(c_('24474a'),c_('49736f'),(.5+.2*r1).clip(0,1));C=lerp(C,c_('1f4145'),((-dn-.3)/1.2).clip(0,.6));top=np.exp(-((Y-lip)/.09)**2)*(Y>lip)
    w=fall*(.56+.23*s1+.13*s2+.16*s3)+boil*(.95+.1*b1)+trail*(.30+.35*r1+.25*b1).clip(0,.9)+top*(.3+.3*r2)+((r1*.5+r2*.6-1.9)).clip(0,.6);C=lerp(C,c_('f3f8f8'),w.clip(0,.97))
    m=M('w');at=m.n('ShaderNodeVertexColor',layer_name='col');m.base(at.outputs[0],.25);grid(X*(1+.0*Y),Y,Z,C,m.m)
    st=[stone('2f3031','5c5d5a','8b8982',.55),stone('3a3733','6b655b','958d7f',.2),stone('2d3033','53575a','7e8282',0,True)]
    for sd in(-1,1):
        for yy in np.arange(1.72,-1.75,-.17):
            zz=1.5 if yy>.45 else(0 if yy<-.45 else .75+.8*yy)
            for q in range(3):
                rr=R.uniform(.13,.24)*(1 if yy>-.6 else .75);xo=(.74+q*.15)*sd+R.uniform(-.05,.05)
                if yy<-.6 and q==2: continue
                rock(int(R.integers(9999)),rr,st[R.integers(3)],(xo,yy+R.uniform(-.06,.06),zz+q*.05+R.uniform(-.05,.1)),5)
    for a,b,r in((-.25,.66,.10),(.32,.64,.085),(-.42,-.72,.13),(.3,-.8,.16),(.02,-1.05,.09),(-.2,-1.3,.07),(.5,-1.2,.1)): rock(int(R.integers(9999)),r,st[2] if b<0 else st[0],(a,b,1.52 if b>0 else .04),5)
    # gotas de niebla
    n=5000;P=np.c_[R.uniform(-.72,.72,n),R.normal(-.5,.1,n),.1+np.abs(R.normal(0,.12,n))];leaves(P,R.normal(size=(n,3)),.010,R,np.full((n,3),.9),colmat(.4),.9);render('cascada_real',1250,1750,2.75)
def tabla(R,sx,sy,sz,loc,rot=0,ax=0,mats=None,b=.012): return box('t',sx,sy,sz,loc,mats[R.integers(len(mats))],(R.normal(0,.008),R.normal(0,.008),rot+R.normal(0,.006)),b,.004,R)
def rope(pts,r,mat):
    c=bpy.data.curves.new('r','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=4;s=c.splines.new('NURBS');s.points.add(len(pts)-1);s.use_endpoint_u=True;s.order_u=3
    for p,q in zip(s.points,pts): p.co=(*q,1)
    c.materials.append(mat);o=bpy.data.objects.new('r',c);bpy.context.scene.collection.objects.link(o)
def cuerda():
    m=M('rope');v=m.coord((1,1,1));m.base(m.ramp(m.noise(v,40,4),[(.3,'5e4a2c'),(.7,'b59a68')]),.95);m.bump(m.noise(v,60,3),.8,.01);return m.m
def puente():
    reset();R=np.random.default_rng(2);wy=[wood(axis=1,moss=.0),wood('33261b','5f4a36','8f785a',1),wood('3a2b1e','75593c','a78a62',1,1,.6)];wx=[wood(axis=0),wood('33261b','5f4a36','8f785a',0)];iron=M('i').base('2a2826',.5);iron.p.inputs['Metallic'].default_value=.8
    for y in(-.42,.42): tabla(R,3.3,.12,.14,(0,y,-.1),mats=wx)
    x=-1.6
    while x<1.58:
        w=R.uniform(.10,.15);l=1.12+R.uniform(-.05,.05);tabla(R,w,l,.05,(x+w/2,R.uniform(-.02,.02),R.uniform(-.006,.008)),mats=wy)
        for yy in(-.42,.42): cyl(.009,.02,iron.m,(x+w/2+R.uniform(-.02,.02),yy+R.uniform(-.015,.015),.034),seg=12)
        x+=w+R.uniform(.006,.016)
    rp=cuerda()
    for y in(-.6,.6):
        X=np.linspace(-1.55,1.55,6)
        for q in X:
            cyl(.052,.85,wx[1],(q,y,.18),(R.normal(0,.03),R.normal(0,.03),0),seg=24)
            for k in range(3): rope([(q+.063*math.cos(a),y+.063*math.sin(a),.42+k*.03) for a in np.linspace(0,6.4,14)],.014,rp)
        pts=[]
        for a,b in zip(X[:-1],X[1:]):
            for t in(0,.25,.5,.75): pts.append((a+(b-a)*t,y+math.copysign(.055+.05*math.sin(math.pi*t),y),.45-.25*math.sin(math.pi*t)))
        pts.append((X[-1],y+math.copysign(.055,y),.45));rope(pts,.019,rp)
    render('puente_real',1500,650,3.5)
def barril(x,y,z,s=1):
    w=wood('4a3018','7d5630','a87c4a',2,3);wl=wood('4a3018','7d5630','a87c4a',1,2.6);ir=M('ir').base('3a3836',.45);ir.p.inputs['Metallic'].default_value=.85
    for k in range(14):
        a=k*6.283/14;box('d',.0665*s,.03*s,.42*s,(x+.145*s*math.cos(a),y+.145*s*math.sin(a),z+.21*s),w,(0,0,a+1.5708),.006*s)
    for i in range(5):
        q=(-2+i)*.054*s;l=2*math.sqrt((.142*s)**2-(max(0,abs(q)-.02*s))**2);box('t',.0535*s,l,.02*s,(x+q,y,z+.385*s),wl,(0,0,0),.004*s)
    for zz,r in((.405,.163),(.30,.172)): bpy.ops.mesh.primitive_torus_add(major_radius=r*s,minor_radius=.011*s,location=(x,y,z+zz*s),major_segments=64,minor_segments=8);bpy.context.object.data.materials.append(ir.m)
def caja(x,y,z,s=1,rot=0):
    R=np.random.default_rng(int(abs(x*777))+3);w=[wood('54391f','8c6a42','b8965f',1,2),wood('4d3620','80603c','a8865a',1,2)];w0=[wood('4a321b','785633','a17f52',0,2)];p=bpy.data.objects.new('e',None);bpy.context.scene.collection.objects.link(p);p.location=(x,y,z);p.rotation_euler=(0,0,rot);L=[]
    L.append(box('c',.37*s,.37*s,.33*s,(0,0,.165*s),w[0]))
    for i in range(5): L.append(tabla(R,.074*s,.39*s,.02*s,((-2+i)*.079*s,0,.345*s),mats=w,b=.005))
    for yy in(-.165,.165): L.append(tabla(R,.40*s,.055*s,.02*s,(0,yy*s,.365*s),mats=w0,b=.005))
    L.append(tabla(R,.40*s,.05*s,.018*s,(0,0,.364*s),math.atan2(.28,.38),mats=w0,b=.005))
    for o in L:o.parent=p
def saco(x,y,z,s,seed,col):
    m=M('s');v=m.coord();m.base(m.mix(.5,col,m.ramp(m.noise(v,5,8),[(.3,(.4,.4,.4)),(.65,(1,1,1))]),'MULTIPLY'),.95);m.bump(m.noise(v,70,2),.5,.01);o=Vector((seed*7,3,1))
    ico(s,5,m.m,(x,y,z),lambda v:1+.11*noise.noise(v*2+o)+.035*noise.noise(v*6+o)-.16*max(0,v.z-.75)*2,(1,.82,.7),(0,0,seed));ico(s*.2,4,m.m,(x+.02,y+.01,z+s*.62),lambda v:1+.35*noise.noise(v*4+o));rope([(x+.02+s*.15*math.cos(a),y+.01+s*.15*math.sin(a),z+s*.60) for a in np.linspace(0,6.5,14)],s*.035,cuerda())
def carreta():
    reset();R=np.random.default_rng(6);W=[wood('3d2a1b','6e4f34','a08058',0,1.6),wood('46301d','7d5b3a','aa8a5f',0,1.6)];V=[wood('3d2a1b','6e4f34','a08058',1,1.6)];Vz=[wood(axis=2)];ir=M('ir').base('33302d',.45);ir.p.inputs['Metallic'].default_value=.85
    for i in range(7): tabla(R,1.75,.118,.035,(-.35,-.36+i*.12,.5),mats=W)
    for y in(-.46,.46):
        for z in(.58,.70): tabla(R,1.82,.035,.10,(-.35,y,z),mats=W)
        for x in(-1.2,-.65,-.05,.5): tabla(R,.055,.05,.36,(x,y*1.07,.63),mats=Vz)
    for x in(-1.24,.54):
        for z in(.58,.70): tabla(R,.035,.92,.10,(x,0,z),mats=V)
    for x in(-.85,.15):
        cyl(.03,1.5,W[0],(x,0,.36),(1.5708,0,0),seg=20)
        for y in(-.66,.66):
            bpy.ops.mesh.primitive_torus_add(major_radius=.34,minor_radius=.034,location=(x,y,.36),rotation=(1.5708,0,0),major_segments=72);bpy.context.object.data.materials.append(Vz[0]);
            bpy.ops.mesh.primitive_cylinder_add(radius=.378,depth=.058,location=(x,y,.36),rotation=(1.5708,0,0),vertices=72,end_fill_type='NOTHING');bpy.context.object.data.materials.append(ir.m)
            cyl(.07,.16,Vz[0],(x,y,.36),(1.5708,0,0),seg=20);cyl(.035,.2,ir.m,(x,y,.36),(1.5708,0,0),seg=16)
            for k in range(10): a=k*.6283;box('s',.035,.03,.3,(x+.18*math.sin(a),y,.36+.18*math.cos(a)),Vz[0],(0,a,0),.006)
    for y in(-.27,.27): tabla(R,1.25,.06,.06,(1.12,y,.46),mats=W)
    tabla(R,.05,.68,.05,(1.62,0,.47),mats=V)
    caja(-.98,.2,.52,1.05,.06);barril(-.98,-.24,.52,1.05);barril(-.56,.25,.52,1.0)
    for a in((-.52,-.22,.68,.19,1,'b39a6c'),(-.2,.05,.67,.18,2,'a58b5e'),(-.18,-.28,.66,.17,3,'bda77b')): saco(*a)
    n=300;x=np.linspace(.02,.50,n);y=np.linspace(-.47,.47,n);X,Y=np.meshgrid(x,y);q=nz((n,n),22,3)*.022+nz((n,n),8,4)*.006;Z=.80+q+.03*np.sin(Y*7+X*4)-.25*(np.abs(X-.26)/.26)**8*.3;C=np.where(((np.abs(((X-.02)*8.3)%1-.5)<.12))[...,None],c_('a98a4c'),c_('4e1a14'));grid(X+.012*nz((n,n),30,5),Y+.012*nz((n,n),30,6),Z,C,colmat(.95,.5,120,.1));render('carreta_real',1500,900,3.3)
def flores():
    reset();R=np.random.default_rng(4);n=5200;a=R.uniform(0,6.283,n);r=.62*R.random(n)**.6;blades(np.c_[r*np.cos(a),r*np.sin(a),0*a],R,.15,.013,GR);y=M('y').base('c98f16',.8).m
    ms=[M('f').base(k,.6).m for k in('dcd8cb','c08f1c','8a2219','584080')]
    for _ in range(46):
        a=R.uniform(0,6.283);q=.58*math.sqrt(R.random());p=np.array([q*math.cos(a),q*math.sin(a),R.uniform(.15,.2)]);s=R.uniform(.8,1.25);m=ms[R.integers(4)];o=R.uniform(0,6)
        for i in range(7): b=o+i*6.283/7;ico(.022*s,3,m,(p[0]+.027*s*math.cos(b),p[1]+.027*s*math.sin(b),p[2]),None,(1,.55,.22),(0,-.3,b))
        ico(.0125*s,2,y,(p[0],p[1],p[2]+.006))
    render('flores_real',800,800,1.6)
def helecho():
    reset();R=np.random.default_rng(3);P=[];C=[]
    for f in range(17):
        a=f*6.283/17*1.0+R.normal(0,.12);l=R.uniform(.62,.95);d=np.array([math.cos(a),math.sin(a),0]);s=np.array([-d[1],d[0],0]);h=R.uniform(.25,.55);v=R.uniform(.75,1.25);curl=R.uniform(-.25,.25);n=27
        for i in range(2,n):
            u=i/n;p=d*l*u+s*curl*l*u*u+np.array([0,0,h*math.sin(u*2.5)]);L=.23*l*(math.sin(min(1,u*1.9+.12)*1.5708))*(1-u)**.75+.012
            for sg in(-1,1):
                dr=s*sg*.93+d*.42;m=max(3,int(L/.016))
                for j in range(m):
                    t=(j+.5)/m;c=p+dr*L*t+np.array([0,0,-.05*t]);w=.0115*(1-t*.8)+.002;q=.013;P.append([c-dr*q-d*w*.2,c-d*w,c+dr*q,c+d*w]);C.append(np.array(S('3a5a22'))*v*(1+.5*t)*R.uniform(.85,1.15))
        rope([tuple(d*l*u+s*curl*l*u*u+np.array([0,0,h*math.sin(u*2.5)+.004])) for u in np.linspace(0,1,12)],.006,M('st').base('5b6b2a').m)
    quads('h',np.array(P),np.array(C),leafmat(.4,.45));render('helecho_real',800,800,2.1)
def tubo(L,r,seed,mat,loc=(0,0,0),rot=0,amp=1):
    n,k=700,360;t=np.linspace(-.5,.5,n);a=np.linspace(0,6.2832,k);A,T=np.meshgrid(a,t);f=lambda p,q,s:(lambda z:z/z.std())(gaussian_filter(np.random.default_rng(s).normal(size=(n,k)),(p,q),mode=('reflect','wrap')));rr=r*(1+.03*f(70,40,seed)+amp*(.045*np.abs(f(26,3,seed+1))+.012*f(3,2,seed+2)));k1=(.45+.22*np.abs(f(26,3,seed+1))+.08*f(4,2,seed+2)).clip(0,1);C=lerp(c_('2c2118'),c_('8a745a'),k1);mo=((f(30,22,seed+3)*.6+f(4,4,seed+4)*.35+np.sin(A)*.8-.9)*1.6).clip(0,1);C=lerp(C,lerp(c_('2c3915'),c_('5c6d30'),(.5+.2*f(2,2,seed+6)).clip(0,1)),mo*.85);rr=rr+mo*.012*r*3
    o=grid(T*L,rr*np.cos(A),rr*np.sin(A),C,mat);o.location=loc;o.rotation_euler=(0,0,rot);return o
def anillos():
    m=M('an');c=m.n('ShaderNodeTexCoord');w=m.n('ShaderNodeTexWave');w.wave_type='RINGS';w.rings_direction='Z';w.inputs['Scale'].default_value=11;w.inputs['Distortion'].default_value=2.2;w.inputs['Detail'].default_value=5;m.l(c.outputs['Object'],w.inputs[0]);col=m.ramp(w.outputs[1],[(.1,'6b4a2a'),(.6,'b8935f'),(1,'c9a876')]);col=m.mix(.6,col,m.ramp(m.noise(c.outputs['Object'],4,10,.7),[(.35,(.3,.28,.26)),(.65,(1,1,1))]),'MULTIPLY');m.base(col,.85).bump(w.outputs[1],.3,.01);return m.m
def tronco():
    reset();tubo(2.6,.23,3,colmat(.95,.6,50,.2));b=colmat(.95,.5,60,.2);o=tubo(.35,.075,9,b,(.35,.28,.05),1.2);o=tubo(.28,.06,12,b,(-.55,-.26,.05),-1.1);render('tronco_real',1500,560,3.1)
def tocon():
    reset();R=np.random.default_rng(7);n,k=260,500;z=np.linspace(0,.5,n);a=np.linspace(0,6.2832,k);A,Z=np.meshgrid(a,z);f=lambda p,q,s:(lambda z:z/z.std())(gaussian_filter(np.random.default_rng(s).normal(size=(n,k)),(p,q),mode=('reflect','wrap')));roots=(.5+.5*np.cos(A*5+1.6*np.sin(A)+.7*np.sin(2*A+1)+.8))**1.3*(.75+.35*np.sin(A*2+.5));rr=.5*(1+.03*f(60,40,1)+.05*np.abs(f(24,4,2)))+(1-Z/.5)**2.4*(.10+.27*roots)*(1+.10*f(30,5,6));k1=(.45+.2*np.abs(f(24,4,2))).clip(0,1);C=lerp(c_('241a12'),c_('6b5844'),k1);mo=((f(14,16,3)*.8+f(3,3,4)*.5-.5)*1.4).clip(0,1);C=lerp(C,lerp(c_('2c3915'),c_('5c6d30'),(.5+.2*f(2,2,9)).clip(0,1)),mo*.8);grid(rr*np.cos(A),rr*np.sin(A),Z,C,colmat(.95,.6,50,.2))
    top=rr[-1];q=np.linspace(0,1,140);Q,I=np.meshgrid(q,np.arange(k));T=top[I]*Q;AA=a[I];me=grid(T*np.cos(AA),T*np.sin(AA),.495+.006*nz(Q.shape,5,8),np.ones((*Q.shape,3)),anillos());render('tocon_real',900,900,2.3)
def fogata():
    reset();R=np.random.default_rng(5);st=[stone('3a3835','68635b','938b7d'),stone('2c2c2d','4f4f50','7a7a78')]
    n=300;g=np.linspace(-.45,.45,n);X,Y=np.meshgrid(g,g);r=np.hypot(X,Y);e=nz((n,n),4,2);C=lerp(c_('17130f'),c_('6d665e'),(.4+.22*e).clip(0,1));grid(X,Y,.02+.012*e,C,colmat(1,.6,60,.1),r<.44)
    for i in range(12): a=i*6.283/12+R.normal(0,.05);rock(int(R.integers(9999)),R.uniform(.12,.155),st[R.integers(2)],(.5*math.cos(a),.5*math.sin(a),.05),5)
    b=wood('0d0a08','2a1d14','5d432c',0,2)
    for i in range(6): a=i*1.047+R.normal(0,.15);cyl(.045,.6,wood('0b0908','241a13','5a412b',2,2),(.17*math.cos(a),.17*math.sin(a),.13),(0,1.25,a+math.pi),seg=14)
    em=M('em');v=em.coord();c=em.ramp(em.noise(v,9,6),[(.42,'1a0d08'),(.55,'c23a08'),(.7,'ffb030')]);em.base('14100d',1);em.l(c,em.p.inputs['Emission Color']);em.p.inputs['Emission Strength'].default_value=2.2
    for _ in range(60): a=R.uniform(0,6.28);q=.2*math.sqrt(R.random());rock(int(R.integers(9999)),R.uniform(.02,.042),em.m,(q*math.cos(a),q*math.sin(a),.05),3)
    render('fogata_real',800,800,1.45)
def rocas():
    reset();rock(3,1,stone(moss=.5));render('piedra_real_1',800,800,2.4)
    reset();rock(12,1,stone('4b443b','81776a','b0a591',.15));render('piedra_real_2',800,800,2.4)
    reset();rock(27,1,stone('34383c','62686c','969b9c'));render('piedra_real_3',800,800,2.4)
    reset();R=np.random.default_rng(3);st=[stone(moss=.4),stone('4b443b','81776a','b0a591'),stone('34383c','62686c','969b9c',.2)]
    for x,y,r in((-.6,.4,.5),(.35,.55,.38),(.85,.05,.3),(-.05,-.2,.52),(-.9,-.35,.32),(.6,-.6,.34),(-.45,-.8,.22),(1.15,-.42,.16),(.12,-.95,.17),(-1.15,.1,.14),(.95,.6,.12)): rock(int(R.integers(9999)),r,st[R.integers(3)],(x,y,r*.2),5)
    render('piedras_grupo_real',1200,1000,3.1)
def una(n,f):
    reset();f(0,0,0,1);render(n,500,500,.6)
def bush2(name,seed,cs,fl=None):
    global INNER
    reset(40);INNER=M('in').base('10180a',1).m;crown2(seed,cs,.6,75000,.062)
    if fl:
        R=np.random.default_rng(seed);bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();sc=bpy.context.scene;w=M('f').base(fl,.6).m;y=M('y').base('c98f16',.7).m
        for _ in range(42):
            a=R.uniform(0,6.28);q=math.sqrt(R.random())*.55;h=sc.ray_cast(dg,Vector((q*math.cos(a),q*math.sin(a),5)),Vector((0,0,-1)))
            if h[0]:
                p=h[1];o=R.uniform(0,6.28);k=R.uniform(.6,.95)
                for i in range(5): b=o+i*1.257;ico(.021*k,3,w,(p.x+.02*k*math.cos(b),p.y+.02*k*math.sin(b),p.z+.012),None,(1,.7,.25),(0,-.3,b))
                ico(.009*k,2,y,(p.x,p.y,p.z+.018))
    render(name,700,700,1.6)
J=dict(roble1=lambda:tree2('roble_real_1',1,['2a3f16','46602a','6f8a3c']),roble2=lambda:tree2('roble_real_2',22,['22381b','37542a','587a3f']),roble3=lambda:tree2('arbol_claro_real',33,['4a5a1c','70842e','9ca84a']),otono=lambda:tree2('arbol_otono_real',44,['6e2a0e','ad531a','d08a2c'],'1d0f07'),
 pino1=lambda:pine('pino_real_1',2,['16281a','284a2a','5f8a4c']),pino2=lambda:pine('pino_real_2',9,['1c2a14','37502a','7a9450']),
 arb1=lambda:bush2('arbusto_real',4,['2a4216','47652a','75913f']),arb2=lambda:bush2('arbusto_flores_real',8,['20381c','36552c','56783f'],'eadfe6'),flores=flores,helecho=helecho,
 rocas=rocas,puente=puente,carreta=carreta,cascada=cascada,tronco=tronco,tocon=tocon,fogata=fogata,barril=lambda:una('barril_real',barril),caja=lambda:una('caja_real',caja),
 crecto=lambda:camino('camino_recto_real',0,1),ccurva=lambda:camino('camino_curva_real',1,2),rrecto=lambda:agua('rio_recto_real',0,3),rcurva=lambda:agua('rio_curva_real',1,4),suelo=suelo)
if __name__=='__main__':
    for k in sys.argv[1:]:
        t=time.time()
        try: J[k]()
        except Exception as e:
            import traceback;traceback.print_exc()
        print('##',k,round(time.time()-t),flush=True)
