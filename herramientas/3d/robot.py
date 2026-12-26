# Robots de combate gigantes, diseno propio. Modelo 3D de pie (z arriba, y = frente); se mira desde arriba o tirado de espaldas
from carne import *
import bmesh
V3=lambda *a:np.array(a,float);rad=math.radians
def PINT(h,sucio_=.45,hol=0.,raya=None,lin=.34,met=.0):
    """pintura gastada: filos pelados, polvo, lineas de panel y hollin"""
    def f():
        m=M('pt');v=m.coord();g=m.n('ShaderNodeNewGeometry');a=m.noise(v,2.6,9,.68);b=m.noise(v,11,9,.72);c=m.mix(1.,h,m.ramp(a,[(.30,(.72,.72,.72)),(.52,(1,1,1)),(.72,(1.14,1.13,1.10))]),'MULTIPLY')
        def ma(op,*x,cl=0):
            n=m.n('ShaderNodeMath',operation=op,use_clamp=bool(cl))
            for i,q in enumerate(x): (m.l(q,n.inputs[i]) if hasattr(q,'is_output') else setattr(n.inputs[i],'default_value',q))
            return n.outputs[0]
        se=m.n('ShaderNodeSeparateXYZ');m.l(v,se.inputs[0]);tc=m.n('ShaderNodeTexCoord');no=m.n('ShaderNodeSeparateXYZ');m.l(tc.outputs['Normal'],no.inputs[0]);tot=None
        for i in range(3):
            d=ma('ABSOLUTE',ma('SUBTRACT',ma('FRACT',ma('ADD',ma('DIVIDE',se.outputs[i],lin),.21+.17*i)),.5));l=ma('LESS_THAN',d,.0085/lin*.62);l=ma('MULTIPLY',l,ma('LESS_THAN',ma('ABSOLUTE',no.outputs[i]),.55));tot=l if tot is None else ma('MAXIMUM',tot,l)
        if raya: # franjas de pintura a lo largo de un eje
            ax,p0,p1,col,obl=raya;q=ma('ADD',se.outputs[ax],ma('MULTIPLY',se.outputs[(ax+1)%3],obl));c=m.mix(ma('MULTIPLY',ma('GREATER_THAN',q,p0),ma('LESS_THAN',q,p1)),c,col)
        ed=filo(m,.012,.010,.25);chi=m.ramp(b,[(.60,(0,0,0)),(.635,(1,1,1))]);c=m.mix(ma('MULTIPLY',tot,.80),c,'0b0c0d');c=m.mix(chi,c,'3a3b3c');c=m.mix(ed,c,'a9a8a2');c=m.mix(ma('MULTIPLY',m.ramp(a,[(.45,(0,0,0)),(.75,(1,1,1))]),sucio_),c,'5b4c38')
        if hol: c=m.mix(ma('MULTIPLY',m.ramp(m.noise(v,1.5,8,.7),[(.42,(0,0,0)),(.60,(1,1,1))]),hol),c,'0b0a09')
        c=m.mix(1.,c,ao(m,.16,.85),'MULTIPLY');m.base(c,.50);m.l(m.mix(ed,(met,)*3,(.8,)*3),m.p.inputs['Metallic']);h_=ma('SUBTRACT',ma('MULTIPLY',b,.22),ma('MULTIPLY',tot,1.));m.bump(h_,.55,.010);return m.m
    return mt('pt%s%g%g%s%g'%(h,sucio_,hol,raya,lin),f)
def HIE(h='2c2f33',r=.42,hol=0.): return PINT(h,.28,hol,None,9.,.75) if hol else MET(h,r)
def hul(P,mat,b=.022,seg=2,loc=(0,0,0),rot=(0,0,0)):
    """bloque convexo por puntos, con canto suavizado"""
    me=bpy.data.meshes.new('hu%d'%next(mar._ct));bm=bmesh.new();[bm.verts.new(p) for p in P];r=bmesh.ops.convex_hull(bm,input=bm.verts);bmesh.ops.delete(bm,geom=list({v for v in r['geom_interior']+r['geom_unused'] if isinstance(v,bmesh.types.BMVert)}),context='VERTS');bmesh.ops.dissolve_limit(bm,angle_limit=.03,verts=bm.verts,edges=bm.edges);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free();o=link(me,mat);m=o.modifiers.new('b','BEVEL');m.width=b;m.segments=seg;m.limit_method='ANGLE';m.angle_limit=.35;m.harden_normals=False;o.location=loc;o.rotation_euler=rot;return o
def rec(w,d,z,cx=0,cy=0,ch=.22):
    """rectangulo con esquinas cortadas"""
    k=min(w,d)*ch;w,d=w/2,d/2;return [(cx+x,cy+y,z) for x,y in((-w+k,-d),(w-k,-d),(w,-d+k),(w,d-k),(w-k,d),(-w+k,d),(-w,d-k),(-w,-d+k))]
def tro(z0,z1,a,b,mat,ca=(0,0),cb=(0,0),ch=.22,bi=.022,**k): return hul(rec(*a,z0,*ca,ch)+rec(*b,z1,*cb,ch),mat,bi,**k)
def eje(p,r,l,mat,ax='x',seg=36): return cyl(r,l,mat,p,{'x':(0,PI/2,0),'y':(PI/2,0,0),'z':(0,0,0)}[ax],seg=seg)
def pis(p,q,r,m1,m2):
    p,q=V3(*p),V3(*q);m=p+(q-p)*.55;soga([tuple(p),tuple(m)],r,m1,lados=14);soga([tuple(m),tuple(q)],r*.58,m2,lados=12);[ico(r*1.25,3,m1,tuple(x)) for x in(p,q)]
def rej(c,w,d,n,mat,h=.03,ax='x'):
    """rejilla de ventilacion"""
    for i in range(n): u=((i+.5)/n-.5);box('re',(w/n*.55 if ax=='x' else w),(d if ax=='x' else d/n*.55),h,(c[0]+(u*w if ax=='x' else 0),c[1]+(u*d if ax=='y' else 0),c[2]),mat,(0,0,0),.004)
def tor(ps,r,mat): [cyl(r,r*.7,mat,p,seg=6) for p in ps]
AN=[None,None]   # [modo, tiempo 0..1] y el robot que se esta armando
def kf(t,K):
    """valor entre cuadros clave [(t,v)...], con entrada y salida suaves"""
    for (a,u),(b,v) in zip(K[:-1],K[1:]):
        if t<=b: q=(t-a)/max(1e-6,b-a);q=min(1,max(0,q));q=q*q*(3-2*q);return u+(v-u)*q
    return K[-1][1]
