# Constructor de naves: casco pintado con paneles, cuartos abiertos por arriba, tripas, motores. Proa a +x, 1 unidad = 1 casilla
from barcos2 import *
import cairo,shapely
from shapely.geometry import Polygon,box as rect,MultiPolygon,LineString,Point
from shapely.ops import unary_union
from shapely import affinity
TX={};NAV={}
def pols(g): return [p for p in (g.geoms if hasattr(g,'geoms') else [g]) if p.geom_type=='Polygon' and p.area>1e-4]
def esp(P): return Polygon(list(P)+[(x,-y) for x,y in reversed(P) if abs(y)>1e-6]).buffer(0)
def suave(g,r): return g.buffer(r).buffer(-2*r).buffer(r)
def ext(g,z0,z1,mat,bev=.025,res=2):
    """extruye un poligono con huecos"""
    for p in pols(g):
        c=bpy.data.curves.new('x%d'%next(mar._ct),'CURVE');c.dimensions='2D';c.fill_mode='BOTH';b=min(bev,(z1-z0)*.45);c.extrude=(z1-z0)/2-b;c.bevel_depth=b;c.bevel_resolution=res;c.offset=-b
        for r in [p.exterior,*p.interiors]:
            q=np.asarray(r.coords)[:-1];s=c.splines.new('POLY');s.points.add(len(q)-1);s.points.foreach_set('co',np.c_[q,np.zeros(len(q)),np.ones(len(q))].astype(np.float32).ravel());s.use_cyclic_u=True
        c.materials.append(mat);o=bpy.data.objects.new(c.name,c);bpy.context.scene.collection.objects.link(o);o.location=(0,0,(z0+z1)/2)
import mar
# ---- pintura del casco ----
class Lienzo:
    def __init__(s,W,H,ppu,seed): s.W,s.H,s.p=W,H,ppu;s.w,s.h=int(W*ppu),int(H*ppu);s.R=np.random.default_rng(seed);s.C=np.ones((s.h,s.w,3),np.float32)*.5;s.Z=np.zeros((s.h,s.w),np.float32);s.M=np.full((s.h,s.w),.5,np.float32);s.seed=seed
    def mas(s,f,aa=1):
        """mascara 0..1 de lo que dibuje f(contexto) en casillas"""
        S=cairo.ImageSurface(cairo.FORMAT_A8,s.w,s.h);g=cairo.Context(S);g.translate(s.w/2,s.h/2);g.scale(s.p,-s.p);g.set_line_join(cairo.LINE_JOIN_ROUND);f(g);S.flush();return np.frombuffer(bytes(S.get_data()),np.uint8).reshape(s.h,S.get_stride())[:,:s.w]/255.
    def pol(s,geo): 
        def f(g):
            for p in pols(geo):
                for r in [p.exterior,*p.interiors]:
                    for i,(x,y) in enumerate(r.coords): (g.move_to if i==0 else g.line_to)(x,y)
                    g.close_path()
            g.set_fill_rule(cairo.FILL_RULE_EVEN_ODD);g.fill()
        return s.mas(f)
    def pinta(s,m,c,al=1.,met=None):
        m=(m*al)[...,None].astype(np.float32);s.C=s.C*(1-m)+c_(c).astype(np.float32)*m
        if met is not None: s.M=s.M*(1-m[...,0])+met*m[...,0]
def parte(R,x0,y0,x1,y1,mn,l,ch=.0):
    w,h=x1-x0,y1-y0
    if (w<mn*1.7 and h<mn*1.7) or (max(w,h)<mn*3 and R.random()<.22): l.append((x0,y0,x1,y1));return
    if w*R.uniform(.75,1.3)>h: 
        c=x0+w*R.choice((.33,.5,.5,.62));parte(R,x0,y0,c,y1,mn,l);parte(R,c,y0,x1,y1,mn,l)
    else: c=y0+h*R.choice((.38,.5,.5,.62));parte(R,x0,y0,x1,c,mn,l);parte(R,x0,c,x1,y1,mn,l)
