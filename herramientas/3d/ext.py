from piezas import *
import os
from PIL import Image,ImageFilter
def ini(spp=36): reset(spp)
def metal(h,r=.4,m=.85,n=1):
    a=M('me');v=a.coord();a.base(a.mix(.55,h,a.ramp(a.noise(v,9,8,.7),[(.35,(.35,.33,.3)),(.65,(1,1,1))]),'MULTIPLY'),r);a.p.inputs['Metallic'].default_value=m
    if n:a.bump(a.noise(v,25,6),.25,.01)
    return a.m
def pr(a,b,c,moss=0,sc=1.6,rough=.9,val=(.72,1.25)):
    """piedra que cambia segun o.color (sirve para repetir en mosaico)"""
    m=M('pr');i=m.n('ShaderNodeObjectInfo');c0=m.n('ShaderNodeTexCoord');s=m.n('ShaderNodeVectorMath');s.operation='SCALE';s.inputs['Scale'].default_value=60;m.l(i.outputs['Color'],s.inputs[0]);ad=m.n('ShaderNodeVectorMath');ad.operation='ADD';m.l(c0.outputs['Object'],ad.inputs[0]);m.l(s.outputs[0],ad.inputs[1]);v=ad.outputs[0]
    f=m.noise(v,sc,12,.65,.3);g=m.noise(v,sc*8,10,.75);col=m.ramp(f,[(.3,a),(.5,b),(.7,c)]);col=m.mix(.6,col,m.ramp(g,[(.3,(.35,.35,.35)),(.62,(1,1,1))]),'MULTIPLY')
    sp=m.n('ShaderNodeSeparateColor');m.l(i.outputs['Color'],sp.inputs[0]);r=m.n('ShaderNodeMapRange');m.l(sp.outputs[0],r.inputs[0]);r.inputs[3].default_value,r.inputs[4].default_value=val;h=m.n('ShaderNodeHueSaturation');m.l(col,h.inputs['Color']);m.l(r.outputs[0],h.inputs['Value']);col=h.outputs[0]
    if moss: col=m.mix(m.ramp(m.noise(v,sc*1.3,12,.72,.2),[(.62-moss*.2,(0,0,0)),(.70-moss*.2,(.9,.9,.9))]),col,m.ramp(m.noise(v,24,4),[(.3,'262f14'),(.7,'586a30')]))
    m.base(col,rough).bump(g,.7,.035);return m.m
GRIS=('45433f','6f6b64','959086');ARENA=('5a4c3a','8a7861','b3a186');OSC=('2b2b2c','48484a','6b6b6c');CUEVA=('2f2923','544a3f','7a6d5d')
def col(o,R): o.color=(*R.random(3),1);return o
def losa(R,sx,sy,sz,loc,mat,rot=0,bev=.02,wob=.008,c=None,tilt=.012):
    o=box('l',sx,sy,sz,loc,mat,(R.normal(0,tilt),R.normal(0,tilt),rot),bev,wob,R);o.color=c or(*R.random(3),1);return o
def muro(R,L,T,x=0,y=0,rot=0,h=.7,mat=None,bw=(.2,.38)):
    """remate de muro de sillares, eje X"""
    c,s=math.cos(rot),math.sin(rot);W=lambda a,b:(x+a*c-b*s,y+a*s+b*c)
    box('m',L-.02,T-.05,h-.04,(x,y,h/2-.03),pr('2e2a25','4b453c','655d51'),(0,0,rot),.01)
    n=max(2,round(T/.2))
    for j in range(n):
        a=-L/2;bb=-T/2+(j+.5)*T/n
        while a<L/2-.02:
            w=min(R.uniform(*bw),L/2-a);w=w if L/2-a-w>.1 else L/2-a;p=W(a+w/2,bb+R.normal(0,.006));losa(R,w-.014,T/n-.014,.16,(*p,h-.06+R.uniform(-.018,.018)),mat,rot);a+=w
def grupo(fn,loc=(0,0,0),rot=0,s=1):
    a=set(bpy.data.objects);fn();e=bpy.data.objects.new('e',None);bpy.context.scene.collection.objects.link(e)
    for o in bpy.data.objects:
        if o not in a and o is not e and o.parent is None:o.parent=e
    e.location=loc;e.rotation_euler=(0,0,rot);e.scale=(s,)*3;return e
def inst(o,loc,rot=(0,0,0),s=1,R=None):
    n=o.copy();bpy.context.scene.collection.objects.link(n);n.location=loc;n.rotation_euler=rot;n.scale=(s,)*3 if np.isscalar(s) else s
    if R is not None:n.color=(*R.random(3),1)
    return n