class Rob:
    def __init__(s,c1,c2,luz,roto=0,g=1.):
        h=.75 if roto else 0.;s.r=roto;s.h=h;s.A=PINT(c1,.42,h);s.B=PINT(c2,.40,h);s.D=HIE('2b2e32',.42,h);s.N=HIE('17191b',.5,h);s.P=HIE('8d9296',.25,0);s.C=PINT('4c5038',.4,h);s.am=PINT('b98a1e',.35,h);s.L=mt('off',lambda:colmat2('1a0c0a')) if roto else FUE(luz,1.4);s.g=g;s.c1,s.c2=c1,c2;s.pies=[];s.m={-1:[0]*4,1:[0]*4};s.rec={-1:0.,1:0.};s.tw=(0.,0.,0.);s.fl={};s.marcas={};AN[1]=s;s.modo,s.t=AN[0] or ('c',0.)
        if s.modo=='c' and AN[0]: c=math.cos(TA*s.t);d=math.sin(TA*s.t);s.m={-1:[-7*c+7,0,0,-3*c+3],1:[7*c-7,0,0,3*c-3]};s.tw=(-4.*d,.035*d,.02*math.sin(2*TA*s.t))
    def marca(s,n,p,r=.2):
        o=bpy.data.objects.new('mk%d'%next(mar._ct),None);bpy.context.scene.collection.objects.link(o);o.location=p;s.marcas[n]=(o,r)
    def anda(s,de,at,x,y,z,**k):
        """las dos piernas segun el paso: de = pose adelante, at = pose atras (cadera, afuera, giro, rodilla, tobillo)"""
        for sd,f in((-1,0.),(1,.5)):
            p=(s.t+f)%1 if s.modo=='c' else f;de_,at_=np.array(de,float),np.array(at,float)
            if p<.5: v=de_+(at_-de_)*(p/.5)
            else: u=(p-.5)/.5;q=u*u*(3-2*u);v=at_+(de_-at_)*q;al=math.sin(PI*u);v=v+np.array([12,0,0,26 if not k.get('inv') else -20,-14])*al
            s.pies.append(s.pierna(sd,(sd*x,y,z),tuple(v[:3]),v[3],v[4],**k))
    def luz(s,p,r,e=(1,1,.6)): ico(r*1.35,3,s.N,p,None,e);ico(r,4,s.L,tuple(V3(*p)+[0,0,r*.25]),None,e)
    def misiles(s,nx,ny,p=.15,l=.42,tapa=1):
        """caja de misiles: bocas hacia +y, se ven desde arriba las tapas"""
        w,h=nx*p+.07,ny*p+.07;hul(rec(w,l,-h/2,0,0,.10)+rec(w,l,h/2,0,0,.10),s.C,.018)
        for i in range(nx):
            for j in range(ny): x,z=(i-(nx-1)/2)*p,(j-(ny-1)/2)*p;eje((x,l/2+.005,z),p*.40,.03,s.N,'y',24);cyl(p*.28,.05,mt('ojv',lambda:colmat2('7a2418')),(x,l/2+.015,z),(-PI/2,0,0),r2=.01,seg=18)
        for i in range(nx): x=(i-(nx-1)/2)*p;box('tp',p*.80,l*.62,.020,(x,-.02,h/2+.008),s.C,(0,0,0),.012);box('ta',p*.12,l*.34,.012,(x,-.02,h/2+.024),mt('ojv',lambda:colmat2('7a2418')),(0,0,.5),.003)
        [box('fl',w+.03,.04,h+.03,(0,y,0),s.D,(0,0,0),.008) for y in(-l*.36,l*.40)]
    def mano(s,sd,ab=.35,e=1.):
        def f():
            box('pa',.20,.12,.20,(0,0,-.12),s.D,(0,0,0),.025);box('pd',.16,.04,.15,(0,-.07,-.12),s.B,(0,0,0),.015)
            for i in range(4):
                x=(i-1.5)*.056
                def d(): box('d1',.046,.052,.11,(0,0,-.055),s.D,(0,0,0),.012);eje((0,0,-.11),.026,.050,s.P,'x',14);grupo_r(lambda:(box('d2',.042,.046,.09,(0,0,-.05),s.D,(0,0,0),.012),grupo_r(lambda:box('d3',.038,.040,.07,(0,0,-.04),s.N,(0,0,0),.012),(0,0,-.095),(ab*1.1,0,0))),(0,0,-.11),(ab*1.3,0,0))
                grupo_r(d,(x,.02,-.22),(ab*.6,0,(i-1.5)*.05))
            grupo_r(lambda:(box('p1',.05,.055,.10,(0,0,-.05),s.D,(0,0,0),.012),grupo_r(lambda:box('p2',.044,.045,.08,(0,0,-.04),s.N,(0,0,0),.012),(0,0,-.10),(ab,0,0))),(-sd*.11,.04,-.10),(ab*.8,-sd*.7,0))
        grupo_r(f,(0,0,0),(0,0,0)).scale=(e,)*3
    def brazo(s,sd,p,hom,codo,hombro,ante,arma=None,mano=1,k=1.,mu=(0,0,0),ab=.35):
        """hom=(adelante,afuera,giro) codo=doblez"""
        m=s.m[sd];hom=(hom[0]+m[0],hom[1]+m[1],hom[2]+m[2]);codo=codo+m[3]
        def f():
            eje((0,0,0),.20*k,.34*k,s.D);eje((sd*.02,0,0),.13*k,.40*k,s.P);box('b',.22*k,.24*k,.56,(0,0,-.32),s.D,(0,0,0),.03);tro(-.52,-.14,(.30*k,.33*k),(.36*k,.40*k),s.A,(sd*.03,0),(sd*.04,0));hombro(sd,k);pis((-sd*.10*k,-.15*k,-.10),(-sd*.08*k,-.14*k,-.55),.028,s.N,s.P)
            def a():
                eje((0,0,0),.155*k,.32*k,s.D);eje((0,0,0),.085*k,.37*k,s.P);ante(sd,k);eje((0,0,-.86),.095*k,.10,s.P,'z')
                if mano: grupo_r(lambda:s.mano(sd,ab,1.12*k),(0,0,-.88),mu)
                if arma: arma(sd)
            grupo_r(a,(0,0,-.62),(rad(codo),0,0))
        return grupo_r(f,p,(rad(hom[0]),rad(-sd*hom[1]),rad(sd*hom[2])))
    def ante1(s,sd,k):
        tro(-.80,-.10,(.27*k,.30*k),(.36*k,.42*k),s.B,(0,0),(0,-.02));tro(-.66,-.16,(.07,.26*k),(.10,.36*k),s.A,(sd*.17*k,0),(sd*.20*k,-.01));box('rj',.18*k,.03,.22,(0,.205*k,-.36),s.N,(0,0,0),.01);[box('r',.16*k,.022,.020,(0,.222*k,-.29-.05*i),s.D,(0,0,0),.004) for i in range(4)];pis((-sd*.17*k,-.10,-.12),(-sd*.13*k,-.08,-.78),.024,s.N,s.P);s.luz((sd*.255*k,.02,-.24),.022,(.5,1,1))
    def pierna(s,sd,p,cad,rod,tob,k=1.,inv=0,lt=.85,ls=.90,pie=None,rodi=1):
        """cad=(adelante,afuera,giro) rod=doblez hacia atras"""
        def f():
            eje((0,0,0),.215*k,.36*k,s.D);eje((0,0,0),.12*k,.44*k,s.P);box('fe',.24*k,.26*k,lt,(0,0,-lt/2),s.D,(0,0,0),.03);tro(-lt*.86,.10,(.36*k,.40*k),(.46*k,.54*k),s.A,(sd*.03,.02),(sd*.05,0));tro(-lt*.70,-.02,(.05,.30*k),(.07,.40*k),s.B,(sd*.24*k,0),(sd*.29*k,0));pis((-sd*.10*k,-.24*k,-.15),(-sd*.08*k,-.19*k,-lt+.02),.034,s.N,s.P);box('ba',.30*k,.045,.07,(sd*.03,.262*k,-.14),s.am,(0,0,0),.008)
            def a():
                eje((0,0,0),.165*k,.36*k,s.D);eje((0,0,0),.09*k,.42*k,s.P);box('ti',.20*k,.20*k,ls,(0,0,-ls/2),s.D,(0,0,0),.03)
                if rodi: hul(rec(.30*k,.10,-.20,0,.17*k)+rec(.24*k,.07,.20,0,.15*k)+rec(.30*k,.09,.05,0,.215*k),s.B,.02)
                tro(-ls*.94,-.16,(.40*k,.48*k),(.32*k,.36*k),s.A,(0,.02),(0,.01));tro(-ls*.84,-.24,(.05,.34*k),(.05,.26*k),s.B,(sd*.215*k,0),(sd*.18*k,0));[pis((q*.12*k,-.20*k,-.20),(q*.14*k,-.24*k,-ls+.05),.028,s.N,s.P) for q in(-1,1)];[box('ve',.20*k,.03,.022,(0,.255*k,-ls*.62-.05*i),s.N,(rad(8),0,0),.004) for i in range(4)]
                grupo_r(lambda:(pie or s.pie1)(sd,k),(0,0,-ls),(rad(tob),0,0))
            grupo_r(a,(0,0,-lt),(rad(-rod*(-1 if inv else 1)),0,0))
        return grupo_r(f,p,(rad(cad[0]),rad(-sd*cad[1]),rad(-sd*cad[2])))
    def pie1(s,sd,k):
        eje((0,0,0),.12*k,.34*k,s.P);tro(-.20,.04,(.36*k,.44*k),(.24*k,.26*k),s.D)
        for a,l in((-.36,.46),(0,.52),(.36,.46)): grupo_r(lambda:(hul([(x,y,z) for x in(-.075*k,.075*k) for y,z in((0,-.22),(0,-.06),(l*.55,-.22),(l*.45,-.08))],s.A,.018),hul([(x*q,y,z) for x in(-.065*k,.065*k) for y,z,q in((l*.5,-.23,1),(l*.5,-.12,1),(l*k*.92,-.23,.78),(l*k*.84,-.17,.74))],s.N,.012),eje((0,l*.5,-.15),.045,.17*k,s.P)),(0,.12*k,0),(0,0,-a*sd*0-a))
        [grupo_r(lambda:(hul([(x,y,z) for x in(-.07*k,.07*k) for y,z in((0,-.22),(0,-.06),(-.30*k,-.22),(-.22*k,-.12))],s.B,.016),),(q*.08*k,-.14*k,0),(0,0,q*.35)) for q in(-1,1)]
    # ---------- hombros, antebrazos y armas ----------
    def hom_placa(s,sd,k):
        """hombrera de tres placas"""
        hul(rec(.44*k,.62*k,-.16,sd*.17)+rec(.30*k,.46*k,.24,sd*.06),s.A,.03);hul(rec(.10,.50*k,-.30,sd*.40*k)+rec(.10,.40*k,-.02,sd*.36*k),s.B,.02);box('fr',.20*k,.42*k,.014,(sd*.06,0,.245),s.D,(0,0,0),.01);tor([(sd*(.06+.07*x),.17*k*y,.255) for x in(-1,1) for y in(-1,1)],.017,s.P)
    def hom_redondo(s,sd,k):
        T,A=np.meshgrid(np.linspace(0,1,30),np.linspace(0,TA,60),indexing='ij');r=.36*k*np.sin(T*PI/2);grid(sd*.08+r*np.cos(A),r*np.sin(A)*1.05,-.12+.36*k*np.cos(T*PI/2),np.ones((*T.shape,3)),s.A);aro(sd*.08,0,-.12,.36*k,.03,s.D);cyl(.10*k,.03,s.B,(sd*.08,0,.235*k),seg=30);tor([(sd*.08+.24*k*math.cos(a),.24*k*math.sin(a),.155*k) for a in np.arange(6)*TA/6],.018,s.P)
    def ante_gr(s,sd,k):
        s.ante1(sd,k*1.12);[eje((q*.09*k,-.22*k,-.40),.05*k,.5,s.N,'z',20) for q in(-1,1)];hul(rec(.42*k,.22*k,-.86)+rec(.38*k,.20*k,-.74),s.am,.015)
    def rifle(s,sd):
        def f():
            box('c',.17,.95,.24,(0,.05,0),s.D,(0,0,0),.025);hul(rec(.21,.55,-.06,0,.0)+rec(.13,.42,.17,0,.0),s.C,.02);eje((0,.85,.02),.055,.75,s.N,'y',24);eje((0,1.18,.02),.085,.20,s.D,'y',24);[eje((0,.62+.09*i,.02),.072,.035,s.P,'y',24) for i in range(4)];box('mi',.07,.26,.07,(0,.02,.21),s.N,(0,0,0),.012);box('ca',.13,.22,.34,(0,.12,-.24),s.N,(.15,0,0),.02);box('cu',.13,.36,.22,(0,-.58,-.03),s.C,(0,0,0),.03);eje((sd*.15,.18,.02),.12,.16,s.C,'y',26);s.marca('r%d'%sd,(0,1.30,.02),.26)
        return lambda:grupo_r(f,(0,-s.rec[sd],0),(0,0,0))
    def canon(s,l=1.5,r=.10,n=1,sd=1):
        def tu():
            for i in range(n): x=(i-(n-1)/2)*r*2.3;eje((x,l*.35,0),r,l*.7,s.D,'y',30);eje((x,l*.78,0),r*.72,l*.5,s.N,'y',26);eje((x,l*1.02,0),r*1.15,.17,s.D,'y',26);[eje((x,l*(.30+.11*j),0),r*1.13,.03,s.P,'y',26) for j in range(3)];eje((x,l*1.02+.09,0),r*.6,.01,NEG(),'y',20);s.marca('c%d%d'%(sd,i),(x,l*1.02+.12,0),r*2.6)
        def f():
            hul(rec(.36,.62,-.17,0,-.05)+rec(.24,.50,.19,0,-.08),s.B,.025);grupo_r(tu,(0,-s.rec[sd],0),(0,0,0))
            box('re',.20,.20,.03,(0,-.20,.20),s.N,(0,0,0),.006);[box('r',.18,.016,.02,(0,-.27+.035*i,.215),s.P,(0,0,0),.003) for i in range(5)];s.luz((.10,.10,.17),.020)
        return f
    def gatling(s):
        def f():
            hul(rec(.34,.60,-.17,0,-.12)+rec(.24,.46,.19,0,-.14),s.B,.025);[eje((.085*math.cos(a),.50,.085*math.sin(a)),.034,.85,s.N,'y',16) for a in np.arange(6)*TA/6];[eje((0,y,0),.135,.05,s.D,'y',30) for y in(.22,.55,.90)];eje((.23,-.12,.0),.17,.24,s.C,'x',34)
        return f
    def espada(s,l=2.1):
        def f():
            P=[(-.10,.0),(-.115,l*.72),(.02,l),(.11,l*.78),(.10,0)];o=hoja_m(P,s,l);box('g',.40,.12,.13,(0,-.04,0),s.D,(0,0,0),.025);eje((0,-.28,0),.045,.42,s.N,'y',18);box('n',.12,.34,.10,(0,.16,0),s.B,(0,0,0),.02);[eje((0,-.14-.07*i,0),.052,.02,s.P,'y',18) for i in range(5)];eje((0,-.50,0),.06,.07,s.D,'y',18);s.marca('p0',(0,.35,0));s.marca('p1',(0,l,0))
        return f
