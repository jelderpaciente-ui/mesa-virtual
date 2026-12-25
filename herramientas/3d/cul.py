from maz import *
def tierra(R,L=2.5,W=2.0,n=5,surco=.055):
    a,b=700,560;x=np.linspace(-L/2,L/2,a);y=np.linspace(-W/2,W/2,b);X,Y=np.meshgrid(x,y);q=[nz((b,a),s,i+2) for i,s in enumerate((22,7,2.2))];Z=surco*np.cos(Y/W*n*2*math.pi+math.pi*(n+1))+.012*q[0]+.012*q[1]+.008*q[2];C=lerp(c_('2b1c11'),c_('77563a'),(.45+4*Z+.08*q[1]+.07*q[2]).clip(0,1));e=np.minimum(L/2-np.abs(X),W/2-np.abs(Y))+.02*q[0]+.012*q[1];grid(X,Y,Z,C,colmat(.95,.7,35,.2),e>.03);return[(-W/2+(i+.5)*W/n) for i in range(n)]
def hojam(w=.5,l=1,arch=.35,cup=.25,wav=.05,seed=1,cs=('2c4a1c','6f9440'),vein='b7c98a'):
    n,k=26,17;t=np.linspace(0,1,n);s=np.linspace(-1,1,k);S_,T=np.meshgrid(s,t);W=w*np.sin(np.pi*np.clip(T,0,1)**.75)**.7;R=np.random.default_rng(seed);z=arch*np.sin(T*2.2)+cup*W*S_**2+wav*np.sin(T*17+S_*3)*np.abs(S_)*W*2;v=np.exp(-(S_/.07)**2)+.45*np.exp(-(((T*7-np.abs(S_)*1.3)%1-.5)/.10)**2)*(np.abs(S_)>.05);C=lerp(c_(cs[0]),c_(cs[1]),(.35+.4*T+.08*nz((n,k),2,seed)).clip(0,1));C=lerp(C,c_(vein),(v*.55).clip(0,.8));return grid(S_*W*.5,T*l,z*l,C,leafmat(.3,.5))
def trigo(nm='cultivo_trigo',cs=('8a6420','c79a3e','e6c878'),cor=1):
    R=np.random.default_rng(1);tierra(R,surco=.02);n=26000;P=np.c_[R.uniform(-1.2,1.2,n),R.uniform(-.95,.95,n),np.zeros(n)];P[:,1]=np.round((P[:,1]+1)*13)/13-1+R.normal(0,.018,n);v=1+.1*np.sin(P[:,0]*3+P[:,1]*2);w=.10*np.sin(P[:,0]*2.2+1)+.06
    a=R.normal(-.5,.7,n);h=R.uniform(.32,.45,n);tip=P+np.c_[np.cos(a)*(.06+w*.4),np.sin(a)*(.06+w*.4),h];b=np.c_[-np.sin(a),np.cos(a),0*a]*.0035;C=pal(R,n,cs,.15)*v[:,None];mt=leafmat(.25,.6);quads('t',np.stack([P-b,P+b,tip+b,tip-b],1),C*.75,mt)
    d=np.c_[np.cos(a),np.sin(a),R.uniform(-.1,.5,n)];d/=np.linalg.norm(d,axis=1,keepdims=True);side=np.c_[-np.sin(a),np.cos(a),0*a]
    for j in range(5):
        for s in(-1,1): c=tip+d*(.012*j);l=(d*.8+side*s*.55+np.array([0,0,.25]))*.021;w_=side*.0055+np.array([0,0,.003]);quads('e',np.stack([c,c+l*.5-w_,c+l,c+l*.5+w_],1),C*R.uniform(.9,1.2,(n,1)),mt)
    fit(nm,480)
def filas(R,Y,paso,j=.03,L=2.5):
    for y in Y:
        x=-L/2+paso*.6
        while x<L/2-paso*.45: yield x+R.normal(0,j),y+R.normal(0,j*.7);x+=paso
def repollo(nm,cs,cs2,seed=2):
    R=np.random.default_rng(seed);Y=tierra(R);H=[hojam(.85,1,.25,.45,.09,i,cs) for i in range(3)];I=[hojam(1.0,1,.75,.6,.05,i+5,cs2) for i in range(3)]
    for x,y in filas(R,Y,.40):
        s=R.uniform(.85,1.1)*.19;o=R.uniform(0,6.28)
        for i in range(17): t=i/17;inst((H if i<10 else I)[i%3],(x,y,.05+.09*t),(.15+.75*t,0,o+i*2.4),s*(1.05-.55*t))
        ico(.055,4,H[0].data.materials[0] if 0 else colmat2(cs2[1]),(x,y,.14),lambda v:1+.06*noise.noise(v*4))
    for h in H+I: bpy.data.objects.remove(h)
    fit(nm,480)
