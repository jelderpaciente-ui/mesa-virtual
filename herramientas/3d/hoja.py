from obj import *
C_={}
def mt(k,f):
    """material en cache por escena"""
    if k not in C_: C_[k]=f()
    return C_[k]
def cap(o): return o
def hoja(items,spp=40,ppu=200,ancho=16,mar=.36,seed=1,post=None,ss=1,pre=None):
    """items: (nombre,w,h,fn(R)); fn dibuja centrado en 0,0. Recorte exacto w x h"""
    reset(spp);C_.clear();pos=[];x=y=0;fila=0;W=0
    for n,w,h,f in items:
        if x+w+mar>ancho and x>0: x=0;y+=fila;fila=0
        pos.append((x+mar/2+w/2,y+mar/2+h/2));x+=w+mar;fila=max(fila,h+mar);W=max(W,x)
    H=y+fila
    if pre: pre()
    for i,((n,w,h,f),(cx,cy)) in enumerate(zip(items,pos)):
        R=np.random.default_rng(seed*1000+i);grupo(lambda:f(R),(cx,-cy,0))
    bpy.context.view_layer.update();k=ppu*ss;pw,ph=round(W*k),round(H*k);t=time.time()
    render('_hoja%d'%os.getpid(),pw,ph,pw/k,pw/k/2,-ph/k/2,crop=False);p='out/_hoja%d.png'%os.getpid();S=Image.open(p).convert('RGBA');os.remove(p)
    for (n,w,h,f),(cx,cy) in zip(items,pos):
        a=S.crop((round((cx-w/2)*k),round((cy-h/2)*k),round((cx-w/2)*k)+round(w*k),round((cy-h/2)*k)+round(h*k)))
        if ss!=1: a=a.resize((round(w*ppu),round(h*ppu)),Image.LANCZOS)
        if post: a=post(n,a)
        if a is not None: a.save(f'out/{n}.png')
    print('   hoja',items[0][0],len(items),(pw,ph),round(time.time()-t),flush=True)
def sector(r0,r1,a0,a1,h0,h1,mat,cx=0,cy=0,n=None,bis=.012):
    n=n or max(6,int((a1-a0)*r1/.04));a=np.linspace(a0,a1,n);pr_=[(r0,h0),(r0,h1-bis),(r0+bis,h1),(r1-bis,h1),(r1,h1-bis),(r1,h0)];v=[(cx+r*math.cos(t),cy+r*math.sin(t),z) for t in a for r,z in pr_];m=len(pr_);f=[(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j) for i in range(n-1) for j in range(m-1)]+[tuple(range(m)),tuple((n-1)*m+j for j in reversed(range(m)))]
    me=bpy.data.meshes.new('s');me.from_pydata(v,[],f);me.update();import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free();return link(me,mat)