def casco_tex(nom,W,H,ppu,seed,base,sec,acc,zonas=(),mn=.55,sim=1,sucio_=.6,oxi=.25,met=.35,marcas=()):
    """zonas: [(geometria,color)] franjas pintadas. Devuelve material y lista de paneles"""
    L=Lienzo(W,H,ppu,seed);R=L.R;pa=[];parte(R,-W/2,0 if sim else -H/2,W/2,H/2,mn,pa)
    if sim: pa=pa+[(a,-d,c,-b) for a,b,c,d in pa]
    L.C[:]=c_(base);L.M[:]=met;rng=np.random.default_rng(seed+1);ton={}
    for i,(a,b,c,d) in enumerate(pa):
        k=(round(a,3),round(min(abs(b),abs(d)),3));t=ton.setdefault(k,(rng.uniform(.84,1.10),rng.random(),rng.random()));X0,X1=int((a+W/2)*ppu),int((c+W/2)*ppu);Y0,Y1=int((H/2-d)*ppu),int((H/2-b)*ppu);co=c_(sec) if t[1]<.16 else c_(base);L.C[Y0:Y1,X0:X1]=co*t[0];L.Z[Y0:Y1,X0:X1]=(t[2]-.5)*.35
    for g,c in zonas: m=L.pol(g);ga=L.C.mean(-1,keepdims=True)/max(1e-4,float(c_(base).mean()));L.C=L.C*(1-m[...,None])+(c_(c)*ga.clip(.6,1.3))*m[...,None]
    def lineas(g):
        g.set_line_width(.016)
        for a,b,c,d in pa: g.rectangle(a,b,c-a,d-b);g.stroke()
    m=L.mas(lineas);L.Z-=m*1.3;L.C*=(1-.45*m)[...,None];linea_=m
    def fino(g):
        g.set_line_width(.008);q=np.random.default_rng(seed+2)
        for a,b,c,d in pa:
            w,h=c-a,d-b;t=ton[(round(a,3),round(min(abs(b),abs(d)),3))];r=np.random.default_rng(int(t[1]*1e6));
            if min(w,h)>.4 and t[2]<.55: g.rectangle(a+.07,b+.07,w-.14,h-.14);g.stroke()
            if t[2]>.72 and min(w,h)>.35: g.move_to(a+w*.5,b+.03);g.line_to(a+w*.5,d-.03);g.stroke()
    m2=L.mas(fino);L.Z-=m2*.6;L.C*=(1-.22*m2)[...,None]
    def rej(g): # rejillas de ventilacion
        for a,b,c,d in pa:
            w,h=c-a,d-b;t=ton[(round(a,3),round(min(abs(b),abs(d)),3))]
            if .80<t[1]<.92 and min(w,h)>.34:
                u,v=min(w-.16,.62),min(h-.16,.5);x,y=a+w/2-u/2,b+h/2-v/2;n=int(v/.062)
                for i in range(n): g.rectangle(x,y+i*v/n,u,v/n*.52)
        g.fill()
    m3=L.mas(rej);L.Z-=m3*1.5;L.C*=(1-.86*m3)[...,None]
    def tor(g):
        for a,b,c,d in pa:
            if min(c-a,d-b)<.3: continue
            for x in(a+.045,c-.045):
                for y in(b+.045,d-.045): g.new_sub_path();g.arc(x,y,.0125,0,7)
        g.fill()
    m4=L.mas(tor);L.Z+=m4*.55;L.C*=(1-.30*m4)[...,None]
    def esc(g): # tapas redondas y registros
        for a,b,c,d in pa:
            t=ton[(round(a,3),round(min(abs(b),abs(d)),3))]
            if .92<t[1] and min(c-a,d-b)>.42: g.new_sub_path();g.arc((a+c)/2,(b+d)/2,.15,0,7);g.new_sub_path();g.arc_negative((a+c)/2,(b+d)/2,.132,7,0)
        g.set_fill_rule(cairo.FILL_RULE_EVEN_ODD);g.fill()
    m5=L.mas(esc);L.Z-=m5*.9;L.C*=(1-.5*m5)[...,None]
    def let(g): # rotulos chiquitos
        for a,b,c,d in pa:
            t=ton[(round(a,3),round(min(abs(b),abs(d)),3))];r=np.random.default_rng(int(t[2]*1e6))
            if .30<t[1]<.52 and c-a>.4:
                x,y=a+.09,b+.10
                for i in range(int(r.integers(2,6))): u=r.uniform(.02,.06);g.rectangle(x,y,u,.022);x+=u+.014
                if r.random()<.5: g.rectangle(a+.09,b+.14,.10,.010)
        g.fill()
    L.pinta(L.mas(let),acc,.75)
    for m,c,al in marcas: L.pinta(L.mas(m),c,al)
    # mugre, chorreras y pintura saltada
    n1,n2,n3=nz((L.h,L.w),ppu*.45,seed+3),nz((L.h,L.w),(ppu*.02,ppu*.55),seed+4),nz((L.h,L.w),1.1,seed+5);n4=nz((L.h,L.w),ppu*.09,seed+6);bor=gaussian_filter(linea_,ppu*.018);bor/=bor.max()
    k=1-sucio_*(.13*n1.clip(0,3)+.10*n2.clip(0,3)+.035*n3+.30*bor);L.C*=k.clip(.25,1.15)[...,None];sal=((bor*1.5+.34*n4+.20*n3+.12*n1)>1.42-oxi*.6).astype(np.float32);sal=gaussian_filter(sal,.6);L.C=L.C*(1-sal[...,None])+(c_('8c8a86')*(1+.12*n3[...,None])).clip(0,1)*sal[...,None];L.M=L.M*(1-sal)+.9*sal;L.Z-=sal*.18
    ox=((n4*.6+n1*.55+n2*.35+bor*1.1)>2.55-oxi*1.9).astype(np.float32);ox=gaussian_filter(ox,1.0)*.85;L.C=L.C*(1-ox[...,None])+lerp(c_('2c150b'),c_('7d4526'),(.5+.25*n3).clip(0,1))*ox[...,None];L.M*=1-ox
    return tex(nom,L),pa
