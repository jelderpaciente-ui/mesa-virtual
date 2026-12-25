import bpy,math,numpy as np
from mathutils import Vector,noise
S=lambda h:tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/255/12.92 for i in(0,2,4))
def reset(spp=48):
    bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.render.engine='CYCLES';cy=sc.cycles
    cy.device='CPU';cy.samples=spp;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.03;cy.use_denoising=True;cy.max_bounces=5;cy.diffuse_bounces=3;cy.transparent_max_bounces=8;cy.caustics_reflective=False;cy.caustics_refractive=False
    sc.render.film_transparent=True;sc.view_settings.view_transform='AgX'
    try: sc.view_settings.look='AgX - Medium High Contrast'
    except Exception as e: print(e)
    sc.view_settings.exposure=.35
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;b=[n for n in w.node_tree.nodes if n.type=='BACKGROUND'][0];b.inputs[0].default_value=(.78,.87,1,1);b.inputs[1].default_value=.75
    l=bpy.data.lights.new('sun','SUN');l.energy=4.2;l.angle=.05;l.color=(1,.93,.80);o=bpy.data.objects.new('sun',l);sc.collection.objects.link(o)
    o.rotation_euler=Vector((.62,-.62,-1.0)).to_track_quat('-Z','Y').to_euler();return sc
def render(name,w,h,sx,cx=0,cy=0,crop=True):
    sc=bpy.context.scene;c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=sx if w>=h else sx*h/w;c.clip_end=200;o=bpy.data.objects.new('c',c);sc.collection.objects.link(o);o.location=(cx,cy,60);sc.camera=o
    sc.render.resolution_x=w;sc.render.resolution_y=h;sc.render.resolution_percentage=100;sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA';sc.render.filepath=f'./out/{name}.png'
    bpy.ops.render.render(write_still=True)
    if crop:
        from PIL import Image
        p=sc.render.filepath;im=Image.open(p).convert('RGBA');bb=im.getchannel('A').point(lambda v:255 if v>6 else 0).getbbox();print(name,im.size,bb)
        im=im.crop(bb);t=Image.new('RGBA',(im.width+12,im.height+12));t.paste(im,(6,6));t.save(p)
def link(me,mat=None,loc=(0,0,0),rot=(0,0,0),smooth=False):
    o=bpy.data.objects.new(me.name,me);bpy.context.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=rot
    if mat: me.materials.append(mat)
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
def quads(name,V,C,mat):
    """V (n,4,3) C (n,3) lineal"""
    n=len(V);me=bpy.data.meshes.new(name);me.vertices.add(n*4);me.vertices.foreach_set('co',V.reshape(-1).astype(np.float32));me.loops.add(n*4);me.loops.foreach_set('vertex_index',np.arange(n*4,dtype=np.int32));me.polygons.add(n);me.polygons.foreach_set('loop_start',np.arange(0,n*4,4,dtype=np.int32));me.update(calc_edges=True)
    a=me.color_attributes.new('col','FLOAT_COLOR','POINT');c=np.ones((n*4,4),np.float32);c[:,:3]=np.repeat(C,4,0);a.data.foreach_set('color',c.reshape(-1));return link(me,mat)
