from muros import *
A=1.5 # media losa
def per(n,sg,seed): return nz((n,n),sg,seed,True)
class Campo:
    """f>0 liquido. malla n x n sobre [-A,A] (w,h en losas de 3 m opcional)"""
    def __init__(s,f,seed,libre=False): s.f0,s.seed,s.libre=f,seed,libre;s.o=Vector((seed*3.7,seed*1.3,0))
    def win(s,x,y): return np.clip((1-(np.abs(x)/A)**5),0,1)*np.clip((1-(np.abs(y)/A)**5),0,1) if not s.libre else 1.
    def __call__(s,x,y):
        x=np.asarray(x,float);y=np.asarray(y,float);k=s.seed
        w=.10*np.sin(2.3*x+k)*np.sin(2.7*y+1.7*k)+.055*np.sin(5.1*x-3.3*y+k)+.035*np.sin(9*x+7*y+2*k)
        return s.f0(x,y)+w*s.win(x,y)*(s.esc if hasattr(s,'esc') else 1)
smax=lambda a,b,k=.35:np.log(np.exp(a/k)+np.exp(b/k))*k
RW=.62
def dist(a,b): return lambda x,y:np.hypot(x-a,y-b)
def brazo(d):
    ux,uy=DIR[d][:2]
    def f(x,y): t=np.clip(x*ux+y*uy,0,9);return RW-np.hypot(x-t*ux,y-t*uy)
    return f
CX={'derecha':1,'izquierda':-1};CY={'arriba':1,'abajo':-1}
def campos():
    O=[]
    O.append(('lago_centro',lambda x,y:0*x+2.))
    for d in DIR: ux,uy=DIR[d][:2];O.append((f'lago_orilla_{d}',lambda x,y,ux=ux,uy=uy:-(x*ux+y*uy)))
    for a in CY:
        for b in CX:
            cx,cy=CX[b]*A,CY[a]*A
            O.append((f'lago_esquina_{a}_{b}',lambda x,y,cx=cx,cy=cy:A-np.hypot(x+cx,y+cy)))
            O.append((f'lago_rincon_{a}_{b}',lambda x,y,cx=cx,cy=cy:np.hypot(x-cx,y-cy)-A))
    O.append(('rio_recto_horizontal',lambda x,y:RW-np.abs(y)));O.append(('rio_recto_vertical',lambda x,y:RW-np.abs(x)))
    for a in CY:
        for b in CX:
            cx,cy=CX[b]*A,CY[a]*A;O.append((f'rio_curva_{a}_{b}',lambda x,y,cx=cx,cy=cy:RW-np.abs(np.hypot(x-cx,y-cy)-A)))
    op={'arriba':'abajo','abajo':'arriba','derecha':'izquierda','izquierda':'derecha'}
    def une(ds):
        F=[brazo(d) for d in ds]
        def f(x,y): return np.max([q(x,y) for q in F],0)
        return f
    for d in DIR: O.append((f'rio_T_{d}',une([q for q in DIR if q!=op[d]])))
    O.append(('rio_cruz',une(list(DIR))))
    for d in DIR: O.append((f'rio_final_{d}',une([d])))
    for d in DIR:
        ux,uy=DIR[d][:2];b=brazo(d);O.append((f'desembocadura_{d}',lambda x,y,ux=ux,uy=uy,b=b:np.maximum(-(x*ux+y*uy),b(x,y))))
    return O
def rocas_borde(R,F,xs,ys,tile):
    """rocas por la orilla; en las uniones usa grupos fijos"""
    L=rocalib();hx_,hy=xs,ys;puestas=[]
    def pon(x,y,r,z,RR=R): puestas.append((x,y,r));piedra(RR,x,y,z,r,L)
    if tile:
        g=np.linspace(-A,A,601)
        for eje,sgn in(('v',1),('v',-1),('h',1),('h',-1)):
            v=F(np.full_like(g,sgn*A),g) if eje=='v' else F(g,np.full_like(g,sgn*A));c=np.where(np.diff(np.sign(v))!=0)[0]
            for i in c:
                p=(g[i]+g[i+1])/2;lado=1 if v[i+1]<0 else -1;K=np.random.default_rng(500+(eje=='v')*10+(lado>0))
                for j in range(7):
                    al=(j-3)*.075+K.normal(0,.012);de=lado*(.035+abs(K.normal(0,.045)));r=K.uniform(.055,.11);x,y=(sgn*A+al,p+de) if eje=='v' else(p+de,sgn*A+al);pon(x,y,r,.03,K)
    lim=.30 if tile else 9
    for ga,(rmin,rmax,sep,n) in enumerate(((.09,.17,.80,2600),(.03,.075,.75,2600))):
        X=R.uniform(-hx_,hx_,n);Y=R.uniform(-hy,hy,n);V=F(X,Y);Rr=R.uniform(rmin,rmax,n)
        for x,y,v,r in zip(X,Y,V,Rr):
            if tile and (abs(x)>A-lim*(.95 if ga==0 else .8) or abs(y)>A-lim*(.95 if ga==0 else .8)): 
                if abs(x)>A-.10-r or abs(y)>A-.10-r: continue
            c=-.05-r*.25 if ga==0 else -.10-.10*R.random()
            if abs(v-c)>(.045 if ga==0 else .10): continue
            if any((x-a)**2+(y-b)**2<((r+q)*sep)**2 for a,b,q in puestas): continue
            pon(x,y,r,.03 if ga==0 else .0)