def tex(nom,L,rug=.44,fza=.55,emi=None):
    a=np.ones((L.h,L.w,4),np.float32);a[...,:3]=L.C[::-1].clip(0,1);b=np.ones((L.h,L.w,4),np.float32);z=L.Z[::-1];z=(z-z.min())/max(1e-6,np.ptp(z));b[...,0]=z;b[...,1]=L.M[::-1].clip(0,1);b[...,2]=0 if emi is None else emi[::-1]
    def f():
        m=M('tx'+nom);e=bpy.data.objects.get('REF');co=m.n('ShaderNodeTexCoord');co.object=e;mp=m.n('ShaderNodeMapping');m.l(co.outputs['Object'],mp.inputs[0]);mp.inputs['Scale'].default_value=(1/L.W,1/L.H,1);mp.inputs['Location'].default_value=(.5,.5,0);im=[]
        for k,(q,cs) in enumerate(((a,'Linear Rec.709'),(b,'Non-Color'))):
            i=bpy.data.images.new('%s%d'%(nom,k),L.w,L.h,float_buffer=True,alpha=False);i.colorspace_settings.name=cs;i.pixels.foreach_set(q.ravel());i.update();i.pack();t=m.n('ShaderNodeTexImage');t.image=i;t.interpolation='Cubic';t.extension='EXTEND';m.l(mp.outputs[0],t.inputs[0]);im.append(t)
        s=m.n('ShaderNodeSeparateColor');m.l(im[1].outputs[0],s.inputs[0]);fi=filo(m,.016);col=m.mix(fi,im[0].outputs[0],m.mix(.5,im[0].outputs[0],'b8b4ac'));col=m.mix(1.,col,ao(m,.16,.72),'MULTIPLY');m.base(col,rug);m.l(s.outputs[1],m.p.inputs['Metallic']);r=m.ramp(m.noise(m.coord((1,1,1)),5,7,.7),[(.3,(rug-.12,)*3),(.7,(rug+.16,)*3)]);m.l(r,m.p.inputs['Roughness']);m.bump(s.outputs[0],fza,.035)
        if emi is not None: m.l(im[0].outputs[0],m.p.inputs['Emission Color']);m.l(s.outputs[2],m.p.inputs['Emission Strength'])
        return m.m
    return mt('tx'+nom,f)
