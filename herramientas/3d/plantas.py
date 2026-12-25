from lib import *
def crown(seed,cs,R0=1.0,npuff=34,n=60000,size=.075,h=.75,inner='141d0b'):
    R=np.random.default_rng(seed);C=[];mat=leafmat();k=0
    while len(C)<npuff and k<5000:
        k+=1;a=R.uniform(0,6.283);r=math.sqrt(R.random())*.78*R0;z=h*R0*math.sqrt(max(0,1-(r/R0)**2))*R.uniform(.75,1.05);q=R.uniform(.20,.34)*R0;c=np.array([r*math.cos(a),r*math.sin(a),z])
        if all(np.linalg.norm(c-d[0])>.62*(q+d[1])*.8 for d in C): C.append((c,q,R.uniform(.72,1.25)))
    A=np.array([c[1]**2 for c in C]);A/=A.sum();im=M('in').base(inner,1).m;Ps=[];Ns=[];Cs=[]
    for (c,q,v),f in zip(C,A):
        m=int(n*f);d=R.normal(size=(m,3));d[:,2]=np.abs(d[:,2])*1.0-.25;d/=np.linalg.norm(d,axis=1,keepdims=True)
        lump=1+.22*np.array([noise.noise(Vector(x*3.2+c*9)) for x in d]);rr=q*lump*R.uniform(.80,1.10,m);P=c+d*rr[:,None]*np.array([1,1,.85]);N=d*.8+R.normal(size=(m,3))*.45+np.array([0,0,.55])
        Ps.append(P);Ns.append(N);Cs.append(pal(R,m,cs)*v);ico(q*.78,3,im,tuple(c))
    leaves(np.concatenate(Ps),np.concatenate(Ns),size*R0,R,np.concatenate(Cs),mat)
def tree(name,seed,cs):
    reset();crown(seed,cs);render(name,1000,1000,2.5)
def pine(name,seed,cs):
    reset();R=np.random.default_rng(seed);P=[];T=[];C=[];bark=M('b').base('4a3625',.9).m;L=15
    cyl(.05,2.6,bark,(0,0,1.1),r2=.01)
    base=np.array([S(x) for x in cs])
    for lv in range(L):
        t=lv/(L-1);z=.1+2.3*t;ln=1.02*(1-t)**.8+.06;nb=max(5,int(10-5*t));o=R.uniform(0,6.28)
        for b in range(nb):
            a=o+b*6.283/nb+R.uniform(-.2,.2);l=ln*R.uniform(.82,1.08);d=np.array([math.cos(a),math.sin(a),0]);sd=np.array([-d[1],d[0],0]);nt=max(5,int(l*24));sh=R.uniform(.75,1.2)
            tw=[(np.array([0,0,z])+d*l*.05,d,l*.95)]
            for i in range(1,nt):
                u=i/nt;p=np.array([0,0,z])+d*l*u;s=1 if i%2 else -1;w=l*.42*(1-u)**.75*min(1,u*4)+.03
                tw.append((p,d*.75+sd*s*.75,w))
            for p,q,w in tw:
                q=q/np.linalg.norm(q);m=int(w*330)+6;u=R.random(m);pp=p+q*w*u[:,None];rr=np.linalg.norm(pp[:,:2],axis=1);pp[:,2]-=.32*rr**1.5+.0
                nd=q*.8+R.normal(size=(m,3))*.6;nd/=np.linalg.norm(nd,axis=1,keepdims=True);P.append(pp);T.append(nd)
                f=np.clip(u*.55+R.random(m)*.45,0,1)[:,None];i=(f*(len(base)-1)).astype(int).clip(0,len(base)-2);g=f*(len(base)-1)-i;C.append((base[i[:,0]]*(1-g)+base[i[:,0]+1]*g)*sh*(.7+.5*t))
    P=np.concatenate(P);T=np.concatenate(T);C=np.concatenate(C);n=len(P);s=R.uniform(.045,.075,(n,1));b=np.cross(T,np.array([0,0,1.]));b/=np.linalg.norm(b,axis=1,keepdims=True)+1e-6;w=.0075
    quads('n',np.stack([P-b*w,P+b*w,P+T*s+b*w*.3,P+T*s-b*w*.3],1),C,leafmat(.15,.5));print('agujas',n);render(name,1000,1000,2.4)
def bush(name,seed,cs,fl=None):
    reset();crown(seed,cs,.6,12,13000,.13,.6);
    if fl:
        R=np.random.default_rng(seed);dg=bpy.context.evaluated_depsgraph_get();sc=bpy.context.scene;w=M('f').base(fl,.6).m;y=M('y').base('d9a21e',.7).m
        for _ in range(60):
            a=R.uniform(0,6.28);r=math.sqrt(R.random())*.5;h=sc.ray_cast(dg,Vector((r*math.cos(a),r*math.sin(a),5)),Vector((0,0,-1)))
            if h[0]:
                p=h[1];q=R.uniform(0,6.28)
                for i in range(5): ico(.021,2,w,(p.x+.022*math.cos(q+i*1.257),p.y+.022*math.sin(q+i*1.257),p.z+.02),scale=(1,1,.35))
                ico(.011,2,y,(p.x,p.y,p.z+.028))
    render(name,700,700,1.6)
