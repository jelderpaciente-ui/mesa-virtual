# Materiales gastados y telas simuladas para los barcos: madera curtida, metal con oxido, lona sucia. Lo usan barcos2.py y cosas_mar.py
from barcos import *
import barcos as B0, hoja as HJ
from scipy.ndimage import zoom,gaussian_filter
_reset=HJ.reset
def reset2(spp):
    _reset(spp);sc=bpy.context.scene;sc.cycles.max_bounces=6;sc.cycles.glossy_bounces=3;sc.view_settings.exposure=.28
    try: sc.view_settings.look='AgX - Base Contrast'
    except Exception: pass
    # el cielo que reflejan los metales tiene claros y oscuros; la luz difusa queda igual que en las demas piezas
    w=sc.world;t=w.node_tree;bg=[n for n in t.nodes if n.type=='BACKGROUND'][0];out=[n for n in t.nodes if n.type=='OUTPUT_WORLD'][0];b2=t.nodes.new('ShaderNodeBackground');co=t.nodes.new('ShaderNodeTexCoord');no=t.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=1.7;no.inputs['Detail'].default_value=3;t.links.new(co.outputs['Generated'],no.inputs['Vector']);r=t.nodes.new('ShaderNodeValToRGB');t.links.new(no.outputs[0],r.inputs[0]);e=r.color_ramp.elements;e[0].position=.40;e[0].color=(.05,.055,.06,1);e[1].position=.62;e[1].color=(1.5,1.55,1.6,1);t.links.new(r.outputs[0],b2.inputs[0]);lp=t.nodes.new('ShaderNodeLightPath');mx=t.nodes.new('ShaderNodeMixShader');t.links.new(lp.outputs['Is Glossy Ray'],mx.inputs[0]);t.links.new(bg.outputs[0],mx.inputs[1]);t.links.new(b2.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],out.inputs[0])
HJ.reset=reset2
def ao(m,d=.12,fuerza=.75,s=4):
    a=m.n('ShaderNodeAmbientOcclusion');a.samples=s;a.inputs['Distance'].default_value=d;k=1-fuerza;return m.ramp(a.outputs['AO'],[(.25,(k*.8,k*.72,k*.62)),(.85,(1,1,1))])
def filo(m,r=.012,a=.02,b=.16):
    """1 en las aristas gastadas"""
    v=m.n('ShaderNodeBevel');v.samples=4;v.inputs[0].default_value=r;g=m.n('ShaderNodeNewGeometry');d=m.n('ShaderNodeVectorMath');d.operation='DOT_PRODUCT';m.l(v.outputs[0],d.inputs[0]);m.l(g.outputs['Normal'],d.inputs[1]);return m.ramp(d.outputs['Value'],[(1-b,(1,1,1)),(1-a,(0,0,0))])
FIJO=False # True: el suelo que se repite no puede usar la posicion
def mundo(m,s=1.):
    if FIJO: return m.coord((s*.8,s*.8,s*.8))
    g=m.n('ShaderNodeNewGeometry');p=m.n('ShaderNodeMapping');m.l(g.outputs['Position'],p.inputs[0]);p.inputs['Scale'].default_value=(s,s,s);return p.outputs[0]
