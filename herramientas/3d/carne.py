# Cuerpos por volumen: huesos y musculos suaves -> malla, con piel, escamas, pelo y ropa arrugada
from nave import *
import numba as nb
from skimage.measure import marching_cubes
@nb.njit(cache=True,fastmath=True)
def _d(px,py,pz,q):
    """distancia a una pieza q=[tipo,ax,ay,az,bx,by,bz,ra,rb,fz,R9...]"""
    if q[0]==0:
        z=(pz-q[3])/q[9]+q[3];ux=q[4]-q[1];uy=q[5]-q[2];uz=q[6]-q[3];wx=px-q[1];wy=py-q[2];wz=z-q[3];L=ux*ux+uy*uy+uz*uz
        h=0. if L<1e-12 else (wx*ux+wy*uy+wz*uz)/L;h=min(1.,max(0.,h));dx=wx-h*ux;dy=wy-h*uy;dz=wz-h*uz
        return (math.sqrt(dx*dx+dy*dy+dz*dz)-(q[7]+(q[8]-q[7])*h))*min(1.,q[9]),h
    wx=px-q[1];wy=py-q[2];wz=pz-q[3];x=q[10]*wx+q[11]*wy+q[12]*wz;y=q[13]*wx+q[14]*wy+q[15]*wz;z=q[16]*wx+q[17]*wy+q[18]*wz
    if q[0]==1:
        a=x/q[4];b=y/q[5];c=z/q[6];k0=math.sqrt(a*a+b*b+c*c);a/=q[4];b/=q[5];c/=q[6];k1=math.sqrt(a*a+b*b+c*c)
        return (k0*(k0-1)/k1 if k1>1e-9 else -min(q[4],q[5],q[6])),.5+.5*max(-1.,min(1.,y/q[5]))
    a=abs(x)-q[4]+q[7];b=abs(y)-q[5]+q[7];c=abs(z)-q[6]+q[7];o=math.sqrt(max(a,0)**2+max(b,0)**2+max(c,0)**2)+min(max(a,b,c),0.);return o-q[7],.5
@nb.njit(cache=True,fastmath=True,parallel=True)
def _campo(D,o,v,P,K,B):
    nx,ny,nz_=D.shape
    for i in nb.prange(nx):
        x=o[0]+i*v
        for m in range(len(P)):
            if x<B[m,0] or x>B[m,3]: continue
            j0=max(0,int((B[m,1]-o[1])/v));j1=min(ny,int((B[m,4]-o[1])/v)+2);k0=max(0,int((B[m,2]-o[2])/v));k1=min(nz_,int((B[m,5]-o[2])/v)+2)
            for j in range(j0,j1):
                for k in range(k0,k1):
                    d,_=_d(x,o[1]+j*v,o[2]+k*v,P[m]);k_=K[m,0];e=D[i,j,k]
                    if K[m,1]==0:
                        h=max(k_-abs(d-e),0.)/k_;D[i,j,k]=min(d,e)-h*h*k_*.25
                    elif K[m,1]==1:
                        d=-d;h=max(k_-abs(d-e),0.)/k_;D[i,j,k]=max(d,e)+h*h*k_*.25
        for m in range(len(P)):
            if K[m,1]==2:
                for j in range(ny):
                    for k in range(nz_):
                        d,_=_d(x,o[1]+j*v,o[2]+k*v,P[m])
                        if d>D[i,j,k]: D[i,j,k]=d
@nb.njit(cache=True,fastmath=True,parallel=True)
def _info(V,P,K,tau):
    n=len(V);I=np.zeros(n,np.int64);T=np.zeros(n);W=np.zeros((n,len(P)),np.float32)
    for i in nb.prange(n):
        b=1e9
        for m in range(len(P)):
            if K[m,1]!=0: continue
            d,h=_d(V[i,0],V[i,1],V[i,2],P[m])
            if d<b: b=d;I[i]=m;T[i]=h
            W[i,m]=d
        for m in range(len(P)): W[i,m]=math.exp(-(W[i,m]-b)/tau) if K[m,1]==0 else 0.
    return I,T,W
