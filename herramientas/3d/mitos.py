# Barcos de fantasia: fantasma, huesos, elfico, hielo, volador, infernal, arbol vivo y submarino enano
from nave import *
import barcos2 as B2
B0_=dict(MAD=list(mar.MAD),PIN=dict(mar.PIN))
def paleta(mad=None,pin=None):
    mar.MAD[:]=mad or B0_['MAD'];mar.PIN.clear();mar.PIN.update(pin or B0_['PIN'])
def con(mad,f,pin=None,lat=None,**g):
    """arma un barco con otra madera, otros metales y otras velas; g cambia nombres de barcos2 mientras se arma"""
    def h(R):
        paleta(mad,pin);v={k:getattr(B2,k) for k in g}
        if lat: g['LA']=lat;v['LA']=B2.LA
        for k,q in g.items(): setattr(B2,k,q)
        try: return f(R)
        finally:
            for k,q in v.items(): setattr(B2,k,q)
            paleta()
    return h
def cub_rota(p,brillo,vig=('0e1210',)):
    """cubierta con tablas faltantes: se ve el fondo oscuro, las vigas y un brillo"""
    ori=B2.cubierta
    @juntos
    def f(R,D,z,cal=0,a=.185):
        D=np.asarray(D);relleno(D,z-.34,mt('hondo',lambda:(lambda m:(m.base(m.mix(m.ramp(m.noise(mundo(m),1.1,6,.7),[(.42,(0,0,0)),(.72,(1,1,1))]),'040504',brillo),.9),m.l(m.mix(m.ramp(m.noise(mundo(m),1.1,6,.7),[(.42,(0,0,0)),(.75,(1,1,1))]),'000000',brillo),m.p.inputs['Emission Color']),setattr(m.p.inputs['Emission Strength'],'default_value',1.1),m.m)[3])(M('ho'))))
        x0,x1=D[:,0].min(),D[:,0].max()
        for x in np.arange(x0+.35,x1,.62):
            q=cruza_y(D[:,::-1],x)
            if q: box('vi',.13,q[1]-q[0]-.05,.14,(x,(q[0]+q[1])/2,z-.13),MB(4,1,1),(0,0,0),.015)
        y0,y1=D[:,1].min()+.02,D[:,1].max()-.02;n=round((y1-y0)/a);n+=1-n%2;a=(y1-y0)/n
        for j in range(n):
            y=y0+(j+.5)*a;q=cruza_y(D,y)
            if q is None: continue
            q1=cruza_y(D,y-a*.45) or q;q2=cruza_y(D,y+a*.45) or q;xa,xb=max(q1[0],q2[0],q[0])-.05,min(q1[1],q2[1],q[1])+.05;x=xa-(1.1*((j*2)%5))%3.
            while x<xb:
                l=3.+R.uniform(-.7,.5);u,r=max(x,xa),min(x+l,xb);x+=l
                if r-u<.08: continue
                t=R.random();k=int(R.integers(7))
                if t<p*.45 and r-u<2.6: continue
                if t<p and r-u>1.2: # tabla quebrada
                    c=R.uniform(u+.4,r-.4);g=R.uniform(.12,.5);tr=[(u,c-g/2),(c+g/2,r)]
                else: tr=[(u,r)]
                for i,(e,f_) in enumerate(tr):
                    if f_-e<.08: continue
                    box('t',f_-e-.008,a-.016,.05,((e+f_)/2,y,z+R.uniform(-.006,.006)),MB(k,0,cal),(R.normal(0,.012),R.normal(0,.004),R.normal(0,.003)),.008,.003,R);[clavo(w_,y+s*a*.25,z+.02) for w_ in(e+.06,f_-.06) for s in(-1,1)]
                    if len(tr)>1:
                        d=1 if i==0 else -1;xx=f_ if i==0 else e
                        for v in range(4): L=R.uniform(.05,.24);cyl(.022,L,MB(k,0,cal),(xx+d*L/2,y+(v-1.5)*a/4,z),(0,d*PI/2,0),r2=.003,seg=5)
    return f
def borde_pts(L,W,paso,t='nave'): P=contorno(L,W,t);return en_linea(P,paso,True)
def FUE(c,e): return mt('fue%s%g'%(c,e),lambda:(lambda m:(m.base('000000',1.),m.p.inputs['Specular IOR Level'].__setattr__('default_value',0),m.p.inputs['Emission Color'].__setattr__('default_value',(*S(c),1)),m.p.inputs['Emission Strength'].__setattr__('default_value',e),m.m)[4])(M('fu')))
def fuego_img(c1,c2,k):
    """fuego visto desde arriba: lenguas que salen del centro, con color por intensidad y transparencia"""
    n=360;g=np.linspace(-1,1,n);X,Y=np.meshgrid(g,g);wx,wy=nz((n,n),(26,26),k),nz((n,n),(26,26),k+1);w2x,w2y=nz((n,n),(9,9),k+2),nz((n,n),(9,9),k+3);R0=np.hypot(X,Y);X=X+(.075*wx+.028*w2x)*(.3+R0);Y=Y+(.075*wy+.028*w2y)*(.3+R0);d=np.hypot(X,Y);a=np.arctan2(Y,X)+.9*d
    q=np.random.default_rng(k);L=np.zeros((n,n))
    for m in range(34): # cada lengua: gota alargada con punta
        t=m*2.399+q.normal(0,.2);l=q.uniform(.45,.95)*(1 if m%3 else .6);w=q.uniform(.10,.20);da=np.arctan2(np.sin(a-t),np.cos(a-t))*d;u=(d*np.cos(np.arctan2(np.sin(a-t),np.cos(a-t)))/l);v=np.abs(da)/(w*(1-u.clip(0,1))**.75*(.35+1.2*u.clip(0,1)**.5)+1e-3);L=np.maximum(L,np.exp(-v**2*1.2)*(1-u.clip(0,1)**1.5)*(u>-.05)*q.uniform(.75,1.05))
    I=(.74*L+.50*np.exp(-(d/.34)**2)+.05*w2x*L).clip(0,1.15);I=I*np.clip((1-R0)/.12,0,1);c1,c2=c_(c1),c_(c2);os=c1*.38;z=np.array([1.,1.,1.])*.55+c2*.6
    C=np.where((I<.30)[...,None],lerp(os,c1,(I/.30).clip(0,1)),np.where((I<.66)[...,None],lerp(c1,c2,((I-.30)/.36).clip(0,1)),lerp(c2,z,((I-.66)/.45).clip(0,1))));A=((I-.055)/.30).clip(0,1)**1.15
    return np.dstack([C.clip(0,1.3),A]).astype(np.float32)
def llama_f(x,y,z,r,c1,c2,s=1):
    k=int(abs(x*97+y*31)*10)%900
    def f():
        m=M('fg');im=bpy.data.images.new('fg%d'%next(mar._ct),360,360,alpha=True,float_buffer=True);im.colorspace_settings.name='Non-Color';im.alpha_mode='CHANNEL_PACKED';im.pixels.foreach_set(fuego_img(c1,c2,k).ravel());im.pack();t=m.n('ShaderNodeTexImage');t.image=im;m.base('000000',1.);m.p.inputs['Specular IOR Level'].default_value=0;m.l(t.outputs[0],m.p.inputs['Emission Color']);m.p.inputs['Emission Strength'].default_value=1.25;m.l(t.outputs[1],m.p.inputs['Alpha']);return m.m
    ma=mt('fuego%s%d'%(c1,k),f);me=bpy.data.meshes.new('fg%d'%next(mar._ct));R=r*1.5;me.from_pydata([(-R,-R,0),(R,-R,0),(R,R,0),(-R,R,0)],[],[(0,1,2,3)]);uv=me.uv_layers.new(name='uv');uv.data.foreach_set('uv',[0,0,1,0,1,1,0,1]);o=link(me,ma);o.location=(x,y,z+r*1.3);o.visible_shadow=False
def algas(R,L,W,n,cs,z=.86,t='nave'):
    P=borde_pts(L,W,.05,t);h=mt('alg'+cs[0],lambda:colmat2(cs[0]));h2=mt('alg'+cs[1],lambda:colmat2(cs[1]))
    for i in range(n):
        x,y,g=P[int(R.integers(len(P)))];nx,ny=math.sin(g),-math.cos(g);l=R.uniform(.3,.9);tx,ty=math.cos(g),math.sin(g);w=R.normal(0,.25,3)
        soga([(x-nx*.12,y-ny*.12,z+.02),(x+nx*.10+tx*w[0]*.3,y+ny*.10+ty*w[0]*.3,z+.04),(x+nx*.28*l/.6+tx*w[1]*.6,y+ny*.28*l/.6+ty*w[1]*.6,z-.25),(x+nx*.42*l/.6+tx*w[2],y+ny*.42*l/.6+ty*w[2],z-.55)],R.uniform(.012,.03),h if i%2 else h2,lados=6)