def hoja_m(P,s,l):
    ext(Polygon(P),-.03,.03,s.D,.018);G=Polygon(P).buffer(-.035);ext(G,-.02,.045,PINT('7b8084',.15,s.h,None,9.,.9),.02);ext(Polygon([(.055,.25),(.045,l*.80),(.075,l*.78),(.085,.25)]),.02,.052,s.L if not s.r else s.N,.004)
def placas(s,Q,z,m,b=.012,h=.03):
    for P in Q: ext(Polygon(P).buffer(0),z,z+h,m,b)
def det(s,P,z,seed=1,n=7,ev=(),num=None,np_=None,g=0,rot=PI/2*0):
    """detalle de una cara plana de arriba: placas finas, pernos, manijas, franjas de peligro y numero"""
    q=np.random.default_rng(seed);G=Polygon(P).buffer(-.03);oc=[rect(*e) for e in ev];mi=lambda a:affinity.scale(a,-1,1,origin=(0,0));a,b,c,d=G.bounds;k=t=0
    while k<n and t<400:
        t+=1;w,h=q.uniform(.09,.26),q.uniform(.07,.22);x,y=q.uniform(max(0.,a),c),q.uniform(b,d);p=rect(x-w/2,y-h/2,x+w/2,y+h/2)
        if not G.contains(p) or any(p.buffer(.012).intersects(o) for o in oc) or (x-w/2<.012 and x-w/2>-.9 and abs(x)>.001): continue
        v=q.integers(4);m=(s.A,s.A,s.B,s.D)[v]
        for e in(p,mi(p)):
            ch=min(w,h)*.22;f=e.buffer(-ch).buffer(ch,quad_segs=1);ext(f,z,z+(.012,.018,.014,.010)[v],m,.005);x0,y0,x1,y1=e.bounds
            if v<3: tor([(X,Y,z+.022) for X in(x0+.022,x1-.022) for Y in(y0+.022,y1-.022)],.0075,s.P)
            else: [box('l',(x1-x0)*.78,.010,.012,((x0+x1)/2,y0+(y1-y0)*(.2+.15*i),z+.014),s.N,(0,0,0),.003) for i in range(5)]
        oc+=[p,mi(p)];k+=1
    if num:
        bpy.ops.object.text_add(location=(*np_,z+.0225));o=bpy.context.object;o.data.body=num;o.data.size=.20;o.data.extrude=.0012;o.data.align_x='CENTER';o.data.align_y='CENTER';o.rotation_euler=(0,0,g);o.data.materials.append(PINT('c9c4b4',.55,0,None,9.))