@nb.njit(cache=True,fastmath=True)
def _h(i,j,k,s):
    n=(i*374761393+j*668265263+k*2147483647+s*1274126177)&0xffffffff;n=((n^(n>>13))*1274126177)&0xffffffff;return ((n^(n>>16))&0xffff)/32767.5-1.
@nb.njit(cache=True,fastmath=True,parallel=True)
def ru(X,Y,Z,s,oc=3):
    """ruido 3D en -1..1"""
    n=len(X);O=np.zeros(n)
    for i in nb.prange(n):
        a=1.;f=1.;t=0.;w=0.
        for o in range(oc):
            x=X[i]*f;y=Y[i]*f;z=Z[i]*f;p=math.floor(x);q=math.floor(y);r=math.floor(z);u=x-p;v=y-q;c=z-r;u=u*u*(3-2*u);v=v*v*(3-2*v);c=c*c*(3-2*c);p=int(p);q=int(q);r=int(r);g=s+o*17
            t+=a*(((_h(p,q,r,g)*(1-u)+_h(p+1,q,r,g)*u)*(1-v)+(_h(p,q+1,r,g)*(1-u)+_h(p+1,q+1,r,g)*u)*v)*(1-c)+((_h(p,q,r+1,g)*(1-u)+_h(p+1,q,r+1,g)*u)*(1-v)+(_h(p,q+1,r+1,g)*(1-u)+_h(p+1,q+1,r+1,g)*u)*v)*c);w+=a;a*=.5;f*=2.03
        O[i]=t/w
    return O