MAD=[('2b2018','6b5238','9d8462'),('17110d','3a2a1e','5e4835'),('4a341f','86653f','b89564'),('231712','4f3524','785740'),('1a1613','2c2621','453d35')] # cubierta, casco, palos, caoba, brea
PIN={'rojo':('4a1512','74271d'),'ocre':('7a5a24','a8843f'),'verde':('20352c','3d5a48'),'azul':('1c2c3c','35506a')}
def MB(k=0,ax=0,cal=0,pin=None):
    """madera curtida: veta fina, manchas de agua, mugre en rincones y aristas gastadas. El tono depende de k"""
    def f():
        a,b,c=MAD[cal];t=(.84,1.0,.92,1.10,.78,1.04,.96)[k%7];m=M('mb');s=[9.]*3;s[ax]=.55;v=m.coord(s);q=m.n('ShaderNodeVectorMath');q.operation='ADD';q.inputs[1].default_value=(k*3.7,k*1.9,k*5.3);m.l(v,q.inputs[0]);v=q.outputs[0]
        f1=m.noise(v,1.5,12,.68,.35);g=m.noise(v,6,8,.75);tn=lambda h:tuple(min(1,x*t) for x in S(h));col=m.ramp(f1,[(.30,tn(a)),(.52,tn(b)),(.74,tn(c))]);col=m.mix(.62,col,m.ramp(g,[(.36,(.28,.26,.24)),(.58,(1,1,1))]),'MULTIPLY')
        P=mundo(m);w=m.noise(P,.55,6,.62);col=m.mix(m.ramp(w,[(.44,(0,0,0)),(.70,(.42,.42,.42))]),col,'7d7566');w2=m.noise(P,2.6,8,.7);col=m.mix(.55,col,m.ramp(w2,[(.34,(.42,.38,.34)),(.55,(1,1,1))]),'MULTIPLY')
        if pin: p1,p2=PIN[pin];pc=m.mix(m.noise(P,3,6,.7),p1,p2);pc=m.mix(.5,pc,m.ramp(g,[(.36,(.45,.43,.4)),(.58,(1,1,1))]),'MULTIPLY');des=m.ramp(m.noise(v,2.2,10,.75),[(.52,(1,1,1)),(.60,(0,0,0))]);col=m.mix(des,col,pc)
        col=m.mix(m.mix(.7,filo(m),(0,0,0)) if 0 else filo(m),col,m.mix(.45,col,'b39a78'));col=m.mix(1.,col,ao(m),'MULTIPLY');m.base(col,.74).bump(g,.45,.018);m.p.inputs['Specular IOR Level'].default_value=.32;return m.m
    return mt('mb%d%d%d%s'%(k%7,ax,cal,pin),f)
def HIERRO(h='3a3734',ox=.5,r=.42,n='h'):
    """hierro forjado: martillado, oxido en manchas y filo pulido"""
    def f():
        m=M('hi');v=m.coord();a=m.noise(v,9,8,.7);b=m.noise(v,3.1,10,.72,.3);col=m.mix(a,h,tuple(min(1,x*1.9) for x in S(h)));mo=m.ramp(b,[(.62-ox*.25,(0,0,0)),(.72-ox*.18,(1,1,1))]);oxi=m.ramp(m.noise(v,26,8,.75),[(.3,'2a140a'),(.5,'5a2d16'),(.72,'8a4d26')]);col=m.mix(mo,col,oxi);fi=filo(m,.014);col=m.mix(fi,col,'8d8880');col=m.mix(1.,col,ao(m,.10,.7),'MULTIPLY');m.base(col,r)
        x=m.n('ShaderNodeMix');m.l(mo,x.inputs[0]);x.inputs[2].default_value=.92;x.inputs[3].default_value=.15;m.l(x.outputs[0],m.p.inputs['Metallic']);y=m.n('ShaderNodeMix');m.l(mo,y.inputs[0]);y.inputs[2].default_value=r;y.inputs[3].default_value=.88;m.l(y.outputs[0],m.p.inputs['Roughness']);m.bump(m.mix(.5,a,m.noise(v,30,6,.7)),.35,.012);return m.m
    return mt('hi'+n,f)