class M:
    def __init__(s,name):
        s.m=bpy.data.materials.new(name);s.m.use_nodes=True;s.t=s.m.node_tree;s.t.nodes.clear();s.out=s.n('ShaderNodeOutputMaterial');s.p=s.n('ShaderNodeBsdfPrincipled');s.p.name="Principled BSDF";s.l(s.p.outputs[0],s.out.inputs[0])
    def n(s,k,**a):
        x=s.t.nodes.new(k)
        for q,v in a.items(): setattr(x,q,v)
        return x
    def l(s,a,b): s.t.links.new(a,b)
    def coord(s,scale=(1,1,1),k='Object'):
        c=s.n('ShaderNodeTexCoord');m=s.n('ShaderNodeMapping');s.l(c.outputs[k],m.inputs[0]);m.inputs['Scale'].default_value=scale;return m.outputs[0]
    def noise(s,v,sc,det=8,rough=.6,dist=0):
        x=s.n('ShaderNodeTexNoise');s.l(v,x.inputs['Vector']);x.inputs['Scale'].default_value=sc;x.inputs['Detail'].default_value=det;x.inputs['Roughness'].default_value=rough;x.inputs['Distortion'].default_value=dist;return x.outputs[0]
    def ramp(s,f,stops):
        r=s.n('ShaderNodeValToRGB');s.l(f,r.inputs[0]);e=r.color_ramp.elements
        while len(e)<len(stops): e.new(.5)
        for q,(p,c) in zip(e,stops): q.position=p;q.color=(*(S(c) if isinstance(c,str) else c),1)
        return r.outputs[0]
    def mix(s,f,a,b,mode='MIX'):
        x=s.n('ShaderNodeMix');x.data_type='RGBA';x.blend_type=mode
        for i,v in((0,f),(6,a),(7,b)):
            if hasattr(v,'is_output'): s.l(v,x.inputs[i])
            else: x.inputs[i].default_value=v if i==0 else (*(S(v) if isinstance(v,str) else v),1)
        return x.outputs[2]
    def base(s,c,r=.8):
        (s.l(c,s.p.inputs['Base Color']) if hasattr(c,'is_output') else setattr(s.p.inputs['Base Color'],'default_value',(*S(c),1)));s.p.inputs['Roughness'].default_value=r;return s
    def bump(s,h,st=.5,d=.05):
        b=s.n('ShaderNodeBump');b.inputs['Strength'].default_value=st;b.inputs['Distance'].default_value=d;s.l(h,b.inputs['Height']);s.l(b.outputs[0],s.p.inputs['Normal'])
        return s
def leafmat(tr=.35,rough=.55):
    m=M('leaf');a=m.n('ShaderNodeVertexColor',layer_name='col');m.l(a.outputs[0],m.p.inputs['Base Color']);m.p.inputs['Roughness'].default_value=rough;m.p.inputs['Specular IOR Level'].default_value=.3
    t=m.n('ShaderNodeBsdfTranslucent');m.l(a.outputs[0],t.inputs[0]);x=m.n('ShaderNodeMixShader');x.inputs[0].default_value=tr;m.l(m.p.outputs[0],x.inputs[1]);m.l(t.outputs[0],x.inputs[2]);m.l(x.outputs[0],m.out.inputs[0]);return m.m
def wood(dark='3d2a1b',mid='6e4f34',light='a08058',axis=0,sc=1,moss=0):
    m=M('wood');s=[7*sc]*3;s[axis]=.7*sc;inf=m.n('ShaderNodeObjectInfo');c=m.n('ShaderNodeTexCoord');mp=m.n('ShaderNodeMapping');m.l(c.outputs['Object'],mp.inputs[0]);mp.inputs['Scale'].default_value=s
    v=m.n('ShaderNodeVectorMath');v.operation='SCALE';v.inputs[0].default_value=(37,91,53);m.l(inf.outputs['Random'],v.inputs['Scale']);m.l(v.outputs[0],mp.inputs['Location'])
    f=m.noise(mp.outputs[0],2.2,10,.65,.6);g=m.noise(mp.outputs[0],9,6,.7);col=m.ramp(f,[(.28,dark),(.5,mid),(.72,light)]);col=m.mix(.55,col,m.ramp(g,[(.35,(.25,.25,.25)),(.6,(1,1,1))]),'MULTIPLY')
    h=m.n('ShaderNodeHueSaturation');m.l(col,h.inputs['Color']);r=m.n('ShaderNodeMapRange');m.l(inf.outputs['Random'],r.inputs[0]);r.inputs[3].default_value=.65;r.inputs[4].default_value=1.35;m.l(r.outputs[0],h.inputs['Value']);col=h.outputs[0]
    if moss: col=m.mix(m.ramp(m.noise(m.coord(),3,8,.7),[(.52,(0,0,0)),(.62,(moss,)*3)]),col,'4e6128')
    m.base(col,.78).bump(g,.6,.03);return m.m