def percebes(R,L,W,n,z=.62):
    P=borde_pts(L,W,.05);m=mt('perc',lambda:colmat2('8f8c7c'));m2=mt('perc2',lambda:colmat2('1c1a16'))
    for i in range(n):
        x,y,g=P[int(R.integers(len(P)))];nx,ny=math.sin(g),-math.cos(g)
        for j in range(int(R.integers(3,9))): d=R.uniform(.02,.26);e=R.normal(0,.12);r=R.uniform(.025,.055);X,Y,Z_=x+nx*d+math.cos(g)*e,y+ny*d+math.sin(g)*e,z-.9*d;cyl(r,r*1.1,m,(X,Y,Z_+.12),r2=r*.5,seg=9);cyl(r*.42,.01,m2,(X,Y,Z_+.12+r*.56),seg=8)
def lonarota(col,W,seed,f=.6,ray=None):
    g=lona(col=col,W=W,seed=seed,f=f,ray=ray);return g
def plena_r(R,x,z,nombre,W0,esc=1.,seed=1,col='6f8078',tr=.3,mat=None,hoy=1.45):
    z0=dict(vela1=3.6,vela2=4.3,vela3=3.8,vela4=3.8)[nombre];ke=lambda u,v:~((nz(u.shape,(u.shape[0]*.055,u.shape[1]*.035),40+seed)+.5*nz(u.shape,(9,9),44+seed)>hoy)|((v>.78+.12*nz(u.shape,(6,16),42+seed))&(nz(u.shape,(20,26),45+seed)>-.3))|(u<.03+.03*nz(u.shape,(14,9),46+seed))|(u>.97-.03*nz(u.shape,(14,9),47+seed)))
    o=pano(nombre,lona(W=W0*esc,col=col,seed=seed,f=.7),esc=esc,keep=ke,mat=mat);o.location=(x-.02,0,z-z0*esc);verga(R,x,z,W0*esc+.55)
    for y in np.arange(-W0*esc/2+.1,W0*esc/2,.42): soga([(x+.09,y,z-.05),(x+.06,y+.015,z+.075),(x-.03,y+.02,z+.085),(x-.09,y+.03,z)],.011,CABO(),lados=5)
def jirones(R,x,z,W,col,seed):
    """vela podrida que cuelga de la verga"""
    recogida(R,x,z,W,seed,col,.07);q=np.random.default_rng(seed)
    for i in range(int(W/.30)):
        y=-W/2+(i+.5)*W/int(W/.30);l=q.uniform(.15,.75);n=24;u,v=np.meshgrid(np.linspace(-1,1,14),np.linspace(0,1,n));w=q.uniform(.07,.16)*(1-.6*v**1.6);X=x+.10+l*v+.05*np.sin(v*6+i);Y=y+u*w+.06*np.sin(v*4+i*2);Z=z+.04-.8*v**1.3*l;grid(X,Y,Z,np.broadcast_to(c_(col),(*u.shape,3))*(.75-.25*v+.12*np.sin(u*5+i))[...,None].clip(.2,1),TELA(.25))
# ================= fantasma =================
FAN=[('151a18','3f4b45','6d7a70'),('0a0e0d','1d2725','3a4742'),('1c211e','49544c','7c867a'),('10110f','2c302b','515a50'),('080a0a','141a19','262f2d')]
def lat_f(): return HIERRO('38463f',.75,.6,'lf')
def far_f(x,y,z,s=1.):
    def g(): cyl(.20,.05,lat_f(),(0,0,.03),seg=8,smooth=False);cyl(.19,.34,LUZ('4dffb0',2.4),(0,0,.21),r2=.10,seg=8,smooth=False);[box('n',.022,.022,.37,(.150*math.cos(a),.150*math.sin(a),.21),lat_f(),(0,-.275,a),.005) for a in np.arange(8)*PI/4];cyl(.11,.12,lat_f(),(0,0,.45),r2=.04,seg=8,smooth=False)
    e=grupo_r(g,(x,y,z),(0,0,0));e.scale=(s,)*3
NF=[(0,.17,1.45),(.17,.36,.9),(.36,.80,.3),(.80,1,.9)]
def fantasma(abre):
    nom='mito_fantasma'+('_velas' if abre else '')
    def ap(R,X,h):
        P=[(X(.18),.9,4.6,.15),(X(.50),.3,6.6,.21),(X(.85),.9,5.4,.18)]
        for i,((x,z,H,r),zc,c) in enumerate(zip(P,(0,3.9,0),(0,.70,0))): palo(R,x,z,H*(1 if i!=0 else .8),r,c,zc)
        (xm,*_),(xg,_,Hg,_),(xt,_,Ht,_)=P;obenques(R,xg,h(xg),3.9,.8,5);obenques(R,xt,h(xt)-.1,3.7,1.4,4);estay([(xg,0,Hg-.3),(xt+.1,0,4.0)]);estay([(xt,0,Ht-.3),(X(1)+3.0,0,1.8)])
        te=mt('esp_t',lambda:(lambda m:m)(TELA(.45)))
        if abre: plena_r(R,xg+.28,4.2,'vela2',5.6,.92,3,'73887e');plena_r(R,xg+.24,6.2,'vela3',4.2,.82,4,'6a7f76');plena_r(R,xt+.25,3.9,'vela3',4.2,.95,5,'73887e');plena_r(R,xm+.2,3.4,'vela1',3.8,.80,6,'5f736b')
        else: jirones(R,xg+.28,3.4,5.2,'6f8379',3);jirones(R,xg+.22,5.2,3.6,'66796f',4);jirones(R,xt+.24,3.2,4.2,'6f8379',5);jirones(R,xm+.2,3.0,3.2,'5c6e66',6)
        for x,H in((xg,Hg),(xt,Ht),(xm,3.7)): llama_f(x,0,H+.05,.30,'14e07c','7dffc0')
        algas(R,16.5,5.6,90,('1f3a2c','3a5a3c'));percebes(R,16.5,5.6,60)
        for i in range(26): # telaranas de cabo roto
            x=R.uniform(-7,6.5);y=R.choice((-1,1))*h(x)*R.uniform(.4,.85);soga([(x,y,.36),(x+R.normal(0,.3),y+R.normal(0,.2),.36),(x+R.normal(0,.5),y+R.normal(0,.3),.36)],.014,JAR(),lados=6) if .36<x/16.5+.5<.8 else None
        dragon_h=0;return [(xm,.26),(xg,.32),(xt,.28)]
    f=casco2(nom,16.5,5.6,NF,0,None,1.75,.95,1,.85,3,dx=-1.0,extra=ap,mascaron=1)
    return con(FAN,f,pin={'rojo':('1d2624','33403b'),'ocre':('1d2624','33403b'),'verde':('1d2624','33403b'),'azul':('1d2624','33403b')},lat=lat_f,cubierta=cub_rota(.34,'1f8f62'),farola=far_f)
# ================= huesos =================
HUE=[('17110d','3c2f26','66543f'),('120d0a','2b211b','4c3d30'),('5e5644','a89e84','d6cdb2'),('3e382c','7e7660','b5ab90'),('0e0b09','211a15','3a2f26')]
def HUESO(): return mt('hues',lambda:(lambda m:(m.base(m.mix(1.,m.mix(m.ramp(m.noise(m.coord(),3.1,9,.7),[(.45,(0,0,0)),(.70,(.8,.8,.8))]),m.ramp(m.noise(m.coord(),6,8,.7),[(.3,'8f8468'),(.55,'c2b896'),(.75,'dcd4b8')]),'5c4c34'),ao(m,.16,.85),'MULTIPLY'),.52),m.bump(m.noise(m.coord(),13,8,.7),.4,.02),m.m)[2])(M('hu')))
def hueso_l(P,r,ext_=1.6):
    P=np.asarray(P,float);k=max(2,int(np.linalg.norm(np.diff(P,axis=0),axis=1).sum()/.08));soga(P,r,HUESO(),lados=14)
    for p,q in((P[0],P[1]),(P[-1],P[-2])):
        d=(p-q)/np.linalg.norm(p-q);n=np.cross(d,[0,0,1]);n/=max(1e-6,np.linalg.norm(n));[ico(r*ext_*.72,4,HUESO(),tuple(p+n*s*r*.75),None,(1,1,.9)) for s in(-1,1)]