def franja(p,w,h,g=0,z=None):
    """franja amarilla y negra pintada en una placa"""
    n=max(3,int(w/.07));R_=rect(-w/2,-h/2,w/2,h/2)
    def f():
        ext(R_,0,.008,PINT('b08a22',.5,0,None,9.),.003)
        for i in range(-1,n+1): x=-w/2+(i+.5)*w/n;b=Polygon([(x-w/n*.25-h/2,-h/2),(x+w/n*.25-h/2,-h/2),(x+w/n*.25+h/2,h/2),(x-w/n*.25+h/2,h/2)]).intersection(R_);b.area>1e-5 and ext(b,.004,.0095,PINT('17181a',.4,0,None,9.),.001)
    grupo_r(f,p,(0,0,g))
# ================= modelos =================
def asalto(R,c1='4c5230',c2='2e3230',luz='ffb040'):
    """blindado de asalto: casco ancho en cuna, dos cajas de misiles y rifle"""
    s=Rob(c1,c2,luz)
    if s.modo=='a': # rafaga de rifle
        t=s.t;n=int(round(t*10));s.m[1]=[kf(t,[(0,0),(.15,6),(.8,6),(1,0)]),0,kf(t,[(0,0),(.15,-5),(.8,-5),(1,0)]),0];s.tw=(kf(t,[(0,0),(.15,4),(.8,4),(1,0)]),0,0);s.rec[1]={2:.13,3:.05,4:.13,5:.05,6:.13,7:.05}.get(n,0.)
        if n in(2,4,6): s.fl={'r1':('ffb040',1.)}
    s.anda((62,6,-2,44,-18),(-12,11,5,36,48),.39,.02,2.02)
    tro(1.78,2.16,(.78,.56),(.92,.66),s.B);hul([(x,y,z) for x in(-.16,.16) for y,z in((.30,1.62),(.36,2.05),(.12,1.60))],s.A,.02);eje((0,0,2.28),.36,.28,s.D,'z',48);[tubo([(q*.30,-.18,2.12),(q*.40,-.26,2.28),(q*.30,-.20,2.46)],.035,s.N) for q in(-1,1)]
    W=[(-.66,-.60),(.66,-.60),(.74,-.10),(.58,.52),(.26,.74),(-.26,.74),(-.58,.52),(-.74,-.10)];w2=[(-.50,-.52),(.50,-.52),(.55,-.08),(.40,.30),(.20,.42),(-.20,.42),(-.40,.30),(-.55,-.08)]
    hul([(x*.72,y*.72,2.38) for x,y in W]+[(x,y,2.74) for x,y in W]+[(x*.99,y*.98,2.92) for x,y in W],s.B,.03);hul([(x*.97,y*.95,2.88) for x,y in W]+[(x,y,3.20) for x,y in w2],s.A,.03)
    hul([(x,y,z) for q in(-1,1) for x,y,z in((q*.17,.44,3.20),(q*.24,.71,2.95),(q*.20,.70,2.90),(q*.12,.34,3.215))],mt('vid',lambda:VID('0c1c24',.98)),.012);[hul([(q*x,y,z) for x,y,z in((.24,.42,3.21),(.30,.67,2.97),(.36,.62,2.96),(.29,.38,3.215),(.24,.42,3.16),(.30,.66,2.90))],s.am,.010) for q in(-1,1)];[s.luz((q*.44,.56,2.965),.034) for q in(-1,1)]
    cyl(.215,.05,s.D,(0,.02,3.215),seg=48);cyl(.17,.05,s.A,(0,.02,3.25),seg=44);aro(0,.02,3.262,.19,.013,s.P);box('as',.16,.03,.03,(0,.02,3.30),s.P,(0,0,0),.01);tor([(.195*math.cos(a),.02+.195*math.sin(a),3.245) for a in np.arange(8)*TA/8],.012,s.P)
    for q in(-1,1): rej((q*.32,-.22,3.205),.20,.42,6,s.N,ax='y');box('mr',.25,.47,.02,(q*.32,-.22,3.195),s.D,(0,0,0),.015)
    placas(s,[[(-.13,-.50),(.13,-.50),(.13,-.26),(-.13,-.26)]],3.19,s.B);[tor([(q*.09,-.46,3.225),(q*.09,-.30,3.225)],.012,s.P) for q in(-1,1)]
    hul(rec(.80,.36,2.42,0,-.70)+rec(.66,.30,3.04,0,-.68),s.B,.03);[(cyl(.10,.42,s.N,(q*.22,-.72,3.06),seg=30),aro(q*.22,-.72,3.27,.10,.014,s.P),cyl(.075,.01,NEG(),(q*.22,-.72,3.265),seg=24)) for q in(-1,1)];soga([(.44,-.50,3.18),(.46,-.54,3.60)],.010,s.N,lados=6);soga([(.50,-.44,3.15),(.51,-.47,3.42)],.008,s.N,lados=6)
    det(s,w2,3.20,3,5,ev=[(-.24,-.22,.24,.26),(.18,-.47,.46,.03),(-.14,-.51,.14,-.25),(.12,.30,.4,.5)],num='07',np_=(-.40,.17));franja((0,-.565,3.045),.60,.05)
    for q in(-1,1):
        eje((q*.80,-.02,2.84),.17,.26,s.D);grupo_r(lambda:(s.misiles(3,2,.155,.50),),(q*.98,-.12,3.36),(rad(6),0,0));box('so',.12,.18,.22,(q*.92,-.12,3.14),s.D,(0,0,0),.02)
    s.brazo(-1,(-1.02,-.02,2.80),(28,20,0),62,s.hom_placa,s.ante1,mu=(rad(-8),0,rad(20)),ab=.7);s.brazo(1,(1.02,-.02,2.80),(20,14,0),74,s.hom_placa,s.ante1,arma=lambda sd:grupo_r(s.rifle(sd),(0,.10,-1.00),(rad(-92),0,0)),mu=(0,0,0),ab=1.1)