def malla(xs,ys,p=.0125): return np.meshgrid(np.linspace(-xs,xs,int(2*xs/p)+1),np.linspace(-ys,ys,int(2*ys/p)+1))
PN=240
_P={}
def per_(X,Y,sg,seed):
    k=(sg,seed)
    if k not in _P:_P[k]=per(PN,sg,seed)
    return map_coordinates(_P[k],[((Y+A)/(2*A)*PN)%PN,((X+A)/(2*A)*PN)%PN],order=1,mode='grid-wrap')
def fondo(F,xs,ys,seed,agua=1):
    X,Y=malla(xs,ys,.02);V=F(X,Y);n1,n2,n3=per_(X,Y,14,1),per_(X,Y,4,2),per_(X,Y,1.3,3);w=F.win(X,Y);an=-.27+.05*n2*w+.03*n1*w
    Z=.05+.012*n2+.006*n3-.35*np.clip(V+.03,0,1)-.22*np.clip(-V-.12,0,1);C=lerp(c_('30281f'),c_('83735d'),(.5+.12*n1+.12*n2+.08*n3-.9*np.clip(V+.05,0,.4)).clip(0,1));k=(V>an)&((V<.03)|bool(agua))
    if k.any(): grid(X,Y,Z,C,mt('fo',lambda:colmat(.9,.5,40,.2)),k)
def agua3(F,xs,ys,seed):
    X,Y=malla(xs,ys,.015);V=F(X,Y);n1,n2,n3=per_(X,Y,26,11),per_(X,Y,8,12),per_(X,Y,3,13);t=(V/.46+.05*n1).clip(0,1);t=t*t*(3-2*t);C=lerp(c_('365851'),c_('061d24'),(t*.95+.06*n1+.02*n2).clip(0,1));br=np.exp(-((V-.03)/.035)**2)*(.35+.2*n2).clip(0,.7);C=lerp(C,c_('8fa8a2'),br.clip(0,.55))
    def f():
        m=M('w');a=m.n('ShaderNodeVertexColor',layer_name='col');m.base(a.outputs[0],.07);m.p.inputs['Specular IOR Level'].default_value=.6;return m.m
    k=V>-.06
    if k.any(): grid(X,Y,.012+.004*n2+.0022*n3,C,mt('ag',f),k)
def escena(F,xs,ys,tile,agua,seed):
    def f(R):
        fondo(F,xs,ys,seed,agua);rocas_borde(R,F,xs,ys,tile)
        if agua: agua3(F,xs,ys,seed)
        if hasattr(F,'isla'):
            pass
    return f
def srgb(h): return np.array([int(h[i:i+2],16) for i in(0,2,4)],float)
PAL={'lava':('190a07','5a1206','d8370a','ff8a14','ffe07a','ff5a10'),'acido':('0c2008','1f5210','4f9e14','9be02a','e6ffa0','8dff30')}
def pinta(liq,F,xs,ys,im,seed):
    """compone lava o acido en 2D bajo las rocas, con su luz"""
    H,Wd=im.height,im.width;X,Y=np.meshgrid((np.arange(Wd)+.5)/Wd*2*xs-xs,ys-(np.arange(H)+.5)/H*2*ys);V=F(X,Y);w=F.win(X,Y);P_=PAL[liq];G=[srgb(q) for q in P_]
    n1=per_(X,Y,17,21);n2=per_(X,Y,6,22);n3=per_(X,Y,1.6,23);nb=per_(X,Y,34,24)
    u=nz(X.shape,26,seed+40);u2=nz(X.shape,9,seed+41);n1=n1*(1-w)+u*w if w is not 1. else u;n2=n2*(1-w)+u2*w if w is not 1. else u2
    if liq=='lava':
        cr=np.exp(-np.abs(n1)/.24)+.62*np.exp(-np.abs(n2)/.19)*(nb>-.4);t=(.13+cr*.92+.05*n3+.10*nb+.22*np.exp(-np.clip(V,0,9)/.10)).clip(0,1.15)
    else:
        bu=np.exp(-((np.abs(n2)-.9)/.22)**2);t=(.34+.13*n1+.07*n2+.35*bu*(n1>.2)+.02*n3+.25*np.exp(-np.clip(V,0,9)/.09)).clip(0,1.1)
    st=[0,.28,.55,.82,1.1];C=np.zeros((*X.shape,3))
    for i in range(3): C[...,i]=np.interp(t,st,[g[i] for g in G[:5]])
    al=np.clip((V+.05)/.02,0,1);base=np.zeros((H,Wd,4));glow=np.clip(np.exp(np.minimum(V,0)/.20)*.50,0,1);base[...,:3]=G[5];base[...,3]=glow
    a=al[...,None];rgb=C*a+base[...,:3]*(1-a);A_=al+(1-al)*glow
    B_=Image.fromarray(np.dstack([rgb,A_*255]).clip(0,255).astype('uint8'),'RGBA')
    q=np.asarray(im).astype(float);k=(np.exp(-np.abs(V)/.16)*.55)[...,None];q[...,:3]=255-(255-q[...,:3])*(1-k*G[5]/255*.85);B_.alpha_composite(Image.fromarray(q.clip(0,255).astype('uint8'),'RGBA'));return B_