def costilla(x,s,h,d=0,e=1.):
    """sale del casco, pasa sobre la borda y termina en punta hacia la cubierta"""
    t=np.linspace(0,1,40);P=np.stack([x+d*t+.10*np.sin(t*3),s*(h+.62-1.55*t**1.15*e),-.2+1.75*np.sin((t*.80+.06)*PI)],1);r=.115*(1-.80*t**2.2)+.012;n=len(P);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);U=np.cross(T,[1,0,0.]);U/=np.linalg.norm(U,axis=1,keepdims=True);V=np.cross(T,U);a=np.linspace(0,TA,15);X=P[:,None]+r[:,None,None]*(np.cos(a)[None,:,None]*U[:,None]*.72+np.sin(a)[None,:,None]*V[:,None]*1.15);grid(X[...,0],X[...,1],X[...,2],np.ones((n,15,3)),HUESO())
def craneo(x,z,s=1.):
    """craneo de bestia mirando a proa"""
    def f():
        m=HUESO();ne=NEG();k=lambda v:1+.07*noise.noise(v*3)
        ico(1,5,m,(0,0,.42),k,(.62,.56,.40));ico(1,5,m,(.62,0,.36),k,(.62,.34,.26));ico(1,5,m,(1.15,0,.32),k,(.42,.26,.19));ico(1,4,m,(.30,0,.68),k,(.50,.13,.13))
        for q in(-1,1):
            ico(1,4,ne,(.34,q*.34,.60),None,(.22,.145,.13),(0,0,-q*.35));ico(.07,3,FUE('ff8a30',1.6),(.36,q*.33,.70));soga([(-.1,q*.50,.45),(.35,q*.62,.42),(.85,q*.40,.34)],.075,m,lados=10);ico(1,3,ne,(1.36,q*.085,.45),None,(.075,.04,.04),(0,0,-q*.2))
            soga([(-.15,q*.36,.72),(-.65,q*.72,.92),(-1.25,q*.86,.85),(-1.75,q*.66,.62)],.10,m,lados=12);ico(.10,3,m,(-1.75,q*.66,.62));P=[(-.15,.36,.72),(-.65,.72,.92)]
            for i in range(9): cyl(.038,.24,m,(.62+.095*i,q*(.35-.018*i),.22),(PI-q*.35,0,0),r2=.004,seg=7)
        [cyl(.05,.30,m,(-.38-.02*i,(i-1)*.18,.80),(0,-.9,0),r2=.004,seg=8) for i in range(3)]
    e=grupo_r(f,(x,0,z),(0,.08,0));e.scale=(s,)*3
def huesos(abre):
    nom='mito_huesos'+('_velas' if abre else '')
    def ap(R,X,h):
        for u in np.arange(.05,.93,.058):
            x=X(u)
            if .02<abs(u-.31)<.055 and 0: continue
            [costilla(x,s,h(x),.12,.86 if u<.85 else .6) for s in(-1,1)]
        craneo(X(1)+.35,.35,1.05);P=[(X(.16),.95,4.2,.15),(X(.52),.3,6.0,.2)]
        for x,z,H,r in P:
            k=int((H-z)/.34);cyl(r*.7,H-z,MB(1,2,1),(x,0,(H+z)/2),seg=18)
            for i in range(k): zz=z+(i+.5)*(H-z)/k;ico(1,3,HUESO(),(x,0,zz),None,(r*1.35,r*1.35,.12));[cyl(.035,r*1.6,HUESO(),(x+r*1.5*math.cos(a),r*1.5*math.sin(a),zz),(0,PI/2,a),r2=.012,seg=7) for a in(PI/2,-PI/2) if i<k*.55]
            ico(1,4,HUESO(),(x,0,H+.12),None,(.26,.21,.22));[ico(.06,3,NEG(),(x+.17,q*.09,H+.19)) for q in(-1,1)]
        (xm,*_),(xg,_,Hg,_)=P;obenques(R,xg,h(xg)+.1,3.6,.9,5)
        def vg(x,z,W): hueso_l([(x,-W/2-.2,z),(x+.03,0,z+.04),(x,W/2+.2,z)],.075)
        for i in range(3): hueso_l([(X(.02),-1.1+1.1*i,1.75),(X(.0)-.5,-1.2+1.2*i,2.0),(X(.0)-.9,-1.35+1.35*i,2.3)],.06)
        if abre: plena_r(R,xg+.27,4.0,'vela2',5.6,.88,13,'8a6a4c',hoy=1.8);vg(xg+.25,4.05,5.2);plena_r(R,xm+.2,3.4,'vela1',3.8,.82,14,'7a5a40',hoy=1.8);vg(xm+.18,3.45,3.2)
        else: jirones(R,xg+.27,3.4,4.7,'8a6a4c',13);vg(xg+.2,3.5,5.0);jirones(R,xm+.2,3.0,3.0,'7a5a40',14);vg(xm+.14,3.1,3.2)
        return [(xm,.28),(xg,.36)]
    f=casco2(nom,13.6,4.9,[(0,.30,.95),(.30,1,.3)],0,None,0,.92,0,.72,0,dx=-.6,extra=ap,mascaron=0)
    return con(HUE,f,pin={k:('3a2418','55392a') for k in('rojo','ocre','verde','azul')},lat=HUESO,bau=lambda *a:None,cubierta=cub_rota(.10,'5a2a10'),farola=lambda *a:None)
# ================= elfico =================
ELF=[('6d5c44','a8957a','d8c9ae'),('8a8272','c4bdac','ece7da'),('7a6a50','b8a686','e2d6bc'),('9a9282','cfc8b8','f2ede2'),('5a5240','8a806a','b8ae98')]
ORO=lambda:mt('orof',lambda:(lambda m:(m.base(m.mix(1.,m.mix(m.ramp(m.noise(m.coord(),5,7,.7),[(.4,(0,0,0)),(.75,(.6,.6,.6))]),'b48a3e','6e5224'),ao(m,.08,.8),'MULTIPLY'),.27),setattr(m.p.inputs['Metallic'],'default_value',.95),m.m)[2])(M('oro')))
def hoja_f(P0,ang,L,A,z,mat=None,col=None,curva=0.,seed=1,nerv=1,alto=.25,vela_=0):
    """hoja o petalo grande: tela o madera tallada segun el color"""
    nu,nv=150,64;u,v=np.meshgrid(np.linspace(0,1,nu),np.linspace(-1,1,nv));an=A*np.sin(PI*u**.80)**.85*(1-.12*u)+.012;cx=u*L;cy=curva*np.sin(u*PI*.5)*L*u;X=cx;Y=cy+v*an;Zz=z+alto*np.sin(PI*u)*(1-.55*np.abs(v)**1.6)+.03*np.sin((u*11-np.abs(v)*3.2)*PI)*(1-np.abs(v))*.6+.012*nz(u.shape,(6,9),seed);k=(.55+.12*nz(u.shape,(14,22),seed)+.16*np.cos((u*11-np.abs(v)*3.2)*PI)*.5-.30*np.abs(v)**5).clip(0,1);C=lerp(c_(col[0]),c_(col[1]),k);ne=np.exp(-((np.abs(v)*an)/.028)**2)+np.exp(-((((u*8-np.abs(v)*2.2)%1)-.5)/.045)**2)*.35*(np.abs(v)>.06);C=C*(1-.35*ne.clip(0,1))[...,None]
    c,s=math.cos(ang),math.sin(ang);grid(P0[0]+X*c-Y*s,P0[1]+X*s+Y*c,Zz,C.clip(0,1),mat or TELA(.35))
    if nerv: q=np.linspace(0,1,40);soga([(P0[0]+a*L*c-curva*math.sin(a*PI*.5)*L*a*s,P0[1]+a*L*s+curva*math.sin(a*PI*.5)*L*a*c,z+alto*math.sin(PI*a)+.02) for a in q],.026 if vela_ else .02,ORO(),lados=8)
def voluta(x,y,z,r,g,s=1,m=None,v=2.2):
    t=np.linspace(0,v*TA,70);soga([(x+(r*(1-a/(v*TA)*.88))*math.cos(g+s*a),y+(r*(1-a/(v*TA)*.88))*math.sin(g+s*a),z) for a in t],r*.10,m or ORO(),lados=8,suave=0)