def stone(a='4c4b47',b='7f7c74',c='aaa69a',moss=.0,wet=False):
    m=M('stone');v=m.coord();f=m.noise(v,1.6,12,.65,.3);g=m.noise(v,11,10,.75);col=m.ramp(f,[(.3,a),(.5,b),(.7,c)]);col=m.mix(.6,col,m.ramp(g,[(.3,(.3,.3,.3)),(.62,(1,1,1))]),'MULTIPLY')
    if moss: 
        k=m.ramp(m.noise(v,1.9,12,.72,.2),[(.60-moss*.18,(0,0,0)),(.66-moss*.18,(1,1,1))]);col=m.mix(k,col,m.ramp(m.noise(v,22,4),[(.3,'2c3a14'),(.7,'71873a')]))
    m.base(col,.35 if wet else .88).bump(g,.7,.05);return m.m
def box(n,sx,sy,sz,loc,mat,rot=(0,0,0),bev=.02,wob=0,rng=None):
    x,y,z=sx/2,sy/2,sz/2;v=[(a*x,b*y,c*z) for a in(-1,1) for b in(-1,1) for c in(-1,1)]
    if wob: v=[tuple(q+rng.uniform(-wob,wob) for q in p) for p in v]
    me=bpy.data.meshes.new(n);me.from_pydata(v,[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]);o=link(me,mat,loc,rot)
    b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=2;return o
def ico(r,sub,mat,loc=(0,0,0),fn=None,scale=(1,1,1),rot=(0,0,0)):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,radius=1);o=bpy.context.object;me=o.data;n=len(me.vertices);a=np.empty(n*3,np.float32);me.vertices.foreach_get('co',a);a=a.reshape(-1,3)
    k=np.array([fn(Vector(p)) for p in a]) if fn else np.ones(n);a=a*k[:,None]*r*np.array(scale);me.vertices.foreach_set('co',a.astype(np.float32).reshape(-1));me.update();me.materials.append(mat);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o.location=loc;o.rotation_euler=rot;return o
def rockfn(seed,facet=.24):
    r=np.random.default_rng(seed);P=[Vector(p).normalized() for p in r.normal(size=(17,3))];D=r.uniform(.62,.95,17);o=Vector(r.uniform(-50,50,3))
    def f(v):
        d=1.05
        for p,q in zip(P,D):
            t=v.dot(p)
            if t>.05: d=min(d,q/t)
        return d*(1+.10*noise.fractal(v*1.8+o,1,2,5)+.035*noise.fractal(v*7+o,1,2,5))
    return f
def rock(seed,r,mat,loc=(0,0,0),sub=6,scale=None):
    g=np.random.default_rng(seed+99);return ico(r,sub,mat,loc,rockfn(seed),scale or(1,g.uniform(.72,.95),g.uniform(.6,.8)),(0,0,g.uniform(0,6.28)))
def cyl(r,h,mat,loc,rot=(0,0,0),r2=None,seg=32,smooth=True):
    bpy.ops.mesh.primitive_cone_add(vertices=seg,radius1=r,radius2=r if r2 is None else r2,depth=h,location=loc,rotation=rot);o=bpy.context.object;o.data.materials.append(mat)
    b=o.modifiers.new('b','BEVEL');b.width=min(r,h)*.08;b.segments=2;b.limit_method='ANGLE'
    if smooth: o.data.polygons.foreach_set('use_smooth',[len(p.vertices)==4 for p in o.data.polygons])
    return o
def leaves(P,N,size,R,cols,mat,aspect=.55,name='l'):
    """hojas en P con normal N"""
    n=len(P);N=N/np.linalg.norm(N,axis=1,keepdims=True);t=R.normal(size=(n,3));t-=N*(t*N).sum(1,keepdims=True);t/=np.linalg.norm(t,axis=1,keepdims=True);b=np.cross(N,t);s=size*R.uniform(.65,1.3,(n,1));w=s*aspect
    V=np.stack([P-t*s*.5,P+b*w*.5+N*s*.14-t*s*.05,P+t*s*.5-N*s*.1,P-b*w*.5+N*s*.14-t*s*.05],1);return quads(name,V,cols,mat)
def pal(R,n,cs,var=.16):
    c=np.array([S(x) for x in cs]);t=R.random(n)*(len(c)-1);i=t.astype(int).clip(0,len(c)-2);f=(t-i)[:,None];return (c[i]*(1-f)+c[i+1]*f)*R.uniform(1-var,1+var,(n,1))