class Cu:
    """monton de piezas que se funden; c = color hex"""
    def __init__(s): s.P=[];s.K=[];s.C=[];s.R=np.eye(3);s.t=np.zeros(3);s.e=1.;s.tag=[]
    def marco(s,t=(0,0,0),R=None,e=1.): s.t=np.array(t,float);s.R=np.eye(3) if R is None else np.array(R,float);s.e=e;return s
    def _p(s,a): return s.R@(np.array(a,float)*s.e)+s.t
    def cap(s,a,b,ra,rb=None,c='a08070',k=.03,fz=1.,m=0,tag=''):
        rb=ra if rb is None else rb;a,b=s._p(a),s._p(b);s.P.append([0,*a,*b,ra*s.e,rb*s.e,fz]+[0]*9);s.K.append([k*s.e,m]);s.C.append(c);s.tag.append(tag);return s
    def cad(s,pts,c='a08070',k=.03,fz=1.,tag=''):
        """cadena [(x,y,z,r)...]"""
        for p,q in zip(pts[:-1],pts[1:]): s.cap(p[:3],q[:3],p[3],q[3],c,k,fz,0,tag)
        return s
    def eli(s,p,r,c='a08070',k=.03,g=0,R=None,m=0,tag='',caja=0):
        M_=s.R@(rz(g) if R is None else np.array(R,float));r=np.array(r,float)*s.e;s.P.append([2 if caja else 1,*s._p(p),*r,caja*s.e,0,1,*M_.T.ravel()]);s.K.append([k*s.e,m]);s.C.append(c);s.tag.append(tag);return s
    def caja(s,p,r,c='808080',k=.004,g=0,b=.006,m=0,R=None,tag=''): return s.eli(p,r,c,k,g,R,m,tag,max(b,1e-4))
    def sub(s,f,infl=0.,c=None,k=None):
        """copia de las piezas cuyo tag cumple f, engordadas"""
        o=Cu()
        for p,q,co,t in zip(s.P,s.K,s.C,s.tag):
            if q[1]!=0 or not f(t): continue
            p=list(p)
            if p[0]==0: p[7]+=infl;p[8]+=infl
            else: p[4]+=infl;p[5]+=infl;p[6]+=infl
            o.P.append(p);o.K.append([k or q[0],0]);o.C.append(c or co);o.tag.append(t)
        return o
    def malla(s,vox,mat,col=None,dis=None,s_e=1.,tau=.012,piso=-.0,pelo=None,name='cu'):
        """col(V,N,I,T,C)->C lineal; dis(V,N,I,T)->desplazamiento; devuelve V,N,I,T,C"""
        P=np.array(s.P,float);K=np.array(s.K,float);n=len(P);B=np.zeros((n,6));mg=vox*2.5
        for m in range(n):
            q=P[m];e=K[m,0]+mg
            if K[m,1]==2: B[m]=[1e9]*3+[-1e9]*3;continue
            if q[0]==0: r=max(q[7],q[8]);lo=np.minimum(q[1:4],q[4:7])-[r,r,r*max(1,q[9])];hi=np.maximum(q[1:4],q[4:7])+[r,r,r*max(1,q[9])]
            else: M_=np.abs(q[10:19].reshape(3,3).T);h=M_@q[4:7];lo=q[1:4]-h;hi=q[1:4]+h
            B[m]=[*(lo-e),*(hi+e)]
        su=K[:,1]==0;lo=B[su,:3].min(0);hi=B[su,3:].max(0);lo[2]=max(lo[2],piso-vox*3);sh=np.ceil((hi-lo)/vox).astype(int)+1;D=np.full(sh,1.,np.float64);_campo(D,lo,vox,P,K,B)
        zz=lo[2]+np.arange(sh[2])*vox;D=np.maximum(D,(piso-zz)[None,None,:]);D[:,:,0]=np.maximum(D[:,:,0],vox)
        if D.min()>0: return None
        V,F,N,_=marching_cubes(D,0.,spacing=(vox,)*3,gradient_direction='ascent');V=(V+lo).astype(np.float64);N=N.astype(np.float64);j=np.linspace(0,len(V)-1,400).astype(int);ix=np.clip(((V[j]+N[j]*vox*1.5-lo)/vox).round().astype(int),0,np.array(D.shape)-1);N=N if D[ix[:,0],ix[:,1],ix[:,2]].mean()>0 else -N
        I,T,W=_info(V,P,K,tau);C0=np.array([c_(c) for c in s.C]);W=W/W.sum(1,keepdims=True);C=W@C0
        if dis is not None: V=V+N*dis(V,N,I,T)[:,None]
        if col is not None: C=col(V,N,I,T,C)
        n=len(V);me=bpy.data.meshes.new('%s%d'%(name,next(mar._ct)));me.vertices.add(n);me.vertices.foreach_set('co',V.astype(np.float32).ravel());m=len(F);me.loops.add(m*3);me.loops.foreach_set('vertex_index',F[:,::-1].astype(np.int32).ravel() if orient(V,F,N) else F.astype(np.int32).ravel());me.polygons.add(m);me.polygons.foreach_set('loop_start',np.arange(0,m*3,3,dtype=np.int32));me.update(calc_edges=True);me.polygons.foreach_set('use_smooth',np.ones(m,bool))
        a=me.color_attributes.new('col','FLOAT_COLOR','POINT');c4=np.ones((n,4),np.float32);c4[:,:3]=C.clip(0,1);a.data.foreach_set('color',c4.ravel());o=link(me,mat);o.name=me.name
        di=P[:,4:7]-P[:,1:4];di[P[:,0]!=0]=P[P[:,0]!=0][:,13:16]*-1;di/=np.linalg.norm(di,axis=1,keepdims=True)+1e-9;_,_,W2=_info(V,P,K,max(.03,tau*4)*s_e);dd=W2.astype(float)@di;dd/=np.linalg.norm(dd,axis=1,keepdims=True)+1e-9;s.V,s.N,s.I,s.T,s.Co,s.dir=V,N,I,T,C,dd;return s
    def pelo(s,n,l,w,cs,R,var=.2,al=.45,f=None,rizo=.25,grav=.25,mat=None,caer=None):
        """mechones: cintas curvas que siguen el hueso; f(V,I,T)->peso (0 = sin pelo) o (peso,largo)"""
        V,N,D=s.V,s.N,s.dir;p=np.ones(len(V));L=np.ones(len(V))
        if f: q=f(V,s.I,s.T);p,L=q if isinstance(q,tuple) else (q,L)
        p=p*(N[:,2]>-.35);p=p*(1+0*p)
        if p.sum()<=0: return
        i=R.choice(len(V),n,p=p/p.sum());v,no,d=V[i]+R.normal(0,.002,(n,3)),N[i],D[i].copy()
        if caer is not None: d=d*.4+np.array(caer)*.6
        d-=no*(d*no).sum(1,keepdims=True);d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-6
        le=l*L[i]*R.uniform(.55,1.15,n);x=ru(v[:,0]*9,v[:,1]*9,v[:,2]*9,3,2);g=x*rizo*2.2+R.normal(0,.16,n);c,q=np.cos(g),np.sin(g);d=np.c_[d[:,0]*c-d[:,1]*q,d[:,0]*q+d[:,1]*c,d[:,2]];di=d+no*al+R.normal(0,.10,(n,3));di/=np.linalg.norm(di,axis=1,keepdims=True)
        pts=[v];cur=di
        for k in range(3): pts.append(pts[-1]+cur*le[:,None]/3);cur=cur+np.array([0,0,-grav])+(-no*al*.35);cur/=np.linalg.norm(cur,axis=1,keepdims=True)
        pts=np.stack(pts,1);pts[...,2]=np.maximum(pts[...,2],.002);la=np.cross(d,no);la/=np.linalg.norm(la,axis=1,keepdims=True)+1e-6;ww=w*R.uniform(.6,1.3,n)[:,None]*np.array([1,.85,.55,.06]);A=pts-la[:,None]*ww[...,None];B=pts+la[:,None]*ww[...,None]
        q4=np.stack([A[:,:-1],A[:,1:],B[:,1:],B[:,:-1]],2).reshape(-1,4,3)
        base=s.Co[i] if cs is None else pal(R,n,cs,var);lu=(1+.35*x)*R.uniform(1-var,1+var,n);C=(base*lu[:,None])[:,None,:]*np.array([.62,.95,1.18])[None,:,None];quads('pe%d'%next(mar._ct),q4,C.reshape(-1,3).clip(0,1),mat or leafmat(.18,.62))