def elfico(abre):
    nom='mito_elfico'+('_velas' if abre else '');L,W,t=14.5,3.7,'doble'
    def f(R):
        P=contorno(L,W,t);h=ancho(L,W,t);X=lambda u:(u-.5)*L;zb=.35;borda2(R,P,zb,.92,0,0,ce=True);I=P-normales(P,True)*.05;cubierta(R,I,zb,0,.17);LI=[]
        for u,d in((.17,1),(.83,-1)): # estrados de proa y popa
            xf=X(u);Q=np.array([p for p in I if (p[0]<xf if d>0 else p[0]>xf)]);hh=h(xf)-.12;Q=Q[np.argsort(np.arctan2(Q[:,1],(Q[:,0]-xf)*d*-1))];D=np.r_[[[xf,-hh]],Q,[[xf,hh]]] ;D=np.array(Polygon(D).convex_hull.exterior.coords)[:-1];cubierta(R,D,.72,0,.17);box('nz',.13,2*hh,.06,(xf,0,.73),ORO(),(0,0,0),.02);box('fr',.08,2*hh,.40,(xf,0,.52),MB(2,1,3),(0,0,0),.015)
            escala(R,xf,0,.95,zb,.72,d,0);w=.55
            for s in(-1,1): a,b=sorted((s*w,s*(hh-.02)));baranda(R,xf,a,b,.72,.36) if b-a>.2 else 0;LI.append([[xf,a],[xf,b]])
        B=P-normales(P,True)*0
        for q in(0,1): # filete dorado ondulado sobre la borda
            e=en_linea(P,.12);soga([(x+math.sin(a)*.05*math.sin(i*.55+q*PI),y-math.cos(a)*.05*math.sin(i*.55+q*PI),.985) for i,(x,y,a) in enumerate(e)]+[(e[0][0],e[0][1],.985)],.016,ORO(),lados=6,suave=0)
        for s in(-1,1): # petalos tallados por fuera del casco
            for i,x in enumerate(np.linspace(-5.2,3.6,9)): b=h(x);hoja_f((x,s*(b+.02)),s*.34,1.75,.24,.62-.03*(i%2),mt('tall_e',lambda:colmat(.42,.2,30,.5)),('8f8570','e4dccb'),s*-.10,i+3,1,.14)
            for x in np.linspace(-4.4,4.4,6): voluta(x,s*(h(x)-.42),zb+.04,.17,0,s) if 0 else ico(.045,3,ORO(),(x,s*(h(x)-.12),1.0))
        # cuello de cisne y cola
        t_=np.linspace(0,1,60);cu=np.stack([L/2-.35+2.0*t_+.55*np.sin(t_*PI),.0*t_+.42*np.sin(t_*PI*1.0)*0,.75+1.6*np.sin(t_*PI*.62)],1);n=len(cu);rr=.30*(1-.68*t_**.7);T=np.gradient(cu,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);V=np.cross([0,1,0],T);a=np.linspace(0,TA,26);XX=cu[:,None]+rr[:,None,None]*(np.cos(a)[None,:,None]*np.array([0,1,0.])*.85+np.sin(a)[None,:,None]*V[:,None]);pl=.5+.5*np.sin(t_[:,None]*70+3*np.cos(a)[None]*2);grid(XX[...,0],XX[...,1],XX[...,2],lerp(c_('a89f8c'),c_('f0ebdf'),(.45+.45*pl)),mt('tall_e',lambda:colmat(.42,.2,30,.5)));hx=cu[-1];ico(1,5,MB(1,0,3),(hx[0]+.10,0,hx[2]),None,(.27,.135,.12));cyl(.075,.36,ORO(),(hx[0]+.42,0,hx[2]-.03),(0,PI/2+.15,0),r2=.018,seg=16);[ico(.026,3,LUZ('9fe8ff',2.5),(hx[0]+.17,q*.10,hx[2]+.05)) for q in(-1,1)];[hoja_f((hx[0]-.12,q*.05),PI-q*.35,.62,.11,hx[2]+.08,ORO(),('b48a3e','e0bc70'),0,3,0,.06) for q in(-1,0,1)]
        for i,g in enumerate((-.62,-.30,0,.30,.62)): hoja_f((-L/2+.35,.10*g),PI+g,2.0-.55*abs(g),.27,.95+.10*(2-abs(i-2)),mt('tall_e',lambda:colmat(.42,.2,30,.5)),('9a917e','f0ebdf'),0,i,1,.42)
        for s in(-1,1): voluta(L/2-1.45,s*.38,.80,.20,PI/2,s);voluta(-L/2+1.5,s*.36,.80,.20,PI/2,-s)
        for x in(X(.17)-.0,X(.83)): 
            for s in(-1,1): y=s*(h(x)-.10);cyl(.03,.7,ORO(),(x,y,1.2),seg=12);ico(.13,4,LUZ('bfeaff',1.6),(x,y,1.62),None,(1,1,1.15));[soga([(x,y,1.46),(x+.16*math.cos(a),y+.16*math.sin(a),1.62),(x,y,1.80)],.012,ORO(),lados=6) for a in np.arange(4)*PI/2]
        # dos mastiles con velas de hoja
        ob=[]
        for x,H,Lv,Av in((.75,5.4,4.3,1.05),(-3.2,4.4,3.3,.82)):
            palo(R,x,zb,H,.13);ob.append((x,.24));ico(.10,4,ORO(),(x,0,H+.1),None,(1,1,1.8))
            for s in(-1,1):
                if abre: hoja_f((x+.05,s*.05),s*.95,Lv,Av,H*.72,TELA(.42),('8fb0a4','e6f0e6'),s*-.22,int(x*3+9),1,.75,1)
                else: soga([(x+.05,s*.06,H*.72),(x+.55,s*Lv*.28,H*.70),(x+.75,s*Lv*.50,H*.62)],.085,mt('tplg',lambda:colmat2('b6c4b4')),lados=12);soga([(x+.05,s*.06,H*.72+.08),(x+.55,s*Lv*.28,H*.70+.09),(x+.78,s*Lv*.53,H*.62+.07)],.028,ORO(),lados=8);[soga([(x+.55*q+.10*math.cos(b),s*Lv*.28*q*1.0,H*.71+.11*math.sin(b)) for b in np.linspace(0,TA,12)],.012,ORO(),lados=6) for q in(.35,.7,1.)]
            [estay([(x,0,H-.2),(e,s*h(e)*.97,1.0)],.011) for s in(-1,1) for e in(x-1.1,x+1.0)]
        F=P[::4];GEO[nom]=dict(borde=[pol(np.r_[F,F[:1]])]+LI+[cuad(x,0,r) for x,r in ob],piso=pol(F),dx=-.2)
    return con(ELF,lambda R:grupo(lambda:f(R),(-.2,0,0)),lat=ORO)
# ================= hielo =================
def HIELO(k=0,rug=.12):
    def f():
        m=M('hie');v=m.coord();a=m.noise(v,1.7,8,.65,.3);b=m.noise(v,5.5,9,.75);col=m.ramp(a,[(.30,('3f7690','2f6480')[k%2]),(.52,('83b4c6','74a8bd')[k%2]),(.72,'d2e8ee')]);col=m.mix(.35,col,m.ramp(b,[(.42,(.55,.62,.68)),(.6,(1,1,1))]),'MULTIPLY');col=m.mix(filo(m,.03,.02,.2),col,'f4fbfc');col=m.mix(1.,col,ao(m,.22,.55),'MULTIPLY');m.base(col,rug);m.p.inputs['Subsurface Weight'].default_value=.25;m.p.inputs['Subsurface Radius'].default_value=(.1,.3,.45);m.p.inputs['Subsurface Scale'].default_value=.25;m.p.inputs['Coat Weight'].default_value=.6;m.p.inputs['Specular IOR Level'].default_value=.65;m.bump(b,.35,.03);return m.m
    return mt('hielo%d%g'%(k,rug),f)
