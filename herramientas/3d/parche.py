import bpy,bmesh,math,numpy as np,sys
from mathutils import Vector
_I={}
def _uni(sub):
    if sub not in _I:
        b=bmesh.new();bmesh.ops.create_icosphere(b,subdivisions=sub,radius=1);b.verts.ensure_lookup_table();_I[sub]=(np.array([v.co[:] for v in b.verts],np.float32),np.array([[v.index for v in f.verts] for f in b.faces],np.int32));b.free()
    return _I[sub]
def _malla(co,loops,starts,mat,loc,rot,smooth):
    me=bpy.data.meshes.new('m');me.vertices.add(len(co));me.vertices.foreach_set('co',co.astype(np.float32).ravel());me.loops.add(len(loops));me.loops.foreach_set('vertex_index',loops.astype(np.int32));me.polygons.add(len(starts));me.polygons.foreach_set('loop_start',starts.astype(np.int32));me.polygons.foreach_set('use_smooth',smooth);me.update(calc_edges=True);me.materials.append(mat);o=bpy.data.objects.new('m',me);bpy.context.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;return o
def ico(r,sub,mat,loc=(0,0,0),fn=None,scale=(1,1,1),rot=(0,0,0)):
    a,f=_uni(sub);k=np.array([fn(Vector(p)) for p in a]) if fn else np.ones(len(a));return _malla(a*k[:,None]*r*np.array(scale),f.ravel(),np.arange(0,f.size,3),mat,loc,rot,np.ones(len(f),bool))
def cyl(r,h,mat,loc,rot=(0,0,0),r2=None,seg=32,smooth=True):
    r2=r if r2 is None else r2;a=np.arange(seg)*2*math.pi/seg;c,s=np.sin(a),np.cos(a);co=np.concatenate([np.c_[c*r,s*r,np.full(seg,-h/2)],np.c_[c*r2,s*r2,np.full(seg,h/2)]]);i=np.arange(seg);j=(i+1)%seg;q=np.c_[j,i,i+seg,j+seg];lo=np.concatenate([q.ravel(),i,(i+seg)[::-1]]);st=np.concatenate([np.arange(seg)*4,[seg*4,seg*5]]);o=_malla(co,lo,st,mat,loc,rot,np.array([smooth]*seg+[False]*2))
    b=o.modifiers.new('b','BEVEL');b.width=min(r,h)*.08;b.segments=2;b.limit_method='ANGLE';return o
def aro(x,y,z,R0,r,mat,rot=(0,0,0)):
    n,k=72,12;a=np.arange(n)*2*math.pi/n;b=np.arange(k)*2*math.pi/k;A,B=np.meshgrid(a,b,indexing='ij');co=np.stack([(R0+r*np.cos(B))*np.cos(A),(R0+r*np.cos(B))*np.sin(A),r*np.sin(B)],-1).reshape(-1,3);i=np.arange(n*k).reshape(n,k);f=np.stack([i,np.roll(i,-1,0),np.roll(np.roll(i,-1,0),-1,1),np.roll(i,-1,1)],-1).reshape(-1,4);return _malla(co,f.ravel(),np.arange(0,f.size,4),mat,(x,y,z),rot,np.ones(len(f),bool))
def poner():
    for n in('lib','plantas','piezas','ext','maz','pue','cul','cas','obj','hoja','muros','cosas','galaxia'):
        m=sys.modules.get(n)
        if m:
            for k in('ico','cyl','aro'): setattr(m,k,globals()[k])