def zanahoria():
    R=np.random.default_rng(3);Y=tierra(R,n=6);nr=M('z').base('c8590f',.55).m;P=[];N=[]
    for x,y in filas(R,Y,.17,.02):
        ico(.03,4,nr,(x,y,.055),None,(1,1,.8));
        for f in range(9):
            a=R.uniform(0,6.28);l=R.uniform(.10,.17);m=22;t=np.linspace(.15,1,m);q=np.c_[x+np.cos(a)*l*t,y+np.sin(a)*l*t,.07+.12*np.sin(t*2)];q=np.repeat(q,4,0)+R.normal(0,.011,(m*4,3));P.append(q)
    P=np.concatenate(P);leaves(P,R.normal(size=P.shape)*.5+[0,0,.8],.017,R,pal(R,len(P),['2c5417','4d7f28','80ad48']),leafmat(.35),.35);fit('cultivo_zanahorias',480)
def calabazam(h1='8f3d0a',h2='d9791c'):
    n,k=60,160;f=np.linspace(0,math.pi,n);a=np.linspace(0,6.2832,k);A,F=np.meshgrid(a,f);g=np.abs(np.sin(A*5))**.6;r=(1+.0*A)*(.84+.16*g);r=r*(1-.22*np.exp(-(F/.35)**2));C=lerp(c_(h1),c_(h2),(g*.8+.1*nz((n,k),5,2)).clip(0,1));return grid(r*np.sin(F)*np.cos(A),r*np.sin(F)*np.sin(A),r*np.cos(F)*.72,C,colmat(.4,.15,20))
def calabaza():
    R=np.random.default_rng(4);tierra(R,n=4,surco=.035);K=calabazam();H=[hojam(1.15,1,.2,.3,.10,i,('25401a','557a35')) for i in range(3)];st=colmat2('5d6a30');P=[]
    for i in range(900):
        x,y=R.uniform(-1.05,1.05),R.uniform(-.8,.8);r=R.uniform(.11,.2)
        if len(P)<19 and all(math.hypot(x-a,y-b)>(r+c)*1.12 for a,b,c in P):P.append((x,y,r))
    for x,y,r in P: inst(K,(x,y,r*.6),(R.normal(0,.2),R.normal(0,.2),R.uniform(0,6)),r);rope([(x,y,r*1.15),(x+.02,y+.01,r*1.5),(x+.07,y+.05,r*1.55)],.016,st)
    for i in range(170):
        x,y=R.uniform(-1.15,1.15),R.uniform(-.92,.92)
        if any(math.hypot(x-a,y-b)<c*.95 for a,b,c in P): continue
        inst(H[i%3],(x,y,.10+R.uniform(0,.07)),(R.normal(0,.2),R.normal(0,.2),R.uniform(0,6)),R.uniform(.13,.23))
    for i in range(14):
        x,y,r=P[i%len(P)];a=R.uniform(0,6);pts=[(x+math.cos(a+.5*math.sin(t*4))*t*.6,y+math.sin(a+.5*math.sin(t*4))*t*.6,.09) for t in np.linspace(0,1,9)];rope([(max(-1.2,min(1.2,p)),max(-.95,min(.95,q)),z) for p,q,z in pts],.009,st)
    for h in H+[K]: bpy.data.objects.remove(h)
    fit('cultivo_calabazas',480)
def calabaza1(): K=calabazam();rope([(0,0,.55),(.03,.02,.85),(.16,.10,.93)],.085,colmat2('5d6a30'));fit('cultivo_calabaza_suelta',300)
def maiz():
    R=np.random.default_rng(5);Y=tierra(R);H=[hojam(.16,1,.55,.6,.12,i,('2f5219','7da043'),'c5d594') for i in range(4)];st=colmat2('6d8a3a');bo=colmat2('c9a24a');mz=colmat2('d9a92a');Q=[];D=[]
    for x,y in filas(R,Y,.24):
        cyl(.012,.7,st,(x,y,.35),seg=10);o=R.uniform(0,6.28)
        for i in range(9): inst(H[i%4],(x,y,.12+i*.06),(.25+R.uniform(0,.25),0,o+i*3.14+R.normal(0,.5)),R.uniform(.20,.30))
        m=26;a=R.uniform(0,6.28,m);t=R.uniform(.2,1,m);Q.append(np.c_[x+np.cos(a)*.05*t,y+np.sin(a)*.05*t,.70+.09*(1-t)])
        ico(.02,3,mz,(x+.035*math.cos(o),y+.035*math.sin(o),.5),None,(1,1,2.4),(.4,0,o))
    Q=np.concatenate(Q);leaves(Q,R.normal(size=Q.shape)+[0,0,1],.026,R,pal(R,len(Q),['8a6a2c','d3b366']),leafmat(.2),.35)
    for h in H: bpy.data.objects.remove(h)
    fit('cultivo_maiz',480)