def piso_tex(nom,W,H,ppu,seed,cuartos,rug=.5):
    """cuartos: [(geometria,tipo)]"""
    L=Lienzo(W,H,ppu,seed);L.C[:]=c_('15171a');L.M[:]=.5;y,x=np.mgrid[0:L.h,0:L.w].astype(np.float32);x=x/ppu-W/2;y=H/2-y/ppu;n1,n3=nz((L.h,L.w),ppu*.5,seed+3),nz((L.h,L.w),1.0,seed+5);n4=nz((L.h,L.w),ppu*.10,seed+6);emi=np.zeros((L.h,L.w),np.float32)
    lin=lambda v,p,w:(np.abs((v/p+.5)%1-.5)*p<w).astype(np.float32)
    for g,t in cuartos:
        m=L.pol(g);Z=np.zeros_like(L.Z);q=np.random.default_rng(seed+hash(t)%99)
        if t in('placa','oscuro','carga','claro'):
            b={'placa':'5d636a','oscuro':'2f343b','carga':'4c4f50','claro':'a9aeb0'}[t];C=np.ones_like(L.C)*c_(b);i,j=np.floor(x/1+.0),np.floor(y/1+.0);ton=(np.sin(i*12.9+j*78.2+seed)*43758.5)%1;C=C*(.86+.24*ton)[...,None];l=np.maximum(lin(x-.5+.5,1,.012),lin(y-.5+.5,1,.012));Z-=l*1.2;C*=(1-.65*l)[...,None]
            if t!='claro': u,v=(x+y)*7.5,(x-y)*7.5;s=np.where((np.floor(u)+np.floor(v))%2<1,1,0);a,b_=u%1-.5,v%1-.5;d=np.where(s>0,np.hypot(a*1.0,b_*3.2),np.hypot(a*3.2,b_*1.0));dm=np.clip((.46-d)*8,0,1);Z+=dm*.55;C*=(1+.10*dm)[...,None]
            for a in(.07,.93):
                for b_ in(.07,.93): d=np.hypot((x%1)-a,(y%1)-b_);r=(d<.020).astype(np.float32);Z+=r*.6;C*=(1-.35*r)[...,None]
            if t=='carga': o=m-L.pol(g.buffer(-.30));o=o.clip(0,1);r=((x+y)*3.2%1<.5);C=C*(1-o[...,None])+np.where(r[...,None],c_('a37a1e'),c_('17181a'))*o[...,None]
        elif t=='hielo':
            v=np.minimum.reduce([np.abs(nz((L.h,L.w),ppu*k,seed+30+i)) for i,k in enumerate((.55,.9,.35))]);l=np.exp(-(v/.022)**2);C=lerp(c_('4f7f96'),c_('b5d3dc'),(.5+.22*n1+.10*n4).clip(0,1));C=C*(1-l[...,None])+c_('e9f6f8')*l[...,None];Z+=.25*n4-l*.6;L.M=L.M*(1-m)
        elif t=='madera':
            fi=np.floor(y/.19);co_=((fi*7.3)%3.1);tb=np.floor((x+co_)/2.3);ton=(np.sin(fi*12.9+tb*78.2+seed)*43758.5)%1;l=np.maximum(lin(y,.19,.007),(np.abs(((x+co_)/2.3+.5)%1-.5)*2.3<.007).astype(np.float32));ve=nz((L.h,L.w),(1.1,ppu*.5),seed+33);C=lerp(c_('4a2f1a'),c_('9a7146'),(.42+.30*(ton-.5)+.13*ve+.05*n4).clip(0,1))*(1-.75*l)[...,None];Z-=l*1.2;Z+=.12*ve;L.M=L.M*(1-m)
        elif t=='carne':
            v=np.abs(nz((L.h,L.w),ppu*.22,seed+31));l=np.exp(-(v/.10)**2);C=lerp(c_('2e1420'),c_('7c4350'),(.45+.16*n1+.10*n4).clip(0,1));C=C*(1-.45*l)[...,None];Z+=.5*n4-l*1.1;L.M=L.M*(1-m)
        elif t=='musgo':
            C=lerp(c_('26301a'),c_('66703c'),(.5+.18*n1+.14*n4+.06*n3).clip(0,1));Z+=.35*n4+.25*n3;L.M=L.M*(1-m)
        elif t=='reja':
            C=np.ones_like(L.C)*c_('0c0e10');b=np.maximum(lin(x,.10,.018),lin(y,.10,.018));b2=np.maximum(lin(x,1.,.05),lin(y,1.,.05));b=np.maximum(b,b2);C=C*(1-b[...,None])+c_('6a6f73')*b[...,None];Z+=b*1.6-1
        elif t=='hexa':
            s=.42;a=np.stack([x/s,y/(s*1.732)],-1);A=(a+.5)%1-.5;B=a%1-.5;dA=np.hypot(A[...,0],A[...,1]*1.732);dB=np.hypot(B[...,0],B[...,1]*1.732);U=np.where((dA<dB)[...,None],A,B);X,Y=np.abs(U[...,0]),np.abs(U[...,1]*1.732);d=np.maximum(X,X*.5+Y*.866);l=np.clip((d-.455)*40,0,1);C=np.ones_like(L.C)*c_('7d878c');C*=(1-.72*l)[...,None];Z-=l*1.2
        elif t=='laton':
            C=np.ones_like(L.C)*c_('6b4c26');l=np.maximum(lin(x,.8,.014),lin(y,.8,.014));Z-=l*1.2;C*=(1-.7*l)[...,None];d=np.hypot((x+.4)%.8-.4,(y+.4)%.8-.4)
            for a in(.08,.72):
                for b_ in(.08,.72): r=(np.hypot(x%.8-a,y%.8-b_)<.022).astype(np.float32);Z+=r*.8
        else: C=np.ones_like(L.C)*c_('40444a')
        C=C*(1-.13*n1.clip(0,3)-.05*n3-.10*n4.clip(0,3))[...,None].clip(.3,1.2);L.C=L.C*(1-m[...,None])+C*m[...,None];L.Z=L.Z*(1-m)+Z*m
    return tex(nom,L,rug,.5)