def cristal(x,y,z,L,r,g,inc,k=0,mat=None):
    """punta de cristal de 6 caras inclinada hacia g"""
    n=6;a=np.arange(n)*TA/n+x*3;v=[(r*.82*math.cos(t),r*.82*math.sin(t),0) for t in a]+[(r*math.cos(t),r*math.sin(t),L*.68) for t in a]+[(r*.10,r*.06,L)];f=[tuple(reversed(range(n)))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[(n+i,n+(i+1)%n,2*n) for i in range(n)];me=bpy.data.meshes.new('cr%d'%next(mar._ct));me.from_pydata(v,[],f);me.update();o=link(me,mat or HIELO(k));o.location=(x,y,z);o.rotation_euler=Vector((math.sin(inc)*math.cos(g),math.sin(inc)*math.sin(g),math.cos(inc))).to_track_quat('Z','Y').to_euler();b=o.modifiers.new('b','BEVEL');b.width=r*.05;b.segments=1
def hielo(abre):
    nom='mito_hielo'+('_velas' if abre else '')
    def f(R):
        bpy.context.scene.collection.objects.link(bpy.data.objects.new('REF',None));q=np.random.default_rng(5);L=14.2;half=[(7.4,0),(6.2,.75),(5.4,.95),(4.2,1.75),(3.3,1.85),(1.9,2.45),(.6,2.35),(-.9,2.75),(-2.4,2.55),(-3.8,2.75),(-5.2,2.35),(-6.1,2.45),(-6.5,1.5),(-6.9,0)];C=esp(half);D_=C.buffer(-.42,join_style=2);alt=D_.intersection(rect(-9,-9,-3.2,9));pr=D_.intersection(rect(4.0,-9,9,9));W,H=17,8
        P=piso_tex('hieP',W,H,120,7,[(C.buffer(.2),'hielo')],.16);ext(C,-.1,.18,HIELO(1),.12);ext(D_.buffer(.04),.15,.36,P,.02);ext(alt,.36,.86,P,.03);ext(pr,.36,.80,P,.03)
        an=np.array(C.exterior.segmentize(.27).coords);ce=np.array([0,0.])
        for i,(x,y) in enumerate(an[:-1]):
            d=an[i+1]-an[i];d/=np.linalg.norm(d);nx,ny=d[1],-d[0]
            if (nx*x+ny*y)<0: nx,ny=-nx,-ny
            g=math.atan2(ny,nx)
            for j in range(3): e=q.uniform(-.13,.13);w=(.10,-.12,-.30)[j];hh=(q.uniform(.5,1.0),q.uniform(.75,1.35),q.uniform(.5,.95))[j];cristal(x+nx*w+d[0]*e,y+ny*w+d[1]*e,-.05 if j<2 else .1,hh,q.uniform(.12,.22),g+q.normal(0,.5),q.uniform(.12,.55)*(1 if j<2 else .5),i%2)
        for i in range(16): # corona de popa y espolon de proa
            a=(i-7.5)/7.5;cristal(-6.55-.25*(1-a*a),a*1.9,.4,1.7+1.0*(1-a*a)+q.uniform(-.2,.3),.20,PI-a*.5,.62,i%2)
        for i in range(9): cristal(6.5+.22*i,q.normal(0,.09*(9-i)/4),.35+.05*i,1.9-.08*i,.24-.015*i,q.normal(0,.14),1.25,i%2)
        for s in(-1,1):
            for x in(-4.6,-1.6,1.4,3.6): b=float(max(p[1] for p in half if p[0]<x+1.6 and p[0]>x-1.6));[cristal(x+q.normal(0,.12),s*(b+.02),.1,q.uniform(1.0,1.7),q.uniform(.12,.2),s*PI/2-s*.7+q.normal(0,.2),1.15,j%2) for j in range(3)]
        for x0,z0,z1,d,B in((-3.2,.36,.86,1,alt),(4.0,.36,.80,-1,pr)): # gradas de hielo
            for i in range(3): xx=x0+d*(.10+.26*i);ext(rect(min(xx-.13,xx+.13),-.62,max(xx-.13,xx+.13),.62),z0,z1-(i+1)*(z1-z0)/4,HIELO(0,.2),.03)
            hh=B.intersection(rect(x0-.02,-9,x0+.02,9)).bounds;[cristal(x0-d*.10,y,z1-.05,q.uniform(.32,.55),.08,q.uniform(0,6),.12,int(y*9)%2) for y in np.arange(hh[1]+.1,hh[3],.17) if abs(y)>.72]
        ob=[]
        for x,Hm,Wv,e in((1.2,5.4,4.6,.0),(-2.1,4.4,3.4,.5)):
            z0=.36;ob.append((x,.32));[cristal(x+.10*math.cos(a),.10*math.sin(a),z0,Hm-z0-.7*i/3,.15,a,.02,i%2) for i,a in enumerate((0,2.1,4.2))];[cristal(x+.26*math.cos(a),.26*math.sin(a),z0-.05,.55,.10,a,.35,1) for a in np.arange(7)*TA/7]
            zz=Hm*.72
            for s in(-1,1): cristal(x+.2,0,zz,Wv/2+.35,.10,s*PI/2,PI/2,1)
            [cristal(x+.22,y,zz-.02,q.uniform(.22,.55),.045,0,PI-.35,1) for y in np.arange(-Wv/2,Wv/2,.16)]
            if abre:
                n='vela2' if Wv>4 else 'vela1';W0=5.6 if Wv>4 else 3.8;es=Wv/W0;zs=4.3 if Wv>4 else 3.6
                def col(u,v): a,b=nz(u.shape,(40,40),21),nz(u.shape,(5,5),22);g=np.minimum.reduce([np.abs(nz(u.shape,(26,26),k)) for k in(23,24,25)]);l=np.exp(-(g/.035)**2);C=lerp(c_('6fa3b8'),c_('dcecf0'),(.55+.18*a+.06*b).clip(0,1));return C*(1-l[...,None]*.5)+c_('ffffff')*l[...,None]*.5
                m=mt('vhie',lambda:(lambda m:(m.base(m.mix(1.,m.n('ShaderNodeVertexColor',layer_name='col').outputs[0],ao(m,.3,.4),'MULTIPLY'),.14),setattr(m.p.inputs['Coat Weight'],'default_value',.7),setattr(m.p.inputs['Alpha'],'default_value',.80),m.bump(m.noise(m.coord(),7,8,.7),.35,.03),m.m)[4])(M('vh')))
                o=pano(n,col,esc=es,mat=m,keep=lambda u,v:~(v>.90+.09*np.sin(u*37)*np.cos(u*61)));o.location=(x+.18,0,zz-zs*es)
                for y in np.linspace(-Wv/2+.1,Wv/2-.1,14): cristal(x+.18+1.15*es*(1-(2*y/Wv)**2)+.35,y,zz-2.4*es*1.1,q.uniform(.25,.5),.05,0,PI-.5,0)
        LI=[[[-3.2,.72],[-3.2,2.2]],[[-3.2,-2.2],[-3.2,-.72]],[[4.0,.72],[4.0,1.4]],[[4.0,-1.4],[4.0,-.72]]];F=np.array(C.buffer(-.15).exterior.coords)[:-1];GEO[nom]=dict(borde=[pol(np.r_[F,F[:1]])]+LI+[cuad(x,0,r) for x,r in ob],piso=pol(F),dx=-.6)
    return lambda R:grupo(lambda:f(R),(-.6,0,0))
def CRV(): return mt('crv',lambda:(lambda m:(m.base(m.mix(filo(m,.02,.02,.2),m.mix(1.,m.ramp(m.noise(m.coord(),2.6,8,.7),[(.32,'0c2f78'),(.55,'1f6fd0'),(.75,'7cc4f4')]),ao(m,.15,.6),'MULTIPLY'),'cfeaff'),.10),m.p.inputs['Emission Color'].__setattr__('default_value',(*S('2a80ff'),1)),m.p.inputs['Emission Strength'].__setattr__('default_value',.16),m.p.inputs['Coat Weight'].__setattr__('default_value',.8),m.m)[4])(M('cv')))
# ================= volador =================
VOL=[('4a3220','8a6440','b89468'),('2a1a10','5a3a22','84603c'),('5a3f22','946c3c','c49a5e'),('3a2014','6a4024','96663e'),('1f1712','3a2a1e','5a4432')]
def helice(x,y,z,r,g=0,n=4):
    def f(): cyl(r*.17,.34,LATON(),(0,0,0),(0,PI/2,0),r2=r*.11,seg=26);ico(r*.12,4,LATON(),(-.2,0,0));aro(0,0,0,r*1.05,.035,LATON(),(0,PI/2,0));[box('sp',.03,.03,r*2.1,(.0,0,0),IRO(),(a,0,0),.008) for a in(0,PI/2)]
    e=grupo_r(f,(x,y,z),(0,0,g))
    for i in range(n): # palas vistas desde arriba, abiertas hacia los lados
        a=i*TA/n+.5;c,s=math.cos(a),math.sin(a);me=bpy.data.meshes.new('pa%d'%next(mar._ct));q=[(-.13,r*.15),(.13,r*.15),(.24,r*.95),(-.10,r)];me.from_pydata([(x+u,y+v*c,z+v*s+u*.6) for u,v in q],[],[(0,1,2,3)]);o=link(me,MB(i,1,0));m=o.modifiers.new('s','SOLIDIFY');m.thickness=.045
def ala(R,x,y,s,L,abre,z=1.0):
    """ala de lona sobre varillas, como aleta de pez"""
    n=7;a0,a1=(.50,2.05) if abre else (2.62,2.98);An=np.linspace(a0,a1,n);nu,nv=130,330;r,q=np.meshgrid(np.linspace(.05,1,nu),np.linspace(0,1,nv));a=a0+(a1-a0)*q;fe=np.abs(np.sin(q*PI*(n-1)));Lq=L*(1-.32*q**1.4);rr=r*Lq*(1-.16*fe*r**2);X=x+rr*np.cos(a);Y=y+s*rr*np.sin(a);am=1 if abre else .25;Zz=z+.32*r*(1-r*.4)+(-.13*fe*r)*am+.010*nz(r.shape,(9,9),3)+(0 if abre else .10*np.sin(q*PI*(n-1))*r);k=(.55+.14*nz(r.shape,(26,30),4)+.12*np.cos(q*TA*(n-1))-.20*fe*(1-am)).clip(0,1);C=lerp(c_('6a3a22'),c_('b98a5a'),k)*(1-.28*np.exp(-((((r*Lq/.55)%1)-.5)/.035)**2))[...,None];C=np.where((r>.90)[...,None],C*.62,C);grid(X,Y,Zz,sucio(C,q,r,9,.5).clip(0,1),TELA(.30))
    for i,b in enumerate(An): l=L*(1-.32*(i/(n-1))**1.4);soga([(x+l*t*math.cos(b),y+s*l*t*math.sin(b),z+.32*t*(1-t*.4)+.05) for t in np.linspace(0,1.03,12)],.042,MB(i,0,2),lados=9);ico(.055,3,LATON(),(x+l*1.03*math.cos(b),y+s*l*1.03*math.sin(b),z+.26))
    cyl(.24,.26,LATON(),(x,y,z+.02),seg=30);ico(.12,4,LATON(),(x,y,z+.18))
def volador(abre):
    nom='mito_volador'+('_velas' if abre else '')
    def ap(R,X,h):
        q=np.random.default_rng(4)
        for s in(-1,1):
            ala(R,X(.62),s*(h(X(.62))+.10),s,4.9,abre);ala(R,X(.22),s*(h(X(.22))+.02),s,3.3,abre,1.15)
            for u in(.10,.36,.48,.76): # cristales que lo sostienen
                x=X(u);y=s*(h(x)+.30);box('so',.44,.34,.12,(x,y-s*.05,.35),LATON(),(0,0,0),.03);[cristal(x+.11*math.cos(a),y+.09*math.sin(a),.36,q.uniform(.28,.55),.085,a,.35,0,CRV() if j%2 else CRV()) for j,a in enumerate(np.arange(5)*TA/5)]
            helice(X(0)-.62,s*1.55,.75,.72);box('br',1.0,.16,.14,(X(0)-.15,s*1.5,.72),MB(3,0,1),(0,0,0),.02)
        x=X(.50);palo(R,x,.3,4.9,.15);[estay([(x,0,4.7),(e,s*h(e),.9)],.013) for s in(-1,1) for e in(x-2.2,x+2.2)];hoja_f((X(0)-.2,0),PI,2.3,.62,1.75,TELA(.30),('6a3a22','b98a5a'),0,3,1,.35);ondea(x+.03,0,4.6,'gal',.9,palo_=0,col='1f3a52')
        aro(x,0,2.3,.46,.05,LATON());[box('ra',.42,.035,.03,(x+.25*math.cos(a),.25*math.sin(a),2.3),LATON(),(0,0,a),.008) for a in np.arange(3)*TA/3]
        return [(x,.27)]
    f=casco2(nom,12.6,4.2,[(0,.27,.95),(.27,.80,.3),(.80,1,.85)],0,'azul',0,.90,0,.66,1,dx=-.1,extra=ap,mascaron=1);return con(VOL,f,pin={**B0_['PIN'],'azul':('1c3a4c','35687e')})
# ================= infernal =================
INF=[('120e0d','2a2220','463a35'),('0c0909','1d1615','32272a'),('140f0e','2c2220','4a3c38'),('1a0f0d','33201c','503530'),('080606','151010','241c1c')]
def HNEGRO(): return HIERRO('26211f',.35,.38,'neg')
def cadena(P,r=.045):
    P=np.asarray(P,float);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];n=max(2,int(s[-1]/(r*2.7)))
    for i in range(n):
        u=(i+.5)*s[-1]/n;p=[np.interp(u,s,P[:,k]) for k in range(3)];e=[np.interp(min(s[-1],u+.02),s,P[:,k])-np.interp(max(0,u-.02),s,P[:,k]) for k in range(3)];g=math.atan2(e[1],e[0]);o=aro(0,0,0,r,r*.30,HNEGRO());o.scale=(1.45,.85,1);o.location=p;o.rotation_euler=(PI/2 if i%2 else 0,0,g)