def LATON(pat=.45):
    """laton o bronce viejo con patina en los rincones"""
    def f():
        m=M('la');v=m.coord();a=m.noise(v,6,8,.7,.2);col=m.ramp(a,[(.32,'4a3318'),(.52,'7f5d2c'),(.72,'a98646')]);mo=m.ramp(m.noise(v,4.2,10,.75),[(.60-pat*.1,(0,0,0)),(.74,(.75,.75,.75))]);col=m.mix(mo,col,m.ramp(m.noise(v,18,6),[(.35,'2c3a30'),(.65,'5f7a68')]));col=m.mix(filo(m,.012),col,'d8b878');col=m.mix(1.,col,ao(m,.08,.85),'MULTIPLY');m.base(col,.36);x=m.n('ShaderNodeMix');m.l(mo,x.inputs[0]);x.inputs[2].default_value=.95;x.inputs[3].default_value=.2;m.l(x.outputs[0],m.p.inputs['Metallic']);m.bump(m.noise(v,22,7,.7),.18,.01);return m.m
    return mt('laton',f)
def CABO(h=('5b4a30','917a52','bda57a')):
    """cuerda torcida: el relieve sigue la longitud"""
    def f():
        m=M('cb');c=m.n('ShaderNodeTexCoord');s=m.n('ShaderNodeSeparateXYZ');m.l(c.outputs['UV'],s.inputs[0]);q=m.n('ShaderNodeMath');q.operation='MULTIPLY_ADD';m.l(s.outputs[0],q.inputs[0]);q.inputs[1].default_value=1;q.inputs[2].default_value=0;z=m.n('ShaderNodeMath');z.operation='MULTIPLY_ADD';m.l(s.outputs[1],z.inputs[0]);z.inputs[1].default_value=3.;m.l(q.outputs[0],z.inputs[2]);w=m.n('ShaderNodeMath');w.operation='PINGPONG';m.l(z.outputs[0],w.inputs[0]);w.inputs[1].default_value=.5;f1=m.noise(m.coord(),14,6,.7);col=m.ramp(f1,[(.3,h[0]),(.5,h[1]),(.7,h[2])]);col=m.mix(1.,col,m.ramp(w.outputs[0],[(.0,(.25,.22,.18)),(.25,(1,1,1))]),'MULTIPLY');col=m.mix(1.,col,ao(m,.05,.6),'MULTIPLY');m.base(col,.92).bump(w.outputs[0],.9,.012);m.p.inputs['Specular IOR Level'].default_value=.2;return m.m
    return mt('cb'+h[0],f)