# ---- piezas mecanicas ----
MET=lambda h='4a4e53',r=.40,n='':HIERRO(h,.12,r,'m'+h+n)
def LUZ(c,e=3.): return mt('luz%s%g'%(c,e),lambda:(lambda m:(m.base(c,.4),m.p.inputs['Emission Color'].__setattr__('default_value',(*S(c),1)),m.p.inputs['Emission Strength'].__setattr__('default_value',e),m.m)[3])(M('lz')))
def VID(c='16303a',al=.55): 
    def f(): m=M('vd');m.base(c,.06);m.p.inputs['Alpha'].default_value=al;m.p.inputs['Metallic'].default_value=.0;m.p.inputs['Coat Weight'].default_value=.6;m.p.inputs['Specular IOR Level'].default_value=.8;return m.m
    return mt('vd%s%g'%(c,al),f)
def tubo(P,r,mat,cu=.16):
    """tuberia recta con codos redondeados"""
    P=np.asarray(P,float);Q=[P[0]]
    for a,b,c in zip(P,P[1:],P[2:]):
        u,v=a-b,c-b;lu,lv=np.linalg.norm(u),np.linalg.norm(v);k=min(cu,lu*.45,lv*.45);p,q=b+u/lu*k,b+v/lv*k;t=np.linspace(0,1,8)[:,None];Q+=list((1-t)**2*p+2*t*(1-t)*b+t**2*q)
    return soga(np.array(Q+[P[-1]]),r,mat,lados=12,suave=0)