def losas(): return [(n,Campo(f,i+1),A,A,True) for i,(n,f) in enumerate(campos())]
def libres():
    O=[];rng=np.random.default_rng(9)
    def blob(r,ex,ph,am=1): return lambda x,y:(lambda a,d:r*(1+am*(.12*np.sin(2*a+ph)+.09*np.sin(3*a+2.1*ph)+.05*np.sin(5*a+ph)))-d)(np.arctan2(y,x/ex),np.hypot(x/ex,y))
    O+=[('charco_pequeno_1',Campo(blob(.42,1,.5),41,1),.95,.95),('charco_pequeno_2',Campo(blob(.45,1.3,2.),42,1),1.1,.95),('charco_mediano_1',Campo(blob(.85,1.2,1.2),43,1),1.7,1.5),('charco_mediano_2',Campo(blob(.9,1,3.3),44,1),1.55,1.55),('charco_alargado',Campo(blob(.6,2.3,4.),45,1),2.1,1.15),('charco_vertical',Campo(lambda x,y:blob(.6,2.3,1.)(y,x),46,1),1.15,2.1)]
    for q in O[:2]: q[1].esc=.35
    for q in O[2:]: q[1].esc=.7
    a=blob(1.5,1.25,.8);O.append(('lago_entero_grande',Campo(a,47,1),2.75,2.4))
    b1,b2=blob(1.15,1,.3),blob(.95,1,2.2);O.append(('lago_entero_rinon',Campo(lambda x,y:smax(b1(x+.95,y-.25),b2(x-1.05,y+.3),.22),48,1),2.75,2.0))
    c1,c2=blob(1.7,1.1,1.9),blob(.55,1.1,.7);O.append(('lago_entero_con_isla',Campo(lambda x,y:np.minimum(c1(x,y),-c2(x-.25,y+.1)),49,1),2.7,2.6))
    d1,d2,d3=blob(1.0,1.1,.4),blob(.8,1.2,1.4),blob(.55,1,2.7);O.append(('lago_entero_irregular',Campo(lambda x,y:smax(smax(d1(x+1.1,y+.6),d2(x-.8,y-.1),.2),d3(x-.1,y-1.25),.2),50,1),2.85,2.4))
    return [(n,F,x,y,False) for n,F,x,y in O]
def parte(L,tag):
    for agua in AG:
        it=[];D={}
        for i,(n,F,xs,ys,tile) in enumerate(L): it.append((n,2*xs,2*ys,escena(F,xs,ys,tile,agua,i)));D[n]=(F,xs,ys,i)
        def post(n,im):
            if agua: im.save(f'out/liquido_agua_{n}.png');return
            F,xs,ys,i=D[n]
            for q in('lava','acido'): pinta(q,F,xs,ys,im,i).save(f'out/liquido_{q}_{n}.png')
        t=time.time()
        try: hoja(it,spp=32,ancho=17,mar=.5,post=post,seed=5,pre=rocalib)
        except Exception: import traceback;traceback.print_exc()
        print('##',tag,agua,round(time.time()-t),flush=True)
AG=(1,0)
if __name__=='__main__':
    T_=losas();a=sys.argv[1]
    if a=='prueba': parte([q for q in T_ if q[0] in('lago_orilla_arriba','lago_esquina_arriba_derecha','lago_rincon_arriba_derecha','rio_recto_horizontal','rio_curva_abajo_derecha','desembocadura_derecha')],'p')
    if a=='1': parte(T_[:13],'1');parte(T_[13:24],'2')
    if a=='2': parte(T_[24:],'3');parte(libres(),'4')
    if a=='agua': AG=(1,);parte(T_[:13],'1');parte(T_[13:24],'2');parte(T_[24:],'3');parte(libres()[6:],'4')
    if a=='chicos': AG=(1,0);parte(libres()[:6],'5')