ALQ=('1d1814','3a3028','574a3d') # jarcia embreada
def soga(P,r=.026,mat=None,paso=3.2,lados=10,suave=1):
    """cabo con torcido real (coordenadas a lo largo)"""
    P=np.asarray(P,float)
    if suave and len(P)>2:
        from scipy.interpolate import splprep,splev
        k=min(3,len(P)-1);L=np.linalg.norm(np.diff(P,axis=0),axis=1).sum();t,_=splprep(P.T,s=0,k=k);P=np.stack(splev(np.linspace(0,1,max(8,int(L/(r*1.6)))),t),1)
    elif len(P)==2: L=np.linalg.norm(P[1]-P[0]);P=P[0]+(P[1]-P[0])*np.linspace(0,1,max(3,int(L/.25)))[:,None]
    T=np.gradient(P,axis=0);T/=np.maximum(np.linalg.norm(T,axis=1,keepdims=True),1e-9);U=np.cross(T,[.13,.07,1.]);U/=np.maximum(np.linalg.norm(U,axis=1,keepdims=True),1e-9);V=np.cross(T,U);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];n=len(P);a=np.arange(lados+1)*TA/lados;X=P[:,None]+r*(np.cos(a)[None,:,None]*U[:,None]+np.sin(a)[None,:,None]*V[:,None]);m1=lados+1;i=np.arange(n*m1).reshape(n,m1);f=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)
    me=bpy.data.meshes.new('so');me.from_pydata(X.reshape(-1,3).tolist(),[],f.tolist()+[tuple(range(lados)),tuple((n-1)*m1+j for j in reversed(range(lados)))]);me.update();uv=me.uv_layers.new(name='u');W=np.stack(np.broadcast_arrays((s/(r*paso))[:,None],(a/TA)[None]),-1).reshape(-1,2);li=np.empty(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',li);uv.data.foreach_set('uv',W[li].reshape(-1).astype(np.float32));return link(me,mat or CABO(),smooth=True)
def rollo(x,y,z,r0,vueltas,r=.026,mat=None,R=None,capas=1,cola=None):
    """cabo aduja do en el piso, una sola cuerda en espiral"""
    P=[]
    for c in range(capas):
        q=np.linspace(0,1,int(vueltas*40));rr=r0+vueltas*r*2.02*(q if c%2==0 else 1-q);a=q*vueltas*TA+c*1.;w=.05*r0*np.sin(a*.5+c)
        P+=[(x+(k+u)*math.cos(t),y+(k+u)*math.sin(t),z+r+c*r*1.7) for k,t,u in zip(rr,a,w)]
    return soga(une(P,[(x+a,y+b,z+r) for a,b in cola]) if cola else P,r,mat,suave=0)
def une(P,cola,m=14):
    """sigue una espiral con una cola suave"""
    from scipy.interpolate import splprep,splev
    P=np.asarray(P,float);Q=np.r_[P[-m*3::m][-2:],np.asarray(cola,float)];Q[1]=P[-1];t,_=splprep(Q.T,s=0,k=min(3,len(Q)-1));L=np.linalg.norm(np.diff(Q,axis=0),axis=1).sum();u=np.linspace(0,1,int(L/.02));X=np.stack(splev(u,t),1);X[:,2]=X[:,2].clip(np.asarray(cola)[:,2].min());i=int(np.linalg.norm(X-P[-1],axis=1).argmin());return np.r_[P[:-1],X[i:]]
def TELA(tr=.30,h=None):
    """pano: trama, costuras y manchas vienen en el color; deja pasar algo de luz"""
    def f():
        m=M('tl');a=m.n('ShaderNodeVertexColor',layer_name='col');v=m.coord();tr1=m.noise(v,70,3,.6);col=m.mix(.35,a.outputs[0],m.ramp(tr1,[(.35,(.62,.62,.62)),(.6,(1,1,1))]),'MULTIPLY');col=m.mix(1.,col,ao(m,.30,.55),'MULTIPLY');m.l(col,m.p.inputs['Base Color']);m.p.inputs['Roughness'].default_value=.93;m.p.inputs['Specular IOR Level'].default_value=.12;m.p.inputs['Sheen Weight'].default_value=.15
        m.bump(m.mix(.4,m.noise(v,9,6,.6),tr1),.25,.02);t=m.n('ShaderNodeBsdfTranslucent');m.l(col,t.inputs[0]);x=m.n('ShaderNodeMixShader');x.inputs[0].default_value=tr;m.l(m.p.outputs[0],x.inputs[1]);m.l(t.outputs[0],x.inputs[2]);m.l(x.outputs[0],m.out.inputs[0]);return m.m
    return mt('tela%g'%tr,f)
def pano(nombre,color,n=None,esc=1.,mas=0,keep=None,loc=None,mat=None,Z=None):
    """pone una tela simulada; color(u,v,extra)->rgb lineal. u a lo largo, v de arriba abajo"""
    A=np.load(f'./sim/{nombre}.npy')*esc
    if Z is not None: A=Z(A)
    k=n or max(1,round(700/max(A.shape[:2])));q=np.stack([zoom(A[...,i],k,order=3,mode='nearest',grid_mode=False) for i in range(3)],-1);r,c=q.shape[:2];u,v=np.meshgrid(np.linspace(0,1,c),np.linspace(0,1,r));C=color(u,v);K=None if keep is None else keep(u,v);return grid(q[...,0],q[...,1],q[...,2],C.clip(0,1),mat or TELA(),K)
def sucio(C,u,v,seed=1,f=.5):
    """manchas, chorreras y bordes percudidos"""
    s=u.shape;a,b,c=nz(s,(s[0]*.09,s[1]*.07),seed),nz(s,(s[0]*.16,s[1]*.008),seed+1),nz(s,(5,5),seed+2);k=1-f*(.16*a.clip(0,3)+.10*b.clip(0,3)+.05*c);bo=np.minimum.reduce([u,1-u,v,1-v]);k*=1-f*.45*np.exp(-bo/.03);return C*k[...,None].clip(.25,1.15)
# ---- armado rapido: la escena se arma con miles de tablas y clavos ----
import itertools,barcos,mina,ext,hoja as _h
_ct=itertools.count()
def grupo_r(fn,loc,rot):
    co=bpy.context.scene.collection.objects;n=len(co);fn();N=[o for o in co[n:] if o.parent is None];p=bpy.data.objects.new('e%d'%next(_ct),None);co.link(p)
    for o in N:o.parent=p
    p.location=loc;p.rotation_euler=rot;return p
def grupo(fn,loc=(0,0,0),rot=0,s=1): e=grupo_r(fn,loc,(0,0,rot));e.scale=(s,)*3;return e
_CL=[None]
def clavo(x,y,z):
    if _CL[0] is not None: _CL[0].append((x,y,z));return
    clavos([(x,y,z)])
def clavos(P):
    if not P: return
    P=np.array(P);a=np.arange(8)*TA/8;k=np.r_[np.c_[.017*np.cos(a),.017*np.sin(a),np.full(8,-.01)],np.c_[.015*np.cos(a),.015*np.sin(a),np.full(8,.008)]];v=(P[:,None]+k).reshape(-1,3);i=np.arange(len(P))[:,None]*16;j=np.arange(8);q=np.stack([i+j,i+(j+1)%8,i+8+(j+1)%8,i+8+j],-1).reshape(-1);t=(i+8+j).reshape(-1);st=np.r_[np.arange(0,len(q),4),len(q)+np.arange(0,len(t),8)]
    me=bpy.data.meshes.new('cl%d'%next(_ct));me.vertices.add(len(v));me.vertices.foreach_set('co',v.astype(np.float32).ravel());lo=np.r_[q,t].astype(np.int32);me.loops.add(len(lo));me.loops.foreach_set('vertex_index',lo);me.polygons.add(len(st));me.polygons.foreach_set('loop_start',st.astype(np.int32));me.update(calc_edges=True);me.materials.append(HIERRO());o=bpy.data.objects.new(me.name,me);bpy.context.scene.collection.objects.link(o);return o
def juntos(f):
    def g(*a,**k):
        if _CL[0] is not None: return f(*a,**k)
        _CL[0]=[];r=f(*a,**k);P=_CL[0];_CL[0]=None;clavos(P);return r
    return g
_BM=np.array([(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)])
def box(n,sx,sy,sz,loc,mat,rot=(0,0,0),bev=.02,wob=0,rng=None):
    x,y,z=sx/2,sy/2,sz/2;v=[(a*x,b*y,c*z) for a in(-1,1) for b in(-1,1) for c in(-1,1)]
    if wob: v=[tuple(q+rng.uniform(-wob,wob) for q in p) for p in v]
    me=bpy.data.meshes.new('%s%d'%(n,next(_ct)));me.from_pydata(v,[],_BM.tolist());me.materials.append(mat);o=bpy.data.objects.new(me.name,me);bpy.context.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=2;return o
for m_ in(barcos,mina,ext,_h):
    for k_ in('grupo_r','grupo','clavo','box'):
        if hasattr(m_,k_): setattr(m_,k_,globals()[k_])
barcos.entablado=juntos(barcos.entablado);entablado=barcos.entablado
import parche;parche.poner()
for m_ in(barcos,mina):
    for k_ in('ico','cyl','aro'): setattr(m_,k_,getattr(parche,k_))
from parche import ico,cyl,aro