def tripas(R,g,z,n,cs=('3a3e43','565b60','2a2c30'),alto=.16,sim=0):
    """bloques, cilindros y tubos a la vista dentro de una zona"""
    for p in pols(g):
        a,b,c,d=p.bounds;k=T=0
        while k<n and T<n*14:
            T+=1;x,y=R.uniform(a,c),R.uniform(b,d);u,v=R.uniform(.08,.42),R.uniform(.06,.24);u,v=(u,v) if R.random()<.6 else (v,u)
            if not p.contains(rect(x-u/2-.02,y-v/2-.02,x+u/2+.02,y+v/2+.02)): continue
            k+=1;h=R.uniform(.03,alto);m=MET(cs[int(R.integers(len(cs)))]);t=R.random()
            for s in((1,-1) if sim else(1,)):
                if t<.5: box('g',u,v,h,(x,s*y,z+h/2),m,(0,0,0),.012);R.random()
                elif t<.72: cyl(min(u,v)/2,max(u,v),m,(x,s*y,z+min(u,v)*.4),(0,PI/2,0 if u>v else PI/2),seg=18)
                elif t<.86: cyl(min(u,v)/2,h,m,(x,s*y,z+h/2),seg=20);aro(x,s*y,z+h,min(u,v)*.36,.012,MET(cs[0]))
                else: [box('a',u,.018,h,(x,s*y+q*v/2,z+h/2),m,(0,0,0),.004) for q in np.linspace(-1,1,6)]
        for i in range(max(1,n//7)):
            y=R.uniform(b,d);x0,x1=sorted((R.uniform(a,c),R.uniform(a,c)));Q=[(x0,y),((x0+x1)/2,y),((x0+x1)/2,y+.12),(x1,y+.12)]
            if x1-x0>.5 and p.contains(LineString(Q)): tubo([(q[0],q[1],z+.05) for q in Q],.022,MET(cs[int(R.integers(len(cs)))]))
def motor(x,y,z,r,L=.9,h='4d5156',pet=1):
    """tobera hacia -x"""
    m=MET(h,.34);m2=MET('232529',.5);u=np.linspace(0,1,120);T,A=np.meshgrid(u,np.linspace(0,TA,72),indexing='ij');rr=np.interp(T,[0,.02,.18,.2,.42,.45,.62,.66,.97,1],[.70,.82,.86,.98,1.0,.90,.90,1.02,.88,.80])*r;grid(x-T*L,y+rr*np.cos(A),z+rr*np.sin(A),np.ones((*T.shape,3)),m)
    for q in np.linspace(0,TA,18,endpoint=False): box('p',L*.30,.03*r/.5,.03,(x-L*.80,y+r*.93*math.cos(q),z+r*.93*math.sin(q)),m2,(q,0,0),.006)
    aro(x-L,y,z,r*.80,.035*r/.5,m,(0,PI/2,0));cyl(r*.74,.02,m2,(x-L+.10,y,z),(0,PI/2,0),seg=40);[aro(x-L+.09,y,z,r*q,.018,m2,(0,PI/2,0)) for q in(.25,.5)]
def torreta(x,y,z,g=0,s=1.,h='3b3f45',n=2):
    def f():
        cyl(.42,.10,MET('24272b'),(0,0,.05),seg=44);cyl(.36,.12,MET(h),(0,0,.15),r2=.30,seg=44);me=esp([(-.30,.0),(-.30,.20),(-.12,.27),(.16,.22),(.30,.10),(.30,0)]);ext(me,.18,.40,MET(h),.03);box('t',.22,.16,.05,(-.10,0,.42),MET('565b60'),(0,0,0),.015)
        for i in range(n): q=(i-(n-1)/2)*.17;cyl(.045,.75,MET('2b2e33',.3),(.55,q,.30),(0,PI/2,0),r2=.036,seg=20);[cyl(.062,.05,MET('565b60'),(xx,q,.30),(0,PI/2,0),seg=20) for xx in(.30,.62,.90)];cyl(.026,.01,NEG(),(.927,q,.30),(0,PI/2,0),seg=14)
    e=grupo_r(f,(x,y,z),(0,0,g));e.scale=(s,)*3
def antena(x,y,z,s=1.): grupo_r(lambda:(cyl(.02,.8,MET('565b60'),(0,0,.4),seg=8),[cyl(.008,.30*s,MET('565b60'),(0,0,.4+.16*i),(PI/2,0,0),seg=6) for i in range(3)]),(x,y,z),(0,-.9,0))
def disco(x,y,z,r=.5):
    n=90;q=np.linspace(0,1,n);T,A=np.meshgrid(q,np.linspace(0,TA,80),indexing='ij');e=grupo_r(lambda:(grid(T*r*np.cos(A),T*r*np.sin(A),.30*r*T**2,np.ones((*T.shape,3))*.5,MET('8b8f92',.45)),[cyl(.010,r*.75,MET('3a3e43'),(.25*r*math.cos(a),.25*r*math.sin(a),.36*r),(0,-.62,a),seg=8) for a in(0,2.1,4.2)],ico(.06,3,MET('a0522a'),(0,0,.62*r)),aro(0,0,.30*r,r,.014,MET('565b60'))),(x,y,z),(.25,-.35,0))
def balizas(L,z,c,r=.035): [ico(r,3,LUZ(c,5),(x,y,z),None,(1,1,.6)) for x,y in L]
def nave(nom,dx,casco,cuartos,puertas=(),afuera=(),tx=None,piso=None,z=1.,capas=(),extra=None,led='7fd4ff',mot=(),filo_=('2a2d31',),lev=.30,marco='33373c',chapas=.30,W=None,H=None,ppu=None):
    """cuartos: [(geo,tipo)]; puertas: rectangulos que unen cuartos; afuera: salidas al exterior"""
    def f(R):
        ref=bpy.data.objects.new('REF',None);bpy.context.scene.collection.objects.link(ref);mc,pa=tx();mp=piso() if piso else None
        dentro=unary_union([c for c,_ in cuartos]+list(puertas)+list(afuera)).buffer(0);sol=casco.difference(dentro);ext(casco,0,.10,MET('1c1e21',.6),.02)
        ext(casco.buffer(.30).intersection(dentro.buffer(.05)),.10,.16,mp or MET('40444a'),.005);ext(sol,.05,z,mc,.045,3)
        if len(filo_): ext(casco.buffer(.05).difference(casco.buffer(-.06)).difference(unary_union([a.buffer(.1) for a in afuera]) if afuera else Polygon()),z*.42,z*.62,MET(filo_[0],.5),.02)
        borde=dentro.buffer(.085,join_style=2).difference(dentro.buffer(.005)).intersection(casco);ext(borde,z-.02,z+.035,MET(marco,.42),.012)
        # chapas levantadas que siguen los paneles
        libre=casco.buffer(-.10).difference(dentro.buffer(.14)).difference(unary_union([g for g,*_ in capas]).buffer(.03) if capas else Polygon());q=np.random.default_rng(7)
        vis={}
        for a,b,c,d in pa:
            k=(round(a,3),round(min(abs(b),abs(d)),3));t=vis.setdefault(k,(q.random(),q.uniform(.025,.085)))
            if t[0]<chapas and min(c-a,d-b)>.22:
                g=rect(a+.022,b+.022,c-.022,d-.022).intersection(libre)
                if g.area>.6*(c-a)*(d-b): ext(g,z-.02,z+t[1],mc,.018)
        for g,z0,z1,*m in capas: ext(g,z0,z1,m[0]() if m and m[0] else mc,.05,3)
        # luces de zocalo, marcos de puerta
        if led:
            cl=casco.buffer(-.03)
            for p in pols(dentro.buffer(-.045)):
                for r in [p.exterior,*p.interiors]:
                    l=LineString(r.coords).intersection(cl);l=shapely.line_merge(l) if l.geom_type=='MultiLineString' else l
                    for g in (l.geoms if hasattr(l,'geoms') else [l]): g.length>.1 and soga(np.c_[np.asarray(g.coords),np.full(len(g.coords),.21)],.010,LUZ(led,1.3),lados=6,suave=0)
        for g in list(puertas)+list(afuera):
            a,b,c,d=g.bounds;h=c-a<d-b if (g in puertas) else None
            x,y=(a+c)/2,(b+d)/2;hor=sol.contains(Point(x,d+.06)) and sol.contains(Point(x,b-.06)) # el riel de la puerta va de pared a pared
            if g not in afuera: q_=rect(x-.09,b,x+.09,d) if hor else rect(a,y-.09,c,y+.09);ext(q_,.15,.185,MET('6a6f73',.45),.006)
        for x,y,zz,r,*l in mot: motor(x,y,zz,r,*(l[:1] or (.9,)))
        if extra: extra(R,z)
        lineas=[]
        fue=unary_union([a.buffer(.03) for a in afuera]) if afuera else Polygon()
        for p in pols(dentro.intersection(casco).simplify(.03)):
            for r in [p.exterior,*p.interiors]:
                l=LineString(r.coords).difference(casco.exterior.buffer(.08).intersection(fue)) if afuera else LineString(r.coords)
                l=shapely.line_merge(l) if l.geom_type=='MultiLineString' else l
                lineas+=[pol(g.coords) for g in (l.geoms if hasattr(l,'geoms') else [l]) if g.length>.05]
        GEO[nom]=dict(borde=lineas,piso=pol(casco.simplify(.05).exterior.coords[:-1]),dx=dx,mot=[[float(x-(l[0] if l else .9)),float(y),float(r)] for x,y,_,r,*l in mot])
    return lambda R:grupo(lambda:f(R),(dx,0,0))

def resplandor(g,ppu,W,H,puntos,extra=None):
    """capa de luz: puntos=[(x,y,r,color,largo)] fuego de tobera hacia -x. Devuelve rgb premultiplicado"""
    h,w=int(round(H*ppu)),int(round(W*ppu));y,x=np.mgrid[0:h,0:w].astype(np.float32);x=(x+.5)/ppu-W/2;y=H/2-(y+.5)/ppu;O=np.zeros((h,w,3),np.float32)
    for px,py,r,c,l in puntos:
        d=px-x;v=np.abs(y-py);t=(d/(l*r)).clip(0,1);an=r*(.80-.62*t**.8);den=(d>-r*.12);co=np.exp(-(v/(an*.62))**2)*(1-t)**1.1*den*np.clip((d+r*.12)/(r*.2),0,1);ha=np.exp(-((v/(r*1.5))**2+((d-r*.8)/(r*2.0))**2));k=c_(c)
        dia=.75+.25*np.cos(d/r*5.2)**2;O+=(co*dia)[...,None]*(k*.95+np.array([.75,.75,.75])*np.exp(-(v/(an*.32))**2)[...,None]*(1-t[...,None])**1.4)*1.5+ha[...,None]*k*.42
    if extra is not None: O+=extra(x,y)
    return O
def suma_luz(base,O):
    a=np.asarray(base.convert('RGBA'),np.float32)/255.;O=O.clip(0,1.6);lum=O.max(-1).clip(0,1);col=np.where(lum[...,None]>1e-4,(O/np.maximum(O.max(-1,keepdims=True),1e-4)),0);col=(col+ (O.max(-1,keepdims=True)-.8).clip(0,1)*.9).clip(0,1);srgb=np.where(col<=.0031308,col*12.92,1.055*col**(1/2.4)-.055)
    A=lum+a[...,3]*(1-lum);C=(srgb*lum[...,None]+a[...,:3]*(a[...,3]*(1-lum))[...,None])/np.maximum(A,1e-4)[...,None];return Image.fromarray((np.dstack([C,A]).clip(0,1)*255).round().astype(np.uint8))
from PIL import Image