def brasero(x,y,z,r=.26):
    cyl(r*.7,.22,HNEGRO(),(x,y,z+.11),r2=r,seg=8,smooth=False);aro(x,y,z+.23,r*.98,.035,HNEGRO());q=np.random.default_rng(int(abs(x*31+y*77)));[ico(q.uniform(.03,.07),2,FUE('ff3a06',1.) if i%3 else HNEGRO(),(x+q.normal(0,r*.36),y+q.normal(0,r*.36),z+.24)) for i in range(22)];llama_f(x,y,z+.22,r*.95,'ff3c04','ffa020')
def infernal(abre):
    nom='mito_infernal'+('_velas' if abre else '')
    def ap(R,X,h):
        for u in np.arange(.03,.97,.043):
            x=X(u);b=h(x)
            for s in(-1,1): cyl(.10,.95,HNEGRO(),(x-.12,s*(b+.30),.80),(-s*1.05,-.35,0),r2=.006,seg=6,smooth=False);ico(.10,2,HNEGRO(),(x,s*(b+.02),.86),None,(1.1,1,.7))
        for i in range(9): a=(i-4)/4;cyl(.12,1.25,HNEGRO(),(X(0)-.35,a*1.7,1.65),(a*-.6,-1.0,0),r2=.006,seg=6,smooth=False)
        P=[(X(.17),1.0,4.4,.16),(X(.50),.3,6.4,.22),(X(.85),.95,5.0,.18)]
        for i,(x,z,H,r) in enumerate(P): palo(R,x,z,H,r);[cyl(.05,.5,HNEGRO(),(x+.18*math.cos(a),.18*math.sin(a),H-.1),(math.sin(a)*-1.1,math.cos(a)*1.1,0),r2=.004,seg=6) for a in np.arange(5)*TA/5]
        (xm,*_),(xg,_,Hg,_),(xt,_,Ht,_)=P
        for s in(-1,1):
            for x,H in((xg,Hg),(xt,Ht)): [cadena([(x-.4-.5*i,s*(h(x)+.05),.85),(x-.2-.25*i,s*h(x)*.5,1.9),(x,s*.14,3.4)],.04) for i in range(3)]
            brasero(X(.28),s*(h(X(.28))-.55),1.0+.02*0 if X(.28)<X(.32) else .36);brasero(X(.70),s*(h(X(.70))-.5),.36);brasero(X(.05),s*(h(X(.05))-.6),1.0)
        # carnero de hierro con cuernos
        x=X(1)+.45
        def g():
            m=HNEGRO();ico(1,5,m,(0,0,.4),None,(.62,.48,.38));ico(1,5,m,(.66,0,.34),None,(.55,.28,.24));[(soga([(.0,q*.36,.62),(-.35,q*.95,.85),(.15,q*1.45,.80),(.85,q*1.35,.65),(1.15,q*.95,.55)],.15,m,lados=14),cyl(.15,.42,m,(1.30,q*.80,.50),(0,PI/2,-q*.75),r2=.008,seg=14),ico(1,3,FUE('ff5a10',1.6),(.36,q*.30,.62),None,(.13,.06,.05),(0,0,-q*.4))) for q in(-1,1)];[cyl(.045,.22,HUESO(),(.75+.10*i,q*(.25-.03*i),.16),(PI,0,0),r2=.004,seg=6) for i in range(5) for q in(-1,1)]
        grupo_r(g,(x,0,.45),(0,0,0))
        if abre: plena_r(R,xg+.28,4.2,'vela2',5.6,.95,23,'4a0f0c',hoy=1.65);plena_r(R,xg+.24,6.0,'vela3',4.2,.78,24,'3a0c0a',hoy=1.65);plena_r(R,xt+.25,3.8,'vela3',4.2,.90,25,'4a0f0c',hoy=1.65);plena_r(R,xm+.2,3.6,'vela1',3.8,.78,26,'3a0c0a',hoy=1.65)
        else: jirones(R,xg+.28,3.5,5.1,'4a120e',23);jirones(R,xg+.22,5.0,3.5,'3a0e0b',24);jirones(R,xt+.25,3.3,4.0,'4a120e',25);jirones(R,xm+.2,3.1,3.0,'3a0e0b',26)
        return [(xm,.28),(xg,.33),(xt,.3)]
    f=casco2(nom,15.0,5.2,[(0,.32,1.0),(.32,.80,.3),(.80,1,.95)],0,'rojo',0,.98,0,.80,0,dx=-.9,extra=ap,mascaron=0)
    return con(INF,f,pin={k:('2a0a08','4a1410') for k in('rojo','ocre','verde','azul')},lat=HNEGRO,bau=lambda *a:None,cubierta=cub_rota(.16,'ff4a08'),farola=lambda x,y,z,s=1.:None)