def artillero(R,c1='8b8f90',c2='34424c',luz='ff5030'):
    """plataforma de cuatro patas con dos canones largos"""
    s=Rob(c1,c2,luz)
    if s.modo=='a': # un canon y luego el otro
        n=int(round(s.t*10));s.rec={-1:{2:.55,3:.42,4:.28,5:.15,6:.05}.get(n,0.),1:{5:.55,6:.42,7:.28,8:.15,9:.05}.get(n,0.)};s.tw=(0,0,-.05*(n in(2,3,5,6)))
        s.fl={2:{'c-10':('ff9a30',1.5)},3:{'c-10':('humo',1.)},4:{'c-10':('humo',.6)},5:{'c10':('ff9a30',1.5),'c-10':('humo',.3)},6:{'c10':('humo',1.)},7:{'c10':('humo',.6)},8:{'c10':('humo',.3)}}.get(n,{})
    for i_,a in enumerate((45,135,225,315)):
        p_=(s.t+.5*(i_%2))%1 if s.modo=='c' else 0.;z_=-1 if a in(135,225) else 1;w_=(1-4*p_ if p_<.5 else -1+4*(p_-.5));w_=0. if s.modo=='a' else w_-0;lv=math.sin(PI*(p_-.5)/.5) if p_>.5 else 0.;a=a+z_*13*w_
        def f():
            eje((0,0,0),.20,.34,s.D);grupo_r(lambda:(tro(-.86,.10,(.32,.34),(.44,.48),s.A,(0,.02)),tro(-.70,-.05,(.20,.06),(.26,.06),s.B,(0,.20),(0,.27)),box('n',.20,.22,.9,(0,0,-.45),s.D,(0,0,0),.03),grupo_r(lambda:(eje((0,0,0),.16,.40,s.D),eje((0,0,0),.09,.46,s.P),tro(-1.12,-.10,(.22,.26),(.36,.42),s.A,(0,.0)),tro(-.80,-.14,(.18,.05),(.24,.05),s.am,(0,.16),(0,.22)),grupo_r(lambda:(cyl(.24,.10,s.D,(0,0,-.03),seg=8,smooth=False,r2=.16),[grupo_r(lambda:hul([(x,y,z) for x in(-.08,.08) for y,z in((.10,-.09),(.10,.05),(.36,-.09),(.30,-.02))],s.N,.014),(0,0,0),(0,0,b)) for b in np.arange(4)*PI/2]),(0,0,-1.18),(rad(-14),0,0))),(0,0,-.86),(rad(-88),0,0))),(0,.08,0),(rad(102),0,0))
        s.pies.append(grupo_r(f,(.50*math.cos(rad(a)),.50*math.sin(rad(a)),1.42),(rad(14*lv),0,rad(a-90))))
    W=rec(1.30,1.50,1.10,0,0,.30);hul([(x*.7,y*.7,1.10) for x,y,_ in W]+[(x,y,1.36) for x,y,_ in W]+[(x*.86,y*.86,1.62) for x,y,_ in W],s.B,.03);cyl(.50,.14,s.D,(0,0,1.68),seg=60);aro(0,0,1.74,.50,.025,s.P);[tor([(.44*math.cos(a),.44*math.sin(a),1.76)],.016,s.P) for a in np.arange(18)*TA/18];[s.luz((x,y,1.60),.028) for x in(-.42,.42) for y in(-.52,.52)]
    T=[(-.40,-.62),(.40,-.62),(.50,-.20),(.42,.34),(.20,.60),(-.20,.60),(-.42,.34),(-.50,-.20)];hul([(x,y,1.80) for x,y in T]+[(x*1.02,y,2.02) for x,y in T]+[(x*.78,y*.80,2.28) for x,y in T],s.A,.03);hul([(q*x,y,z) for q in(-1,1) for x,y,z in((.12,.40,2.24),(.17,.56,2.06),(.12,.30,2.30))],mt('vid',lambda:VID('2a0a06',.98)),.012);[s.luz((q*.22,.40,2.18),.026) for q in(-1,1)]
    cyl(.14,.05,s.D,(-.14,-.02,2.29),seg=36);cyl(.11,.05,s.B,(-.14,-.02,2.32),seg=36);rej((0,-.34,2.28),.40,.22,8,s.N);grupo_r(lambda:(cyl(.06,.14,s.D,(0,0,.05),seg=24),torreta(0,0,.10,PI/2,.55)),(.17,.02,2.28),(0,0,0))
    det(s,[(x*.78,y*.80) for x,y in T],2.28,5,6,ev=[(-.30,-.18,-.0,.14),(-.22,-.47,.22,-.21),(.05,-.2,.40,.30)],num='14',np_=(-.20,.28));franja((0,.67,1.625),.70,.07);franja((0,-.67,1.625),.70,.07)
    for q in(-1,1):
        eje((q*.58,-.05,2.06),.20,.30,s.D);eje((q*.58,-.05,2.06),.11,.36,s.P);grupo_r(s.canon(1.75,.115,1,q),(q*.86,-.02,2.10),(rad(3),0,0));hul(rec(.30,.34,1.94,q*.86,-.56)+rec(.24,.28,2.24,q*.86,-.56),s.C,.02);[box('mu',.05,.20,.02,(q*.86+.07*(i-1),-.56,2.25),s.am,(0,0,0),.004) for i in range(3)]