def tomate():
    global INNER
    R=np.random.default_rng(6);Y=tierra(R,n=4);W=wood(axis=2,sc=2);rd=[M('t').base(h,.18).m for h in('a01408','c23a10')];P=[]
    for x,y in filas(R,Y,.30,.015):
        cyl(.012,.5,W,(x,y,.25),seg=8);m=420;d=R.normal(size=(m,3));d/=np.linalg.norm(d,axis=1,keepdims=True);q=d*(R.random((m,1))**.4)*[.155,.155,.19]+[x,y,.24];P.append(q)
        for i in range(8): a=R.uniform(0,6.28);r=R.uniform(.05,.15);ico(R.uniform(.02,.031),3,rd[int(R.random()<.3)],(x+r*math.cos(a),y+r*math.sin(a),.24+.21*math.sqrt(max(0,1-(r/.16)**2))),None,(1,1,.85))
    P=np.concatenate(P);leaves(P,R.normal(size=P.shape)*.6+[0,0,.7],.055,R,pal(R,len(P),['24451a','416b2a','6a9140']),leafmat(.3),.55);fit('cultivo_tomates',480)
def girasol():
    R=np.random.default_rng(7);Y=tierra(R,n=4);H=[hojam(.9,1,.2,.2,.05,i,('27491a','55802f')) for i in range(2)];pe=hojam(.34,1,.15,.2,.02,4,('b06a08','eebb1e'),'d99a14');ce=colmat2('2e1a0c');st=colmat2('5b7a30')
    for x,y in filas(R,Y,.36,.025):
        o=R.uniform(0,6);z=.55
        for i in range(5): inst(H[i%2],(x,y,.2+i*.05),(.05,0,o+i*2.4),R.uniform(.15,.2))
        for r in range(2):
            for i in range(17): inst(pe,(x+.045*math.cos(o+i*.3696+r*.18+1.5708),y+.045*math.sin(o+i*.3696+r*.18+1.5708),z+.006*r),(.10+.12*r,0,o+i*.3696+r*.18),.098-.014*r)
        ico(.058,4,ce,(x,y,z+.01),lambda v:1+.05*noise.noise(v*14),(1,1,.35));aro(x,y,z+.018,.042,.008,colmat2('6b3d10'))
    for h in H+[pe]: bpy.data.objects.remove(h)
    fit('cultivo_girasoles',480)
def arada(): R=np.random.default_rng(8);tierra(R);fit('cultivo_tierra_arada',480)
def brotes():
    R=np.random.default_rng(9);Y=tierra(R,n=6);H=[hojam(.45,1,.4,.3,.02,i,('3a6a1c','8fbf4a')) for i in range(2)]
    for x,y in filas(R,Y,.16,.015):
        o=R.uniform(0,6)
        for i in range(4): inst(H[i%2],(x,y,.05),(.35,0,o+i*1.57),R.uniform(.05,.08))
    for h in H: bpy.data.objects.remove(h)
    fit('cultivo_brotes',480)