def fit(name,ppu=430,glow=(),cap=1500,view=None):
    bpy.context.view_layer.update();lo=[9e9]*2;hi=[-9e9]*2
    for o in bpy.context.scene.objects:
        if o.type in('MESH','CURVE'):
            for c in o.bound_box:
                p=o.matrix_world@Vector(c)
                for k in(0,1): lo[k]=min(lo[k],p[k]);hi[k]=max(hi[k],p[k])
    for g in glow:
        for k in(0,1): lo[k]=min(lo[k],g[k]-g[2]);hi[k]=max(hi[k],g[k]+g[2])
    if view: lo,hi=[-view[0]/2,-view[1]/2],[view[0]/2,view[1]/2]
    else: lo=[v-.05 for v in lo];hi=[v+.05 for v in hi]
    w,h=hi[0]-lo[0],hi[1]-lo[1];k=min(ppu,cap/max(w,h));W,H=round(w*k),round(h*k);render(name,W,H,W/k,(lo[0]+hi[0])/2,(lo[1]+hi[1])/2,crop=False)
    p=f'out/{name}.png';im=Image.open(p).convert('RGBA')
    if glow:
        yy,xx=np.mgrid[0:H,0:W];A=np.zeros((H,W));C=np.zeros((H,W,3))
        for x,y,r,c,a in glow:
            d=np.hypot(xx-(x-lo[0])*k,yy-(hi[1]-y)*k)/(r*k);g=a*np.clip(1-d,0,1)**2;C=np.where((g>A)[...,None],[int(c[i:i+2],16) for i in(0,2,4)],C);A=np.maximum(A,g)
        b=Image.fromarray(np.dstack([C,A*255]).astype('uint8'),'RGBA');b.alpha_composite(im);im=b
    if not view:
        bb=im.getchannel('A').point(lambda v:255 if v>3 else 0).getbbox();im=im.crop(bb);t=Image.new('RGBA',(im.width+12,im.height+12));t.paste(im,(6,6));im=t
    im.save(p);print('   ',name,im.size,flush=True)
def fuegom():
    m=M('fu');l=m.n('ShaderNodeLayerWeight');l.inputs[0].default_value=.35;c=m.ramp(l.outputs[1],[(0,(1,.50,.05)),(.3,(1,.20,.008)),(.75,(.55,.03,.001))]);e=m.n('ShaderNodeEmission');m.l(c,e.inputs[0]);e.inputs[1].default_value=1.15;t=m.n('ShaderNodeBsdfTransparent');x=m.n('ShaderNodeMixShader');r=m.ramp(l.outputs[1],[(.25,(.08,)*3),(.95,(1,1,1))]);m.l(r,x.inputs[0]);m.l(e.outputs[0],x.inputs[1]);m.l(t.outputs[0],x.inputs[2]);m.l(x.outputs[0],m.out.inputs[0]);return m.m
def llama(R,x,y,z,s,dirv=(0,0,1),n=7,mat=None):
    mat=mat or fuegom();d=Vector(dirv).normalized()
    for i in range(n):
        q=Vector(R.normal(size=3))*.28*s;dd=(d+Vector(R.normal(size=3))*.28).normalized();l=s*R.uniform(.7,1.35)*(1.25 if i==0 else 1);w=s*R.uniform(.24,.4);o=Vector(R.uniform(-9,9,3))
        def f(v): return 1+.22*noise.noise(v*1.6+o)
        k=ico(1,4,mat,(x+q.x+dd.x*l*.5,y+q.y+dd.y*l*.5,z+abs(q.z)*.3+dd.z*l*.5),f);me=k.data
        for v in me.vertices:
            t=(v.co.z+1)/2;g=max(.0,1-t)**.7*min(1,t*5+.35)*1.5;b=.18*math.sin(t*5+i);v.co=((v.co.x*g+b*t)*w,(v.co.y*g+b*t*.6)*w,(t-.5)*l*1.3)
        k.rotation_euler=dd.to_track_quat('Z','Y').to_euler()
def brasa():
    m=M('em');v=m.coord();c=m.ramp(m.noise(v,9,6),[(.42,'1a0d08'),(.55,'c23a08'),(.7,'ffb030')]);m.base('14100d',1);m.l(c,m.p.inputs['Emission Color']);m.p.inputs['Emission Strength'].default_value=2.2;return m.m
def tela(x0,x1,y0,y1,zf,cf,seed,n=260,amp=.012,mat=None):
    a=np.linspace(x0,x1,n);b=np.linspace(y0,y1,n);X,Y=np.meshgrid(a,b);q=nz((n,n),18,seed)*amp+nz((n,n),6,seed+1)*amp*.25;return grid(X+.6*amp*nz((n,n),30,seed+2),Y+.6*amp*nz((n,n),30,seed+3),zf(X,Y)+q,cf(X,Y),mat or colmat(.95,.5,130,.1))
def vela(R,x,y,z,h=.12,r=.025):
    w=M('v').base('d8ccb0',.5);w.p.inputs['Subsurface Weight'].default_value=.2;cyl(r,h,w.m,(x,y,z+h/2),seg=20);cyl(r*1.7,.008,w.m,(x,y,z+.004),seg=20);llama(R,x,y,z+h+.005,.05,(.5,.6,.7),3)
def aro(x,y,z,R0,r,mat,rot=(0,0,0)): bpy.ops.mesh.primitive_torus_add(major_radius=R0,minor_radius=r,location=(x,y,z),rotation=rot,major_segments=72,minor_segments=12);o=bpy.context.object;o.data.materials.append(mat);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));return o
def aguam(a='2c4a48',r=.08): m=M('ag').base(a,r);m.bump(m.noise(m.coord(),7,3,.5,.8),.25,.05);return m.m
def disco(R0,z,mat,fn=None,seed=1,n=300,c=None):
    g=np.linspace(-R0*1.3,R0*1.3,n);X,Y=np.meshgrid(g,g);a=np.arctan2(Y,X);r=np.hypot(X,Y);L=R0*(fn(a) if fn else 1);Z=np.full(X.shape,z) if np.isscalar(z) else z(X,Y,r/L);return grid(X,Y,Z,c(X,Y,r/L) if c else np.ones((n,n,3)),mat,r<L)
def correr(J):
    for k in(sys.argv[1:] or J):
        t=time.time()
        try: ini();J[k]()
        except Exception: import traceback;traceback.print_exc()
        print('##',k,round(time.time()-t),flush=True)