def explorador(R,c1='a8a393',c2='1f5558',luz='60ffd0'):
    """ligero, piernas de ave, alas de sensores y dos canones chicos"""
    s=Rob(c1,c2,luz)
    if s.modo=='a': # canones ligeros alternados
        n=int(round(s.t*10));o=1 if n%2 else -1;s.m={q:[kf(s.t,[(0,0),(.1,8),(.9,8),(1,0)]),0,kf(s.t,[(0,0),(.1,4),(.9,4),(1,0)]),0] for q in(-1,1)}
        if 1<=n<=8: s.rec[o]=.10;s.fl={('c%d%d'%(o,(n//2)%2)):('60ffd0' if c1!='2f3336' else 'ffa040',.95)}
    s.anda((10,14,6,44,-54),(-62,16,6,66,-4),.32,.02,1.92,k=.82,inv=1,lt=.80,ls=.95,rodi=0)
    tro(1.74,2.06,(.56,.46),(.66,.52),s.D);eje((0,0,2.16),.24,.20,s.D,'z',40)
    H=[(-.18,-.72),(.18,-.72),(.40,-.42),(.44,.05),(.26,.62),(.10,.98),(-.10,.98),(-.26,.62),(-.44,.05),(-.40,-.42)];hul([(x*.6,y*.75,2.20) for x,y in H]+[(x,y,2.42) for x,y in H]+[(x*.98,y*.98,2.50) for x,y in H],s.B,.025);hul([(x*.96,y*.96,2.48) for x,y in H]+[(x*.55,y*.62-.06,2.80) for x,y in H],s.A,.03)
    hul([(q*x,y,z) for q in(-1,1) for x,y,z in((.055,.88,2.56),(.18,.52,2.70),(.17,.20,2.845),(.10,.06,2.86),(.05,.86,2.50),(.12,.10,2.75))],mt('vid2',lambda:VID('0a2a30',.98)),.014);box('nr',.02,.70,.02,(0,.50,2.775),s.A,(-.42,0,0),.004);s.luz((0,.93,2.47),.030);[s.luz((q*.27,.52,2.53),.022) for q in(-1,1)]
    [tro(2.44,2.66,(.24,.62),(.18,.46),s.A,(q*.46,-.16),(q*.44,-.18)) for q in(-1,1)];[(eje((q*.45,.22,2.54),.075,.12,s.N,'y',24),eje((q*.45,-.50,2.54),.085,.12,s.D,'y',24),eje((q*.45,-.57,2.54),.06,.01,s.L,'y',24)) for q in(-1,1)]
    for q in(-1,1): grupo_r(lambda:(hul([(x,y,z) for x,y in((0,-.12),(0,.14),(q*.62,-.20),(q*.62,-.06),(q*.70,-.30)) for z in(-.012,.018)],s.B,.008),hul([(x,y,z) for x,y in((q*.05,-.06),(q*.05,.07),(q*.50,-.14),(q*.50,-.05)) for z in(.01,.030)],s.A,.006)),(q*.22,-.56,2.68),(0,rad(-q*16),rad(-q*14)))
    rej((0,-.38,2.66),.24,.26,6,s.N,ax='y');cyl(.10,.10,s.D,(0,-.16,2.80),seg=30);grupo_r(lambda:disco(0,0,0,.17),(0,-.16,2.86),(0,0,0));soga([(.12,-.55,2.6),(.14,-.62,3.0)],.008,s.N,lados=6)
    [franja((q*.45,-.17,2.662),.05,.30,0) for q in(-1,1)];[tor([(q*.45+x,-.17+y,2.665) for x in(-.06,.06) for y in(-.19,.19)],.011,s.P) for q in(-1,1)];det(s,[(-.24,-.50),(.24,-.50),(.24,.02),(-.24,.02)],2.80,4,2,ev=[(-.19,-.35,.19,.02)])
    for q in(-1,1): eje((q*.50,.05,2.40),.13,.22,s.D);s.brazo(q,(q*.70,.05,2.42),(34,18,0),62,lambda sd,k:hul(rec(.24*k,.44*k,-.12,sd*.08)+rec(.14*k,.30*k,.14,sd*.03),s.B,.02),s.ante1,arma=lambda sd:grupo_r(s.canon(.95,.06,2,sd),(0,.02,-.78),(rad(-90),0,0)),mano=0,k=.74)
def demoledor(R,c1='6b2517',c2='333437',luz='ffd040'):
    """pesado de demolicion: punos hidraulicos enormes y chimeneas"""
    s=Rob(c1,c2,luz)
    if s.modo=='a': # punetazo derecho con todo el cuerpo
        t=s.t;s.m[1]=[kf(t,[(0,0),(.25,-62),(.45,42),(.62,42),(1,0)]),kf(t,[(0,0),(.25,10),(.45,-6),(.62,-6),(1,0)]),kf(t,[(0,0),(.25,14),(.45,-14),(.62,-14),(1,0)]),kf(t,[(0,0),(.25,54),(.45,-36),(.62,-36),(1,0)])];s.m[-1]=[kf(t,[(0,0),(.25,14),(.45,-34),(.62,-34),(1,0)]),0,0,kf(t,[(0,0),(.45,26),(.62,26),(1,0)])];s.tw=(kf(t,[(0,0),(.25,-22),(.45,26),(.62,26),(1,0)]),0,kf(t,[(0,0),(.25,-.10),(.45,.28),(.62,.28),(1,0)]))
    s.anda((66,6,2,42,-24),(-4,11,5,30,34),.48,.09,1.78,k=1.2,lt=.74,ls=.76)
    tro(1.52,1.96,(1.06,.76),(1.20,.88),s.B);eje((0,0,2.05),.46,.24,s.D,'z',48)
    W=[(-.72,-.72),(.72,-.72),(.95,-.30),(.95,.28),(.60,.70),(-.60,.70),(-.95,.28),(-.95,-.30)];hul([(x*.72,y*.72,2.12) for x,y in W]+[(x,y,2.44) for x,y in W]+[(x,y,2.72) for x,y in W],s.B,.035);hul([(x*.97,y*.97,2.68) for x,y in W]+[(x*.74,y*.72,2.98) for x,y in W],s.A,.035)
    tro(2.62,2.98,(.46,.36),(.32,.24),s.am,(0,.70),(0,.58));box('vi',.34,.05,.07,(0,.885,2.76),s.L,(-.3,0,0),.012);[box('bj',.035,.36,.035,(x,.72,2.995),s.D,(-.33,0,0),.01) for x in(-.16,0,.16)]
    for q in(-1,1): (cyl(.13,.50,s.N,(q*.42,-.44,3.06),seg=34),aro(q*.42,-.44,3.31,.13,.02,s.P),cyl(.10,.01,NEG(),(q*.42,-.44,3.30),seg=30),cyl(.15,.05,s.D,(q*.42,-.44,3.02),seg=34));rej((q*.42,.10,2.985),.30,.40,7,s.N,ax='y');box('m',.36,.46,.02,(q*.42,.10,2.972),s.D,(0,0,0),.015)
    cyl(.18,.06,s.D,(0,-.10,2.99),seg=44);cyl(.145,.05,s.A,(0,-.10,3.025),seg=44);box('as',.13,.03,.03,(0,-.10,3.06),s.P,(0,0,0),.01);[eje((0,-.62+.0*i,2.90),.10,.44,s.C) for i in range(1)];tubo([(-.24,-.60,2.90),(-.42,-.62,2.92),(-.42,-.52,2.86)],.035,s.P);tubo([(.24,-.60,2.90),(.42,-.62,2.92),(.42,-.52,2.86)],.035,s.P)
    det(s,[(x*.74,y*.72) for x,y in W],2.98,9,7,ev=[(.23,-.15,.62,.35),(-.21,-.32,.21,.12),(.26,-.62,.6,-.27),(-.25,.25,.25,.6)],num='22',np_=(-.42,-.21));franja((0,.40,2.985),.30,.05)
    def pu(sd):
        hul(rec(.62,.66,-.94)+rec(.70,.74,-.52)+rec(.56,.60,-.40),s.B,.04);[hul([(x+sx,y,z) for sx in(-.075,.075) for y,z in((-.24,-.92),(.24,-.92),(-.20,-1.22),(.20,-1.22))],s.D,.03) for x in(-.24,-.08,.08,.24)];box('fj',.72,.10,.08,(0,.30,-.62),s.am,(0,0,0),.012);hul([(sd*-.30+sx,y,z) for sx in(-.08,.08) for y,z in((.10,-.70),(.40,-.72),(.12,-1.02),(.40,-1.0))],s.D,.03);[pis((q*.20,-.34,-.10),(q*.24,-.36,-.62),.045,s.N,s.P) for q in(-1,1)]
    for q in(-1,1): eje((q*1.02,-.02,2.56),.26,.24,s.D);s.brazo(q,(q*1.32,-.02,2.58),(30 if q<0 else 46,14,0),58 if q<0 else 40,s.hom_placa,s.ante_gr,arma=pu,mano=0,k=1.28)
def duelista(R,c1='33263f',c2='a9a59b',luz='ff40a0'):
    """rapido, para cuerpo a cuerpo: espada larga, escudo y capa de placas"""
    s=Rob(c1,c2,luz)
    if s.modo=='a': # tajo de derecha a izquierda
        t=s.t;s.m[1]=[kf(t,[(0,0),(.25,-4),(.6,18),(.75,18),(1,0)]),kf(t,[(0,0),(.25,16),(.6,-10),(1,0)]),kf(t,[(0,0),(.25,-62),(.6,62),(.75,66),(1,0)]),kf(t,[(0,0),(.25,10),(.6,-6),(1,0)])];s.m[-1]=[kf(t,[(0,0),(.5,-22),(1,0)]),0,0,0];s.tw=(kf(t,[(0,0),(.25,-24),(.6,26),(.75,26),(1,0)]),0,kf(t,[(0,0),(.25,-.06),(.55,.20),(.75,.18),(1,0)]));s.es=1 if .28<t<.72 else 0
    s.anda((66,6,-2,46,-20),(-18,14,10,30,48),.32,.02,2.04,k=.88)
    tro(1.80,2.12,(.60,.48),(.72,.56),s.D);[hul([(q*x,y,z) for x,y in((.12,.28),(.34,.26),(.38,.05)) for z in(1.72,2.10)],s.B,.02) for q in(-1,1)];eje((0,0,2.22),.27,.22,s.D,'z',44)
    W=[(-.46,-.46),(.46,-.46),(.60,-.12),(.46,.40),(.14,.62),(-.14,.62),(-.46,.40),(-.60,-.12)];hul([(x*.62,y*.7,2.28) for x,y in W]+[(x,y,2.62) for x,y in W]+[(x,y,2.74) for x,y in W],s.B,.025);hul([(x*.97,y*.95,2.72) for x,y in W]+[(x*.70,y*.62,2.98) for x,y in W],s.A,.03)
    cyl(.15,.10,s.D,(0,.08,3.00),seg=34);hul(rec(.24,.34,3.02,0,.10,.3)+rec(.14,.22,3.28,0,.06,.3),s.B,.02);box('vi',.19,.04,.045,(0,.262,3.12),s.L,(-.3,0,0),.01);[hul([(q*x,y,z) for x,y,z in((.05,.12,3.20),(.09,.10,3.10),(.05,.02,3.22),(.20,-.34,3.42),(.17,-.33,3.38))],s.am,.006) for q in(-1,1)]
    [placas(s,[[(q*.18,-.22),(q*.36,-.20),(q*.33,.12),(q*.20,.18)]],2.945,s.B) for q in(-1,1)];hul(rec(.56,.24,2.40,0,-.56)+rec(.44,.20,2.92,0,-.54),s.D,.025);[(cyl(.075,.36,s.N,(q*.15,-.60,2.86),seg=26),cyl(.055,.01,s.L,(q*.15,-.60,3.045),seg=22),aro(q*.15,-.60,3.04,.075,.012,s.P)) for q in(-1,1)]
    for i,q in enumerate((-1,1)):
        for j,(a,l) in enumerate(((14,.95),(30,.80))): grupo_r(lambda:hul([(x,y,z) for x,y in((-.10,0),(.10,0),(.13,-l*.7),(0,-l),(-.13,-l*.7)) for z in(-.012,.016)],s.A if j==0 else s.B,.008),(q*.16,-.60,2.62-.06*j),(rad(24),0,rad(q*a)))
    det(s,[(x*.70,y*.62) for x,y in W],2.98,6,5,ev=[(-.17,-.28,.17,.4),(.17,-.23,.37,.19)],num='03',np_=(0,-.235))
    for q in(-1,1): eje((q*.66,0,2.66),.15,.22,s.D)
    def esc(sd): grupo_r(lambda:(hul([(x,y,z) for x,y in((-.36,.62),(.36,.62),(.44,.20),(.30,-.52),(0,-.80),(-.30,-.52),(-.44,.20)) for z in(0,.04)]+[(x*.7,y*.75,.11) for x,y in((-.36,.62),(.36,.62),(.30,-.52),(0,-.80),(-.30,-.52))],s.A,.02),hul([(x,y,z) for x,y in((-.10,.42),(.10,.42),(.06,-.50),(-.06,-.50)) for z in(.09,.145)],s.am,.012)),(sd*.24,0,-.50),(0,rad(sd*52),0))
    s.brazo(-1,(-.86,0,2.68),(40,16,0),70,s.hom_placa,s.ante1,arma=esc,k=.84,ab=1.);s.brazo(1,(.86,0,2.68),(26,24,0),64,s.hom_placa,s.ante1,arma=lambda sd:grupo_r(s.espada(2.0),(0,.06,-.98),(rad(-78),0,rad(-24))),k=.84,ab=1.1)
def francotirador(R,c1='6f6a55',c2='23262a',luz='40ff70'):
    """tirador de largo alcance: canon enorme al hombro y escudo plegable"""
    s=Rob(c1,c2,luz)
    if s.modo=='a': # carga el riel y suelta un rayo
        n=int(round(s.t*10));s.rec[1]={5:.42,6:.34,7:.22,8:.12,9:.04}.get(n,0.);s.tw=(0,0,-{5:.12,6:.09,7:.05}.get(n,0.));s.fl={1:{'q':('carga',.35)},2:{'q':('carga',.6)},3:{'q':('carga',.85)},4:{'q':('carga',1.15)},5:{'q':('rayo',1.)},6:{'q':('humo',.9)},7:{'q':('humo',.6)},8:{'q':('humo',.3)}}.get(n,{})
    s.anda((64,5,-4,46,-18),(-14,14,10,32,46),.35,.02,2.0)
    tro(1.76,2.12,(.70,.52),(.82,.60),s.B);eje((0,0,2.24),.31,.24,s.D,'z',44);W=[(-.50,-.56),(.40,-.56),(.52,-.10),(.44,.42),(.12,.60),(-.30,.60),(-.60,.34),(-.62,-.20)];hul([(x*.68,y*.72,2.32) for x,y in W]+[(x,y,2.66) for x,y in W]+[(x,y,2.80) for x,y in W],s.B,.028);hul([(x*.97,y*.96,2.78) for x,y in W]+[(x*.76,y*.70,3.04) for x,y in W],s.A,.03)
    cyl(.17,.08,s.D,(-.16,.10,3.05),seg=36);hul(rec(.30,.34,3.06,-.16,.12,.25)+rec(.22,.24,3.24,-.16,.10,.25),s.A,.02);[(eje((-.16+x,.33,z),r,.12,s.N,'y',24),eje((-.16+x,.395,z),r*.7,.01,s.L,'y',20)) for x,z,r in((-.06,3.16,.055),(.07,3.17,.035),(.07,3.10,.030))];soga([(-.27,.02,3.2),(-.30,-.02,3.6)],.008,s.N,lados=6)
    rej((-.12,-.30,3.045),.44,.22,8,s.N);hul(rec(.70,.30,2.40,0,-.66)+rec(.56,.26,3.0,0,-.64),s.C,.028);[box('cj',.16,.20,.05,(-.18+.18*i,-.64,3.02),s.B,(0,0,0),.015) for i in range(3)]
    det(s,[(x*.76,y*.70) for x,y in W],3.04,8,5,ev=[(-.36,-.42,.12,-.18),(-.33,-.07,.33,.42)],num='31',np_=(.20,.10));franja((-.12,-.165,3.045),.40,.04)
    def rail():
        box('ri',.26,1.30,.28,(0,-.10,0),s.D,(0,0,0),.03);hul(rec(.32,1.05,-.05,0,-.15)+rec(.20,.90,.20,0,-.15),s.A,.025)
        for q in(-1,1): hul([(q*x,y,z) for x in(.05,.12) for y,z in((.50,-.09),(.50,.10),(2.15,-.05),(2.05,.06))],s.D,.015)
        for i in range(7): box('bo',.28,.07,.22,(0,.62+.20*i,0),s.B if i%2 else s.N,(0,0,0),.012)
        box('lu',.05,1.35,.03,(0,1.25,.0),s.L,(0,0,0),.006);eje((0,.05,.27),.07,.46,s.N,'y',26);eje((0,.29,.27),.055,.01,VID('1f7a5a',.95),'y',24);eje((.21,-.40,.0),.14,.26,s.C,'y',28);tubo([(.20,-.55,.05),(.24,-.80,-.05),(.0,-.90,-.25)],.04,s.N)
    eje((.62,-.05,2.82),.16,.26,s.D);box('so',.16,.26,.30,(.60,-.10,3.02),s.D,(0,0,0),.025);grupo_r(lambda:(rail(),s.marca('q',(0,2.15,0),.34)),(.62,.10-s.rec[1],3.28),(rad(2),0,rad(2)))
    s.brazo(-1,(-.92,0,2.72),(36,18,0),66,s.hom_placa,s.ante1,arma=lambda sd:grupo_r(lambda:[hul([(x+dx,y,z) for x in(-.13,.13) for y,z in((.56,0),(.56,.05),(-.60,0),(-.52,.05))],(s.A,s.B,s.A)[i],.014) for i,dx in enumerate((-.28,0,.28))],(-.26,0,-.55),(0,rad(-62),0)),ab=.6);s.brazo(1,(.96,0,2.66),(58,10,0),58,s.hom_placa,s.ante1,ab=1.)
def suelto(f,z=.20,**k):
    def g(R): s=Rob('5d6238','2e3230','ffb040');grupo_r(f(s),(0,0,z),(0,0,0))
    return g
va=lambda f,*c:(lambda R:f(R,*c))
MOD=[('asalto',asalto,('5b6064','2b2d30','ff5030')),('artillero',artillero,('6a5f42','33352c','ffb040')),('explorador',explorador,('2f3336','8a5a1c','ff9030')),('demoledor',demoledor,('a37a22','2f3032','ff5030')),('duelista',duelista,('8f9396','5a1a18','ff4030')),('francotirador',francotirador,('a3a49c','3d4a55','40c0ff'))]
# ================= animacion =================
from PIL import Image
CW,CH,NP,NA=8.4,11.4,12,11   # lienzo de cada cuadro, cuadros de caminar y de atacar
TIPO=dict(asalto='bala',artillero='canon',explorador='pulso',demoledor='golpe',duelista='tajo',francotirador='rayo')
LUZ_=dict(asalto='ffb040',artillero='ff5030',explorador='60ffd0',demoledor='ffd040',duelista='ff40a0',francotirador='40ff70')
def vivo(f):
    """arma el robot y mueve el torso aparte de las piernas"""
    def g(R):
        co=bpy.context.scene.collection.objects;n=len(co);f(R);s=AN[1];pi={o.name for o in s.pies};N=[o for o in co[n:] if o.parent is None and o.name not in pi];e=bpy.data.objects.new('tor%d'%next(mar._ct),None);co.link(e)
        for o in N: o.parent=e
        a,x,y=s.tw;e.rotation_euler=(0,0,rad(a));e.location=(x,y,0)
    return g
def puntos(w,h,mar_):
    """bocas y puntas en casillas desde el centro del cuadro: (x, y arriba, direccion, radio)"""
    bpy.context.view_layer.update();O={}
    for k,(o,r) in AN[1].marcas.items(): m=o.matrix_world;p=m.translation;d=np.array(m.col[1][:2]);d=d/(np.linalg.norm(d)+1e-6);O[k]=(p.x-(w+mar_)/2,p.y+(h+mar_)/2,d[0],d[1],r)
    return O
def brillo(im,P,fl,ppu,seed,tajo=None):
    """fogonazos, humo, carga y estela de la espada pintados sobre el cuadro"""
    h,w=im.height,im.width;y,x=np.mgrid[0:h,0:w].astype(np.float32);x=(x+.5)/ppu-w/ppu/2;y=h/ppu/2-(y+.5)/ppu;O=np.zeros((h,w,3),np.float32);q=np.random.default_rng(seed);n1=nz((h,w),ppu*.05,seed);n2=nz((h,w),ppu*.13,seed+1);luz=c_(AN[1].luzc)
    for k,(c,f) in fl.items():
        px,py,dx,dy,r=P[k];u=(x-px)*dx+(y-py)*dy;v=-(x-px)*dy+(y-py)*dx
        if c=='humo':
            A=sum(np.exp(-(((u-r*(.8+1.3*i)*(1.6-f))**2+(v-q.normal(0,r*.45))**2)/(r*(.75+.35*i))**2)) for i in range(4));A=(A*(.75+.35*n2+.12*n1)).clip(0,1)*.55*f;b=np.asarray(im,np.float32)/255.;ch=np.array([.62,.60,.58])*(.9+.10*n2[...,None]);al=A+b[...,3]*(1-A);C=(ch*A[...,None]+b[...,:3]*(b[...,3]*(1-A))[...,None])/np.maximum(al,1e-4)[...,None];im=Image.fromarray((np.dstack([C,al]).clip(0,1)*255).astype(np.uint8));continue
        if c=='carga': O+=(np.exp(-(v/(r*.45))**2)*((u>-1.75)&(u<.02))*f*.75)[...,None]*luz+(np.exp(-(u*u+v*v)/(r*1.1*f)**2)*f*1.2)[...,None]*(luz*.7+.35);continue
        co=luz if c=='rayo' else c_(c);L=r*(5.2 if c=='rayo' else 4.6)*f;t=(u/L).clip(0,1);an=r*f*(.95*(1-t)**.7*(.35+1.3*t**.5))*(1+.28*n1);nu=np.exp(-(v/np.maximum(an,.004))**2)*(1-t)*(u>-r*.15);la=sum(np.exp(-((v-e*u*1.1)/(r*.28*f))**2)*(1-(np.hypot(u,v)/(r*2.0*f)).clip(0,1))*(u>0) for e in(-1,1));ha=np.exp(-((u-r)**2+v*v)/(r*2.6*f)**2)
        O+=(nu*1.5+la*.7)[...,None]*co+(nu**2*1.3+np.exp(-(u*u+v*v)/(r*.8*f)**2))[...,None]*.9+ha[...,None]*co*.55
    if tajo:
        (cx,cy),(a0,a1,r0,r1)=tajo;d=np.hypot(x-cx,y-cy);g=np.arctan2(y-cy,x-cx);t=((g-a0+PI)%TA-PI)/((a1-a0+PI)%TA-PI+1e-6);m=((t>=0)&(t<=1)).astype(np.float32);ra=(d-r0)/(r1-r0);I=m*t.clip(0,1)**1.4*np.clip(ra,0,1)**1.5*(ra<=1)*np.clip((1-ra)/.02,0,1);O+=I[...,None]*(luz+.35*(ra>.90)[...,None])*.95
    return suma_luz(im,O) if O.max()>0 else im
def anima(n,f,c,spp,ppu,solo=None):
    Fs=[];pts=[];an=None;tm='tmp_an%d'%os.getpid()
    for i in (solo or range(NP+NA)):
        AN[0]=('c',i/NP) if i<NP else ('a',(i-NP)/(NA-1));hoja([(tm,CW,CH,vivo(va(f,*c) if c else f))],spp,ppu,60,.3,7);s=AN[1];s.luzc=c[2] if c else LUZ_[n.split('_')[1]];im=Image.open(f'out/{tm}.png').convert('RGBA');P=puntos(CW,CH,.3);tj=None
        if getattr(s,'es',0) and an:
            cx,cy=.86,0.;a0,a1=[math.atan2(Q['p1'][1]-cy,Q['p1'][0]-cx) for Q in(an,P)];tj=((cx,cy),(a0,a1,np.hypot(P['p0'][0]-cx,P['p0'][1]-cy),np.hypot(P['p1'][0]-cx,P['p1'][1]-cy)))
        an=P
        if s.fl or tj: im=brillo(im,P,s.fl,ppu,i*7+3,tj)
        if i>=NP: pts+=[[round(P[k][0],3),round(-P[k][1],3),i-NP] for k,(q,_) in s.fl.items() if q not in('humo','carga')]
        Fs.append(im)
    AN[0]=None;os.remove(f'out/{tm}.png');W0,H0=Fs[0].size;B=[im.getchannel('A').point(lambda v:255 if v>8 else 0).getbbox() for im in Fs];q=max(3,round(ppu*.09));b=[max(0,min(z[0] for z in B)-q),max(0,min(z[1] for z in B)-q),min(W0,max(z[2] for z in B)+q),min(H0,max(z[3] for z in B)+q)];w,h=b[2]-b[0],b[3]-b[1];co=6;S_=Image.new('RGBA',(w*co,h*math.ceil(len(Fs)/co)))
    for i,im in enumerate(Fs): S_.paste(im.crop(b),(i%co*w,i//co*h))
    S_.save(f'out/{n}_an.png');z=B[0];J=json.load(open('out/robots.json')) if os.path.exists('out/robots.json') else {}
    J[n]=dict(w=w/ppu,h=h/ppu,cx=((b[0]+b[2])/2-W0/2)/ppu,cy=((b[1]+b[3])/2-H0/2)/ppu,sx=((z[0]+z[2])/2-W0/2)/ppu,sy=((z[1]+z[3])/2-H0/2)/ppu,co=co,np=NP,na=NA,t=TIPO[n.split('_')[1]],m=pts)
    if not solo: json.dump(J,open('out/robots.json','w'))
    print('ANIMADO',n,S_.size,'margen',min(b[0],b[1],W0-b[2],H0-b[3]),flush=True)
LR=[q for n,f,c in MOD for q in(('robot_'+n,7.2,8.4,vivo(f)),('robot_'+n+'_b',7.2,8.4,vivo(va(f,*c))))]+[('robot_rifle',1.4,3.8,suelto(lambda s:s.rifle(1),.4)),('robot_espada',1.4,5.,suelto(lambda s:s.espada(2.1),.12)),('robot_canon',1.4,4.,suelto(lambda s:s.canon(1.5,.10,1),.24)),('robot_ametralladora',1.4,2.8,suelto(lambda s:s.gatling(),.22)),('robot_misiles',1.2,1.4,suelto(lambda s:lambda:s.misiles(3,2,.155,.5),.24))]
if __name__=='__main__':
    # python3 robot.py SPP PPU [nombres]          dibuja las piezas (de pie)
    # python3 robot.py anima SPP PPU [nombres]    dibuja caminar y atacar en una sola hoja
    import traceback,json
    if sys.argv[1]=='anima':
        spp,ppu=int(sys.argv[2]),float(sys.argv[3]);so=set(sys.argv[4:])
        for n,f,c in MOD:
            for k,cc in((n,None),(n+'_b',c)):
                if so and k not in so: continue
                try: anima('robot_'+k,f,cc,spp,ppu)
                except Exception: print('FALLO',k);traceback.print_exc(limit=-3)
        sys.exit()
    spp,ppu=int(sys.argv[1]),float(sys.argv[2]);so=set(sys.argv[3:])
    for n,w,h,f in LR:
        if so and n.split('_',1)[1] not in so: continue
        AN[0]=('c',0.) if h==8.4 else None
        try: hoja([(n,w,h,f)],spp,ppu or 150,60,.3,7)
        except Exception: print('FALLO',n);traceback.print_exc(limit=-3)