# ================= arbol vivo =================
ARB=[('33291a','65523a','96805c'),('241c12','46382a','6a5842'),('3a2e1e','6a563c','987f5a'),('2c2316','544430','7c6848'),('1a150e','342a1e','4e4232')]
def corteza(): return mt('cort',lambda:(lambda m:(m.base(m.mix(m.ramp(m.noise(m.coord(),2.2,9,.75),[(.52,(0,0,0)),(.66,(.8,.8,.8))]),m.mix(1.,m.ramp(m.noise(m.coord((3,3,3)),1.7,10,.75,.6),[(.30,'20180f'),(.52,'57452f'),(.74,'8a7350')]),ao(m,.14,.85),'MULTIPLY'),m.ramp(m.noise(m.coord(),15,6,.7),[(.35,'2c3a18'),(.7,'67793a')])),.88),m.bump(m.noise(m.coord((3,3,3)),3.2,9,.8),.9,.05),m.m)[2])(M('co')))
def follaje(R,x,y,z,r,n,cs=('24401a','4a6e28','7d9a44'),flor=None,al=.6):
    a=R.uniform(0,TA,n);d=r*R.random(n)**.5;b=nz((64,64),7,int(abs(x*13+y*7))+3);X=x+d*np.cos(a)*(1+.10*np.sin(a*5));Y=y+d*np.sin(a)*(1+.10*np.cos(a*4));hh=al*np.sqrt((1-(d/r)**2).clip(0,1))+.22*b[((np.sin(a)*d/r+1)*31).astype(int),((np.cos(a)*d/r+1)*31).astype(int)]*al;P=np.c_[X,Y,z+hh*R.uniform(.55,1,n)];N=np.c_[np.cos(a)*d/r*.9,np.sin(a)*d/r*.9,np.full(n,.75)]+R.normal(0,.42,(n,3));t=((P[:,2]-z)/al).clip(0,1);C=pal(R,n,cs,.18)*(.42+.72*t)[:,None];leaves(P,N,.17,R,C,leafmat(.30),.55)
    if flor: k=max(4,n//160);i=R.integers(n,size=k);[[ico(.034,2,mt('fl'+flor,lambda:colmat2(flor)),(P[j,0]+.045*math.cos(w),P[j,1]+.045*math.sin(w),P[j,2]+.08),None,(1,1,.5)) for w in np.arange(5)*TA/5]+[ico(.024,2,mt('flc',lambda:colmat2('e0b040')),(P[j,0],P[j,1],P[j,2]+.10))] for j in i]
def arbol(abre):
    nom='mito_arbol'+('_velas' if abre else '');L,W=13.4,4.6
    def f(R):
        bpy.context.scene.collection.objects.link(bpy.data.objects.new('REF',None));P=contorno(L,W,'nave');h=ancho(L,W,'nave');X=lambda u:(u-.5)*L;zb=.35;I=P-normales(P,True)*.12;relleno(P,.1,NEG());cubierta(R,I,zb,0,.21)
        G=Polygon(I);ms=piso_tex('arbP',16,8,110,9,[(G.buffer(.3),'musgo')],.9);q=np.random.default_rng(6)
        for i in range(11): # manchones de musgo sobre las tablas
            x,y=q.uniform(-6,4.5),q.uniform(-1.9,1.9);g=suave(unary_union([Point(x+q.normal(0,.4),y+q.normal(0,.3)).buffer(q.uniform(.18,.5)) for _ in range(5)]),.08).intersection(G.buffer(-.05));g=g.buffer(0)
            if g.area<.05: continue
            ext(g,zb+.02,zb+.045+.004*i,ms,.02);bx=g.bounds;m_=int(g.area*420);pt=np.c_[q.uniform(bx[0],bx[2],m_*3),q.uniform(bx[1],bx[3],m_*3)];pt=pt[[g.buffer(.05).contains(Point(p)) for p in pt]];n_=len(pt);leaves(np.c_[pt,np.full(n_,zb+.07)+q.uniform(0,.05,n_)],np.c_[q.normal(0,.5,(n_,2)),np.ones(n_)],.075,q,pal(q,n_,('2c4018','4d6627','7c8f44'),.22),leafmat(.1),.7)
        e=en_linea(P,.10);n=len(e);E=np.array([(x,y) for x,y,_ in e]);Nn=np.array([(math.sin(a),-math.cos(a)) for *_,a in e]);s=np.arange(n)*.10;K=s[-1]+.1
        for k in range(9): # raices trenzadas que forman la borda
            fr=round(K/(2.2+.35*(k%4)));ph=k*TA/9;off=.16*np.sin(s/K*TA*fr+ph)+.05*np.sin(s/K*TA*(fr*3)+k)+(.10 if k>5 else 0);zz=.62+.20*np.cos(s/K*TA*fr+ph)-.05*(k>5)*3;r=.075+.035*((k*37)%5)/4
            Q=np.c_[E+Nn*off[:,None],zz];soga(np.r_[Q,Q[:1]],r,corteza(),lados=9,suave=0)
        for s_ in(-1,1): # raices sueltas que cuelgan
            for i in range(13): x=q.uniform(-6.2,4.6);b=h(x);soga([(x,s_*(b+.05),.6),(x+q.normal(0,.2),s_*(b+.32),.35),(x+q.normal(0,.5),s_*(b+.55+q.uniform(0,.3)),0),(x+q.normal(0,.8),s_*(b+.75+q.uniform(0,.4)),-.3)],q.uniform(.03,.07),corteza(),lados=8)
        # tronco vivo en popa con copa, y raiz de proa enroscada
        for i in range(10): a=PI*.5+i*PI/9;soga([(-5.55+.35*math.cos(i*.7),.35*math.sin(i*.7),1.9),(-5.6+.55*math.cos(i*.7),.6*math.sin(i*.7),1.0),(-5.6+1.05*math.cos(i*.7),1.1*math.sin(i*.7),.42),(-5.6+1.5*math.cos(i*.7)*.8,1.5*math.sin(i*.7)*.95,.36)],.13,corteza(),lados=10)
        cyl(.44,1.9,corteza(),(-5.6,0,1.25),r2=.32,seg=22);Rr=np.random.default_rng(12)
        for x,y,z,r,m in((-6.0,0,2.1,1.35,2300),(-6.4,1.15,1.9,.85,900),(-6.4,-1.15,1.9,.85,900),(-5.2,.75,1.95,.75,700),(-5.3,-.8,1.95,.75,700)): follaje(Rr,x,y,z,r,m,flor='d9a0b8' if r>1 else None,al=.75)
        for i in range(5): g=(i-2)*.16;soga([(L/2-1.2,g*2.4,.75),(L/2-.1,g*1.1,.85),(L/2+.9,g*.6+.08*math.sin(i),1.05),(L/2+1.6,g*.3+.22,1.25),(L/2+1.75,.30+g*.2,1.35),(L/2+1.45,.42+g*.1,1.4),(L/2+1.25,.24,1.42)],.105-.012*abs(i-2),corteza(),lados=10)
        for x,y,r,m in((3.9,1.35,.42,230),(3.7,-1.5,.38,200),(.6,2.2,.40,220),(-2.0,-2.3,.45,260),(-3.3,2.15,.36,180),(1.9,-2.2,.34,170),(5.6,.55,.30,140)): follaje(Rr,x,y,.62,r,m,('2a481c','567c2e','93ad52'),'e6dcc0' if x>0 else 'c08ad0',.30)
        for i in range(12): x=q.uniform(-4,5);s_=q.choice((-1,1));y=s_*(h(x)-.16);[ico(.035,3,mt('tallo',lambda:colmat2('d8ceb0')),(x,y,.80)),ico(1,4,mt('hong',lambda:colmat2('9a3a22') if 1 else 0),(x,y,.87),None,(.10,.10,.055)),[ico(.013,2,mt('punt',lambda:colmat2('f0e8d8')),(x+.06*math.cos(a),y+.06*math.sin(a),.91)) for a in np.arange(5)*TA/5]]
        ob=[(-5.6,.62)]
        for x,H,Lv,Av in((.55,4.9,3.6,1.15),(-2.4,4.2,2.8,.90)): # arboles jovenes por mastiles
            ob.append((x,.3));[soga([(x+.42*math.cos(a),.42*math.sin(a),zb+.02),(x+.16*math.cos(a+.6),.16*math.sin(a+.6),zb+.5),(x+.09*math.cos(a+2),.09*math.sin(a+2),H*.6),(x+.03*math.cos(a+3),.03*math.sin(a+3),H)],.085,corteza(),lados=9) for a in np.arange(5)*TA/5]
            for s_ in(-1,1):
                if abre: hoja_f((x+.05,s_*.05),s_*.85,Lv,Av,H*.70,leaf_v(),('3f6420','a0b654'),s_*-.16,int(x*4+20),0,.55);soga([(x+.05+t*Lv*math.cos(.85)+.16*math.sin(t*PI*.5)*Lv*t*math.sin(.85),s_*(.05+t*Lv*math.sin(.85)-.16*math.sin(t*PI*.5)*Lv*t*math.cos(.85)),H*.70+.55*math.sin(PI*t)+.02) for t in np.linspace(0,1,24)],.032,corteza(),lados=8)
                else: soga([(x+.05,s_*.05,H*.70),(x+.35,s_*Lv*.22,H*.72),(x+.5,s_*Lv*.42,H*.66)],.11,mt('caplh',lambda:colmat2('6f8a34')),lados=12);ico(1,4,mt('caplh',lambda:colmat2('6f8a34')),(x+.55,s_*Lv*.46,H*.65),None,(.13,.20,.11),(0,0,-s_*.3))
            follaje(Rr,x,0,H-.1,.42,240,flor=None,al=.35)
        for i in range(16): x=q.uniform(-4,5.4);s_=q.choice((-1,1));ico(.045,3,LUZ('d8ff7a',2.2),(x,s_*h(x)*q.uniform(.75,1.05),q.uniform(.9,1.3)))
        F=P[::3];GEO[nom]=dict(borde=[pol(np.r_[F,F[:1]])]+[cuad(x,0,r) for x,r in ob],piso=pol(F),dx=-.1)
    return con(ARB,lambda R:grupo(lambda:f(R),(-.1,0,0)))
def leaf_v(): return mt('lfv',lambda:leafmat(.35,.5))
# ================= submarino enano =================
def submarino():
    C=suave(esp([(6.1,0),(5.9,.75),(5.0,1.55),(3.2,2.1),(.6,2.3),(-2.4,2.2),(-4.4,1.6),(-5.3,.8),(-5.6,0)]),.30);A=[(suave(esp([(5.2,0),(5.0,.6),(4.3,1.15),(2.7,1.5),(2.7,0)]),.10),'laton'),(rect(-1.9,-1.65,2.0,1.65),'madera'),(suave(esp([(-2.6,0),(-2.6,1.5),(-4.1,1.05),(-4.7,.55),(-4.7,0)]),.08),'reja')];D=[rect(1.88,-.6,2.82,.6),rect(-2.72,-.6,-1.8,.6)];F=[rect(-.5,1.5,.5,2.7)];W,H=16,7
    def ex(R,z):
        for x in np.arange(-4.4,5.3,.92): # costillas de laton con remaches
            l=LineString([(x,-4),(x,4)]).intersection(C.buffer(-.02).difference(unary_union([a for a,_ in A]+D+F).buffer(.10)))
            for g in (l.geoms if hasattr(l,'geoms') else [l]):
                if g.is_empty or g.length<.12: continue
                y0,y1=g.bounds[1],g.bounds[3];box('co',.13,y1-y0,.07,(x,(y0+y1)/2,z+.03),LATON(),(0,0,0),.02);[ico(.024,2,LATON(),(x,y,z+.07)) for y in np.arange(y0+.06,y1,.15)]
        for s in(-1,1):
            for x in(-1.3,.1 if s<0 else 1.5,1.5 if s<0 else 3.0): y=s*float(2.24 if x<2 else 2.0);aro(x,y,z*.62,.24,.055,LATON(),(PI/2-s*.7,0,0));ico(.20,4,VID('1f4a4a',.8),(x,y-s*.02,z*.62),None,(1,.6,1))
            grupo_r(lambda:ext(pul2((-.9,0),(.5,0),(.1,1.05),(-.75,1.25)),0,.09,LATON(),.03),(-2.9,s*1.95,z*.55),(0,0,0)).scale=(1,s,1);cyl(.13,1.9,HIERRO('6a3a1a',.4,.45,'cob'),(-2.6,s*1.78*0+s*1.86,z+.12),(0,PI/2,-s*.10),seg=20)
        x=-5.55;cyl(.20,.7,LATON(),(x-.2,0,.5),(0,PI/2,0),r2=.14,seg=24);aro(x-.62,0,.5,.98,.055,LATON(),(0,PI/2,0))
        for i in range(4): a=i*PI/2+.5;c,s=math.cos(a),math.sin(a);me=bpy.data.meshes.new('ph%d'%i);me.from_pydata([(x-.62+u,v*c,.5+v*s+u*.7) for u,v in((-.13,.16),(.13,.16),(.25,.80),(-.12,.90))],[],[(0,1,2,3)]);o=link(me,LATON());m=o.modifiers.new('s','SOLIDIFY');m.thickness=.05
        cyl(.36,.30,LATON(),(3.45,-1.78*0-1.72*0+1.72,z+.12),seg=30) if 0 else None;cyl(.17,1.0,LATON(),(-1.95*0+2.35,-1.88*0-1.9,z+.45),seg=22);box('ob',.34,.26,.24,(2.45,-1.9,z+1.0),LATON(),(0,0,0),.05);cyl(.09,.02,VID('1f5a5a',.9),(2.63,-1.9,z+1.0),(0,PI/2,0),seg=20)
        ico(1,5,LATON(),(6.05,0,.55),None,(.50,.34,.34));[cyl(.075,.62,HIERRO(),(6.35,.22*math.cos(a),.55+.22*math.sin(a)),(0,PI/2,0),r2=.01,seg=10) for a in np.arange(5)*TA/5];[aro(5.35,q*.95,z+.04,.16,.04,LATON()) or ico(.13,4,LUZ('ffe0a0',2.),(5.35,q*.95,z+.05),None,(1,1,.6)) for q in(-1,1)]
        tubo([(-1.7,-1.98,z+.08),(-.2,-1.98,z+.08),(-.2,-2.08,z+.08),(1.6,-2.08,z+.08)],.06,HIERRO('6a3a1a',.4,.45,'cob'))
    return nave('mito_submarino',.3,C,A,D,F,lambda:casco_tex('sub',W,H,125,101,'6e4c26','4a3a24','c8a868',[(C.difference(C.buffer(-.18)),'3a4a42')],mn=.7,sucio_=.8,oxi=.35,met=.6),PIS_('subP',W,H,A,D,F),1.05,extra=ex,led='ffc070',mot=[],filo_=('5a3a1c',),marco='6b4c26',chapas=.14)
def pul2(*P): return Polygon(P).buffer(0)
PIS_=lambda n,W,H,A,D,F,sd=3,ppu=115:(lambda:piso_tex(n,W,H,ppu,sd,A+[(unary_union(list(D)+list(F)),'laton')]))
LISTA=[('mito_fantasma',22.2,7.4,lambda:fantasma(0)),('mito_fantasma_velas',22.4,7.6,lambda:fantasma(1)),('mito_huesos',18.4,6.8,lambda:huesos(0)),('mito_huesos_velas',18.4,6.8,lambda:huesos(1)),('mito_elfico',19.6,6.2,lambda:elfico(0)),('mito_elfico_velas',19.6,9.4,lambda:elfico(1)),('mito_hielo',18.4,8.2,lambda:hielo(0)),('mito_hielo_velas',18.4,8.2,lambda:hielo(1)),('mito_volador',18.6,10.4,lambda:volador(0)),('mito_volador_velas',18.6,14.6,lambda:volador(1)),('mito_infernal',20.4,7.8,lambda:infernal(0)),('mito_infernal_velas',20.4,7.8,lambda:infernal(1)),('mito_arbol',18.2,7.4,lambda:arbol(0)),('mito_arbol_velas',18.2,8.4,lambda:arbol(1)),('mito_submarino',14.2,6.6,submarino)]
if __name__=='__main__':
    spp,ppu=int(sys.argv[1]),float(sys.argv[2]);so=set(sys.argv[3:])
    for n,w,h,f in LISTA:
        if so and n.split('_',1)[1] not in so: continue
        GEO.clear();hoja([(n,w,h,f())],spp,ppu if ppu>0 else 112,60,.4,sum(map(ord,n.replace('_velas',''))))
        p='out/cascos.json';J=json.load(open(p));J.update(GEO);json.dump(J,open(p,'w'))