def espanta():
    R=np.random.default_rng(10);W=wood(axis=0,sc=2);cyl(.03,1.7,W,(0,0,.6),(0,1.5708,0),seg=14);pa=['7a5a1e','b8923e','dcc07a'];
    for s in(-1,1):
        n=260;P=np.c_[np.full(n,s*.72),R.normal(0,.035,n),.6+R.normal(0,.03,n)];d=np.c_[s*R.uniform(.12,.26,n),R.normal(0,.05,n),R.normal(0,.05,n)];b=np.array([0,.005,0.003]);quads('p',np.stack([P-b,P+b,P+d+b*.5,P+d-b*.5],1),pal(R,n,pa),leafmat(.2))
    c1,c2=c_('2f4a66'),c_('8a3a22');tela(-.72,.72,-.17,.17,lambda X,Y:.66+.05*np.cos(Y*9)-.25*(np.abs(Y)/.17)**6*.4,lambda X,Y:np.where((((X*7)%1<.16)|((Y*9)%1<.2))[...,None],c2*.8,c1),4,amp=.02);tela(-.24,.24,-.42,.17,lambda X,Y:.70+.03*np.cos(X*8)-.12*(np.abs(X)/.24)**8,lambda X,Y:np.where((((X*7)%1<.16)|((Y*9)%1<.2))[...,None],c2*.8,c1),8,amp=.02)
    a=np.linspace(0,6.2832,240);r=np.linspace(0,1,120);A,Q=np.meshgrid(a,r);w=nz((120,240),14,3)*.02;Z=.95+np.where(Q<.42,.22*(1-(Q/.42)**4)**.5,0)+.05*Q*np.sin(A*2)+w*Q;f=.5+.18*np.sin(Q*95)+.12*np.sin(A*70)+.05*nz((120,240),2,4);C=lerp(c_('7a5c24'),c_('d0ac5c'),f.clip(0,1));C=np.where(((Q>.40)&(Q<.47))[...,None],c_('5a1f14'),C);grid(.33*Q*np.cos(A),.33*Q*np.sin(A)+.10,Z,C,colmat(.9,.4,40));fit('cultivo_espantapajaros',560)
def heno():
    R=np.random.default_rng(11);pa=['8a6a24','c4a04a','e4cc88']
    def paca(x,y,L,W,H,rot):
        def f():
            box('h',L,W,H,(0,0,H/2),colmat2('a9853a'),(0,0,0),.03);n=15000;P=np.c_[R.uniform(-L/2,L/2,n),R.uniform(-W/2,W/2,n),np.full(n,H)+R.uniform(-.01,.02,n)];e=R.random(n)<.28;s=R.choice([-1,1],n);P[e,1]=(s*W/2)[e];P[e,2]=R.uniform(0,H,n)[e];a=R.normal(0,.55,n);l=R.uniform(.03,.09,n)[:,None];d=np.c_[np.cos(a),np.sin(a),R.normal(0,.18,n)]*l;b=np.c_[-np.sin(a),np.cos(a),0*a]*.0032;quads('p',np.stack([P-b,P+b,P+d+b,P+d-b],1),pal(R,n,pa,.2),leafmat(.15))
            for q in(-.25,.25): rope([(q*L,-W/2-.01,0),(q*L,-W/2-.01,H),(q*L,-W/2+.03,H+.022),(q*L,W/2-.03,H+.022),(q*L,W/2+.01,H),(q*L,W/2+.01,0)],.009,cuerda())
        grupo(f,(x,y,0),rot)
    paca(-.45,.2,.8,.42,.36,.1);paca(.48,.25,.8,.42,.36,-.15);paca(.0,-.27,.8,.42,.36,.03);fit('cultivo_pacas_de_heno',520)
def cerca(nm,esq=0):
    R=np.random.default_rng(12);W=[wood('3c3025','6b5844','978168',0,1.4)];W1=[wood('3c3025','6b5844','978168',1,1.4)]
    for y,z in((-.045,.3),(.045,.52)): tabla(R,2.4,.055,.09,(0,y,z),mats=W)
    for x in(-1.15,-.38,.38,1.15): box('p',.11,.11,.75,(x,0,.37),wood(axis=2),(R.normal(0,.03),R.normal(0,.03),R.normal(0,.1)),.015)
    if esq:
        for x,z in((-1.195,.3),(-1.105,.52)): tabla(R,.055,2.3,.09,(x,-1.15,z),mats=W1)
        for y in(-.77,-1.53,-2.28): box('p',.11,.11,.75,(-1.15,y,.37),wood(axis=2),(0,0,.1),.015)
    fit(nm)
J=dict(trigo=trigo,repollo=lambda:repollo('cultivo_repollos',('2f5a35','7fa56a'),('6d9a55','bcd28e')),lomb=lambda:repollo('cultivo_repollo_morado',('2a2340','6a4a7a'),('5a2a5a','8f5590'),5),zanahoria=zanahoria,calabaza=calabaza,calabaza1=calabaza1,maiz=maiz,tomate=tomate,girasol=girasol,arada=arada,brotes=brotes,espanta=espanta,heno=heno,cerca=lambda:cerca('cultivo_cerca'),cercae=lambda:cerca('cultivo_cerca_esquina',1))
if __name__=='__main__': correr(J)