def orient(V,F,N):
    f=F[len(F)//2::max(1,len(F)//200)];n=np.cross(V[f[:,1]]-V[f[:,0]],V[f[:,2]]-V[f[:,0]]);return (n*N[f[:,0]]).sum()<0
def rz(g): c,s=math.cos(g),math.sin(g);return np.array([[c,-s,0],[s,c,0],[0,0,1.]])
def rx(g): c,s=math.cos(g),math.sin(g);return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def ry(g): c,s=math.cos(g),math.sin(g);return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def n3(V,f,s,oc=3): f=np.broadcast_to(np.array(f,float),3);return ru(V[:,0]*f[0]+s*7.3,V[:,1]*f[1]+s*3.1,V[:,2]*f[2]+s*1.7,s,oc)
VC=lambda m:m.n('ShaderNodeVertexColor',layer_name='col').outputs[0]
def PIEL(k=1.,ru_=.48,e=1.):
    """piel lisa con poros, manchas y sangre bajo la piel"""
    def f():
        m=M('pi');v=m.coord();a=m.noise(v,9*k,8,.65);b=m.noise(v,42*k,8,.7);c=m.mix(1.,VC(m),m.ramp(a,[(.30,(.62,.60,.62)),(.52,(1,1,1)),(.72,(1.16,1.08,1.02))]),'MULTIPLY');c=m.mix(1.,c,m.ramp(b,[(.35,(.80,.78,.78)),(.6,(1.06,1.06,1.06))]),'MULTIPLY');c=m.mix(1.,c,ao(m,.05*e,.8),'MULTIPLY');m.base(c,ru_);m.p.inputs['Subsurface Weight'].default_value=.12;m.p.inputs['Subsurface Radius'].default_value=(.8,.3,.2);m.p.inputs['Subsurface Scale'].default_value=.015*e;m.p.inputs['Specular IOR Level'].default_value=.4;m.bump(b,.35,.006*e);return m.m
    return mt('piel%g%g%g'%(k,ru_,e),f)
def ESC(sc=40,ru_=.5,e=1.,osc=.45,b=.012):
    """escamas"""
    def f():
        m=M('es');v=m.coord();w=m.n('ShaderNodeTexVoronoi');w.feature='DISTANCE_TO_EDGE';w.inputs['Scale'].default_value=sc;m.l(v,w.inputs['Vector']);w2=m.n('ShaderNodeTexVoronoi');w2.inputs['Scale'].default_value=sc;m.l(v,w2.inputs['Vector']);ed=m.ramp(w.outputs[0],[(0,(osc,osc,osc)),(.10,(1,1,1))]);a=m.noise(v,3.2/e,8,.65);c=m.mix(1.,VC(m),ed,'MULTIPLY');c=m.mix(.35,c,m.ramp(w2.outputs[1],[(0,(.45,.45,.45)),(1,(1.35,1.35,1.3))]),'MULTIPLY');c=m.mix(1.,c,m.ramp(a,[(.32,(.60,.60,.62)),(.52,(1,1,1)),(.70,(1.22,1.18,1.1))]),'MULTIPLY');c=m.mix(1.,c,ao(m,.10*e,.8),'MULTIPLY');m.base(c,ru_);h=m.ramp(w.outputs[0],[(0,(0,0,0)),(.16,(1,1,1))]);m.bump(h,.55,b*e);return m.m
    return mt('esc%g%g%g%g'%(sc,ru_,e,osc),f)
def PANO(tr=90,ru_=.92,e=1.):
    def f():
        m=M('pa');v=m.coord();a=m.noise(v,7,8,.7);b=m.noise(v,tr,6,.7);c=m.mix(1.,VC(m),m.ramp(a,[(.32,(.60,.58,.56)),(.52,(1,1,1)),(.72,(1.18,1.16,1.12))]),'MULTIPLY');c=m.mix(1.,c,m.ramp(b,[(.35,(.72,.72,.72)),(.62,(1.12,1.12,1.12))]),'MULTIPLY');c=m.mix(1.,c,ao(m,.045*e,.85),'MULTIPLY');m.base(c,ru_);m.p.inputs['Specular IOR Level'].default_value=.2;m.bump(b,.5,.005);return m.m
    return mt('pano%g%g%g'%(tr,ru_,e),f)
def CUERO(e=1.):
    def f():
        m=M('cu');v=m.coord();a=m.noise(v,8,8,.7);b=m.noise(v,34,8,.75);c=m.mix(1.,VC(m),m.ramp(a,[(.32,(.50,.48,.46)),(.52,(1,1,1)),(.70,(1.45,1.35,1.22))]),'MULTIPLY');c=m.mix(filo(m,.008,.006,.2),c,'a8865c');c=m.mix(1.,c,ao(m,.045*e,.85),'MULTIPLY');m.base(c,.52);m.bump(b,.45,.008);return m.m
    return mt('cuero%g'%e,f)
def PLACA(ox=.3,ru_=.36,e=1.,met=.9):
    """metal pintado o desnudo con el color de los vertices, filos gastados y oxido"""
    def f():
        m=M('pl');v=m.coord();a=m.noise(v,5/e,9,.72);b=m.noise(v,26/e,8,.7);r=m.ramp(a,[(.62-ox*.4,(0,0,0)),(.72-ox*.3,(.9,.9,.9))]);c=m.mix(1.,VC(m),m.ramp(b,[(.32,(.62,.62,.62)),(.6,(1.12,1.12,1.12))]),'MULTIPLY');c=m.mix(filo(m,.010*e,.008,.2),c,'b9b4aa');c=m.mix(r,c,m.ramp(b,[(.35,'2c160c'),(.65,'7a4322')]));c=m.mix(1.,c,ao(m,.07*e,.85),'MULTIPLY');m.base(c,ru_);m.l(m.mix(r,(met,)*3,(.05,.05,.05)),m.p.inputs['Metallic']);m.l(m.mix(r,(ru_,)*3,(.9,.9,.9)),m.p.inputs['Roughness']);m.bump(b,.35,.006*e);return m.m
    return mt('plac%g%g%g%g'%(ox,ru_,e,met),f)
def QUI(ru_=.25,e=1.):
    def f():
        m=M('qu');v=m.coord();a=m.noise(v,6/e,8,.7);b=m.noise(v,30/e,8,.75);c=m.mix(1.,VC(m),m.ramp(a,[(.32,(.50,.50,.52)),(.55,(1,1,1)),(.72,(1.4,1.3,1.2))]),'MULTIPLY');c=m.mix(1.,c,ao(m,.08*e,.8),'MULTIPLY');m.base(c,ru_);m.p.inputs['Coat Weight'].default_value=.35;m.bump(b,.4,.008*e);return m.m
    return mt('quit%g%g'%(ru_,e),f)
def OSEO(e=1.):
    def f():
        m=M('os');v=m.coord();a=m.noise(v,7/e,9,.72);b=m.noise(v,34/e,8,.75);c=m.mix(1.,VC(m),m.ramp(a,[(.36,(.42,.34,.24)),(.54,(1,1,1)),(.72,(1.10,1.08,1.02))]),'MULTIPLY');c=m.mix(1.,c,ao(m,.06*e,.9),'MULTIPLY');m.base(c,.6);m.bump(b,.5,.008*e);return m.m
    return mt('oseo%g'%e,f)
def charco(x,y,r,seed=1,c='240403',al=.84,est=1.,g=0,z=.002,n_=9,ru_=.22):
    """mancha oscura en el piso, seca en la orilla"""
    n=300;t=np.linspace(-1,1,n);X,Y=np.meshgrid(t,t);q=np.random.default_rng(seed);F=np.zeros((n,n))
    for i in range(n_): a=q.uniform(0,TA);d=q.uniform(0,.45);w=q.uniform(.12,.34);F+=np.exp(-((X-d*math.cos(a))**2+(Y-d*math.sin(a))**2)/w**2)*q.uniform(.5,1)
    for i in range(9): a=q.uniform(0,TA);d=q.uniform(.6,.86);w=q.uniform(.006,.018);F+=np.exp(-((X-d*math.cos(a))**2+(Y-d*math.sin(a))**2)/w**2)*1.1
    F+=.13*nz((n,n),(16,16),seed)+.05*nz((n,n),(5,5),seed+1);F*=np.clip((1-np.hypot(X,Y))/.10,0,1);A=((F-.50)/.10).clip(0,1);o=((F-.50)/.35).clip(0,1);C=lerp(c_(c)*.55,c_(c),o)*(1+.12*nz((n,n),(7,7),seed+2))[...,None];im=np.dstack([C.clip(0,1),A*al*(.72+.28*o)]).astype(np.float32)
    def f():
        m=M('ch');i_=bpy.data.images.new('ch%d'%next(mar._ct),n,n,alpha=True,float_buffer=True);i_.colorspace_settings.name='Non-Color';i_.alpha_mode='CHANNEL_PACKED';i_.pixels.foreach_set(im.ravel());i_.pack();t=m.n('ShaderNodeTexImage');t.image=i_;m.base('000000',ru_);m.l(t.outputs[0],m.p.inputs['Base Color']);m.l(t.outputs[1],m.p.inputs['Alpha']);m.p.inputs['Specular IOR Level'].default_value=.35;return m.m
    me=bpy.data.meshes.new('ch%d'%next(mar._ct));me.from_pydata([(-r,-r*est,0),(r,-r*est,0),(r,r*est,0),(-r,r*est,0)],[],[(0,1,2,3)]);uv=me.uv_layers.new(name='uv');uv.data.foreach_set('uv',[0,0,1,0,1,1,0,1]);o=link(me,f());o.location=(x,y,z);o.rotation_euler=(0,0,g);o.visible_shadow=False
def mancha(V,C,p,r,c='2e0504',s=5,f=.86):
    """mancha oscura e irregular sobre la ropa, la piel o el pelo"""
    e=1/max(r*8,.4);d=np.linalg.norm((V-np.array(p))*np.array([1,1,.5]),axis=1)/r+.55*n3(V,11*e,s)+.30*n3(V,34*e,s+1);w=((1.-d)/.45).clip(0,1)**.8*f;return C*(1-w[:,None])+c_(c)*w[:,None]*(.9+.35*n3(V,30,s+2))[:,None]
def arruga(V,N,I,T,P,a=.006,s=3,fr=26):
    """pliegues: van a lo ancho de cada hueso"""
    P=np.array(P);u=P[I,4:7]-P[I,1:4];e=P[I,0]!=0;u[e]=P[I][e][:,13:16];L=np.linalg.norm(u,axis=1,keepdims=True)+1e-9;u/=L;w=V-P[I,1:4];al=(w*u).sum(1);pe=w-u*al[:,None];wa=ru(V[:,0]*7+s,V[:,1]*7,V[:,2]*7,s+8,2);x=ru(al*fr*.8+I*3.7+wa*2.2,pe[:,0]*fr*.42+I+wa,pe[:,1]*fr*.42+pe[:,2]*fr*.4,s,2);y=ru(V[:,0]*13+s,V[:,1]*13,V[:,2]*13,s+5,3);m=(.55+1.1*ru(V[:,0]*5,V[:,1]*5+s,V[:,2]*5,s+6,1)).clip(.1,1.2);return a*(1.05*m*(1-np.abs(x)*2.6)+.6*y)
def manta(pts,mat,c1,c2,z=.012,am=.018,s=1,fr=9,g=0,n=260,bor=.03,zf=None):
    """tela tirada en el piso (capa, manta): contorno en puntos, con pliegues"""
    G=suave(Polygon(pts).buffer(0),.02);a,b,c,d=G.bounds;h=max(c-a,d-b);nx,ny=max(20,int(n*(c-a)/h)),max(20,int(n*(d-b)/h));X,Y=np.meshgrid(np.linspace(a-.02,c+.02,nx),np.linspace(b-.02,d+.02,ny));V=np.c_[X.ravel(),Y.ravel(),np.zeros(X.size)];k,q=math.cos(g),math.sin(g);U=V@np.array([[k,-q,0],[q,k,0],[0,0,1]]);wa=ru(V[:,0]*5,V[:,1]*5,V[:,2],s+9,2);x=ru(U[:,0]*fr+wa*1.3,U[:,1]*fr*.18,V[:,2]+s,s,3);h_=(1-np.abs(x)*2).clip(-1,1);fi=ru(V[:,0]*30,V[:,1]*30,V[:,2],s+2,2);Z=z+am*(h_*.5+.5)+am*.12*fi+ (zf(X,Y).ravel() if zf else 0);e=ru(V[:,0]*22,V[:,1]*22,V[:,2],s+4,2)*bor;di=np.array([G.exterior.distance(p) for p in shapely.points(V[:,:2])]) if 0 else shapely.distance(G.exterior,shapely.points(V[:,:2]));inn=shapely.contains_xy(G,V[:,0],V[:,1]);K=(np.where(inn,di,-di)+e>0).reshape(X.shape);C=lerp(c_(c1),c_(c2),(.5+.28*h_+.14*fi).clip(0,1)).reshape(*X.shape,3);return grid(X,Y,Z.reshape(X.shape),C,mat,K)
def tubo_(P,r,c,mat=None): soga(P,r,mat or mt('tb'+c,lambda:colmat2(c)),lados=8)
def FUE(c,e): return mt('fue%s%g'%(c,e),lambda:(lambda m:(m.base('000000',1.),m.p.inputs['Specular IOR Level'].__setattr__('default_value',0),m.p.inputs['Emission Color'].__setattr__('default_value',(*S(c),1)),m.p.inputs['Emission Strength'].__setattr__('default_value',e),m.m)[4])(M('fu')))
