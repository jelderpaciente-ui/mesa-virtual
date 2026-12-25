from hoja import *
import sys
# unidad = 1 casilla. Rieles a la medida de cueva_rieles: ancho de via .864, durmiente 1.376, radio 2.4
PI=math.pi;TA=2*PI
RC=lambda i=0:mt('rc%d'%i,lambda:[pr(*CUEVA,moss=.05,sc=1.2),pr('2b2723','4a4037','6e6354',sc=1.1),pr('38302a','5f5346','857664',sc=1.3),pr('363533','5d5b57','8a877f',sc=1.2)][i])
WX=lambda t=0:mt('wx%d'%t,lambda:wd(0,1.6,t));WY=lambda t=0:mt('wy%d'%t,lambda:wd(1,1.6,t))
WV=lambda ax=0:mt('wv%d'%ax,lambda:wood('2b2018','5c4735','8b7258',ax,1.5))   # madera vieja, gris
FE=lambda:mt('fe',lambda:metal('6b645c',.35));NE=lambda:mt('ne',hie);CO=lambda:mt('co',cuerda)
CORTE=lambda:mt('corte',lambda:(lambda m:(m.base(m.ramp(m.noise(m.coord((1,1,1)),9,4),[(.3,'a07c50'),(.7,'d8b787')]),.8),m.m)[1])(M('corte')))
def viga(R,x0,y0,x1,y1,a,h,z,t=0,vieja=0):
    L=math.hypot(x1-x0,y1-y0);return box('v',L,a,h,((x0+x1)/2,(y0+y1)/2,z),WV() if vieja else WX(t),(0,0,math.atan2(y1-y0,x1-x0)),.014,.006,R)
def poste(x,y,h=.62,r=.085): cyl(r,h,WV(2) if 0 else WX(1),(x,y,h/2),seg=20);cyl(r*.94,.012,CORTE(),(x,y,h+.004),seg=20)
def clavo(x,y,z): cyl(.017,.02,NE(),(x,y,z),seg=8)
def tablas(R,x0,x1,y0,y1,z=.3,t=(0,1),falta=(),vieja=0,a=(.17,.25),des=.035,cl=1,lib=(1,1)):
    """tablero: tablas a lo largo de y, una tras otra en x; ocupa justo x0..x1"""
    x=x0;i=0
    while x<x1-.02:
        w=min(R.uniform(*a),x1-x);w=x1-x if x1-x-w<.09 else w;d0,d1=(R.uniform(-des,des)*k for k in lib)
        if i not in falta:
            m=WV(1) if vieja and R.random()<.65 else WY(int(R.choice(t)));box('t',w-.014,y1-y0+d1-d0,.07,(x+w/2,(y0+y1+d0+d1)/2,z+R.uniform(-.008,.008)),m,(R.normal(0,.006),R.normal(0,.01),R.normal(0,.004)),.01,.004,R)
            if cl:
                for y in(y0+.11,y1-.11): clavo(x+w/2+R.uniform(-.03,.03),y,z+.04)
        x+=w;i+=1
def arco(r,a0,a1,n): return [(r*math.cos(a),r*math.sin(a)) for a in np.linspace(a0,a1,n)]
# ---- via ----
def via(R,P,z=.0,dur=1,rie=1,cada=.4,vieja=0,rotos=0,rm=None):
    """P: puntos (x,y) del eje, muy seguidos"""
    P=np.array(P);d=np.diff(P,axis=0);s=np.r_[0,np.cumsum(np.hypot(*d.T))];L=s[-1];at=lambda u:np.array([np.interp(u,s,P[:,0]),np.interp(u,s,P[:,1])]);tg=lambda u:(lambda v:v/np.linalg.norm(v))(at(min(L,u+.03))-at(max(0,u-.03)))
    n=max(2,round(L/cada))
    if dur:
        for i in range(n):
            u=(i+.5)*L/n;p=at(u);t=tg(u);g=math.atan2(t[1],t[0]);
            if rotos and R.random()<.3: g+=R.normal(0,.35);p=p+R.normal(0,.09,2)
            box('d',.205,1.376*(R.uniform(.55,.9) if rotos and R.random()<.3 else 1),.11,(p[0],p[1],z+.055+R.uniform(0,.004)),(WV(1) if vieja or i%3==1 else WY(1)),(0,0,g+R.normal(0,.025)),.018,.009,R)
    if rie:
        for q in(-.432,.432):
            U=np.linspace(0,L,max(8,int(L*14)));pts=[]
            for u in U:
                t=tg(u);p=at(u)+q*np.array([-t[1],t[0]]);pts.append(p)
            pts=np.array(pts)
            if rotos:
                k=int(len(pts)*(.62 if q>0 else .45));pts=pts[:k].copy();pts[-6:]+=np.linspace(0,1,6)[:,None]**2*np.array([0,.28 if q>0 else -.2])
            riel(pts,z+.11,rm)
def riel(pts,z,m=None):
    n=len(pts);t=np.gradient(pts,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True);N=np.c_[-t[:,1],t[:,0]];pr_=[(-.055,0),(-.055,.02),(-.02,.03),(-.02,.075),(-.035,.085),(-.035,.12),(.035,.12),(.035,.085),(.02,.075),(.02,.03),(.055,.02),(.055,0)];k=len(pr_)
    v=[(*(pts[i]+N[i]*a),z+b) for i in range(n) for a,b in pr_];f=[(i*k+j,(i+1)*k+j,(i+1)*k+(j+1)%k,i*k+(j+1)%k) for i in range(n-1) for j in range(k)]+[tuple(range(k)),tuple((n-1)*k+j for j in reversed(range(k)))]
    me=bpy.data.meshes.new('r');me.from_pydata(v,[],f);me.update();return link(me,m or mt('riel',lambda:metal('8b857c',.32)))
def rec(x0,y0,x1,y1): n=max(6,int(math.hypot(x1-x0,y1-y0)*12));return np.c_[np.linspace(x0,x1,n),np.linspace(y0,y1,n)]
def grava(R,n,sx,sy,r=(.02,.05),z=0,m=(0,1,2)):
    for i in range(n): rock(int(R.integers(9999)),R.uniform(*r),RC(int(R.choice(m))),(R.uniform(-sx,sx),R.normal(0,sy/2),z),3)
def cur(r,g,dy=0,dx=0): # arco que sale hacia +x desde el origen y dobla hacia -y
    a=np.linspace(PI/2,PI/2-g,max(10,int(r*g*12)));return np.c_[r*np.cos(a)+dx,r*np.sin(a)-r+dy]
def centra(P): P=np.array(P);return P-(P.max(0)+P.min(0))/2
def r2(R): via(R,rec(-1,0,1,0));grava(R,22,.95,.5)
def r_c45(R): via(R,centra(cur(2.4,PI/4)))
def r_c45g(R): via(R,centra(cur(4.8,PI/4)))
def r_desv(R):
    via(R,rec(-3,1.2,3,1.2));C=cur(2.4,PI/2,1.2,-2.4);via(R,C,.004,dur=0)
    via(R,np.c_[-C[:,0],C[:,1]],.004,dur=0);via(R,rec(0,-.3,0,-1.9),.002)
    for x,y,g in((-.95,.35,-.5),(-.45,-.1,-.95),(.95,.35,.5),(.45,-.1,.95)): box('d',.2,1.5,.11,(x,y,.05),WY(1),(0,0,g+PI/2*0),.018,.009,R)
def r_lado(R): via(R,rec(-2.2,.9,2.2,.9));C=cur(4.4,PI/3.4,.9,-2.0);via(R,C[14:],.003,rie=0);via(R,C,.006,dur=0)
def r_cruz(R):
    via(R,rec(-1.5,0,1.5,0));via(R,rec(0,-1.5,0,-.75),.0);via(R,rec(0,.75,0,1.5),.0);via(R,rec(0,-1.5,0,1.5),.004,dur=0)
def r_tope(R):
    via(R,rec(-1.1,0,.7,0))
    for y in(-.432,.432): viga(R,-.15,y,.75,y,.15,.16,.42);viga(R,.05,y,.7,y,.13,.14,.62);cyl(.09,.75,WX(1),(.72,y,.38),seg=18);cyl(.085,.012,CORTE(),(.72,y,.76),seg=18)
    box('t',.24,1.75,.24,(.62,0,.78),WY(0),(0,0,0),.02,.008,R);box('h',.05,.34,.2,(.485,-.432,.78),NE());box('h',.05,.34,.2,(.485,.432,.78),NE());grava(R,20,1,.5)
def tierra_sobre(R,P,ancho,seed,cub=.55):
    P=np.array(P);L=len(P);no=150;t=np.gradient(P,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True);N=np.c_[-t[:,1],t[:,0]];o=np.linspace(-ancho,ancho,no);X=P[:,0:1]+N[:,0:1]*o;Y=P[:,1:2]+N[:,1:2]*o
    a,b,c=nz((L,no),(9,7),seed),nz((L,no),(3,3),seed+1),nz((L,no),(1,1),seed+2);Z=.10+cub*.12+.045*a+.007*b+.003*c-.24*(np.abs(o)/ancho)**4;C=lerp(c_('2d2620'),c_('86755f'),(.42+.09*a+.05*b+.06*c).clip(0,1));grid(X,Y,Z,C,mt('tie',lambda:colmat(.95,.6,30,.2)),(np.abs(o)[None]<ancho*(.86+.05*a)))
def dens(P,k=6): P=np.array(P);u=np.linspace(0,len(P)-1,len(P)*k);i=np.arange(len(P));return np.c_[np.interp(u,i,P[:,0]),np.interp(u,i,P[:,1])]
def r_ent(R): P=rec(-2,0,2,0);via(R,P,vieja=1,rm=mt('oxi',lambda:metal('5b3a26',.75,.5)));tierra_sobre(R,dens(P),.78,5);grava(R,40,1.9,.8,(.02,.06),.1)
def r_entc(R): P=centra(cur(4.8,PI/4));via(R,P,vieja=1,rm=mt('oxi',lambda:metal('5b3a26',.75,.5)));tierra_sobre(R,dens(P),.78,9)
def r_roto(R): via(R,rec(-2,0,2,0),vieja=1,rotos=1,rm=mt('oxi',lambda:metal('5b3a26',.75,.5)));grava(R,60,1.9,.9,(.02,.08))
def torna(R):
    tablero_r(R,1.45);via(R,rec(-1.42,0,1.42,0),.34)
def tablero_r(R,r,z=.3):
    x=-r+.03
    while x<r-.05:
        w=min(R.uniform(.17,.25),r-.03-x);h=math.sqrt(max(.02,r*r-max(abs(x),abs(x+w))**2))
        box('t',w-.014,2*h,.07,(x+w/2,0,z+R.uniform(-.006,.006)),WY(int(R.integers(2))),(0,0,R.normal(0,.003)),.01,.003,R);x+=w
    sector(r-.10,r+.05,0,TA,z-.1,z+.07,WV(),n=80);[clavo(q[0],q[1],z+.08) for q in arco(r-.03,0,TA,25)]
# ---- puentes ----
def caballete(R,P,z=.62):
    """puente de madera para la via: largueros, travesanos y postes a los lados"""
    P=np.array(P);d=np.diff(P,axis=0);s=np.r_[0,np.cumsum(np.hypot(*d.T))];L=s[-1];at=lambda u,o:(lambda i:(lambda t:P[i]+o*np.array([-t[1],t[0]]))((P[min(len(P)-1,i+1)]-P[max(0,i-1)])/np.linalg.norm(P[min(len(P)-1,i+1)]-P[max(0,i-1)])))(int(np.abs(s-u).argmin()))
    n=max(2,round(L/1.0))
    for o in(-.86,-.45,.45,.86):
        for i in range(n):
            a,b=at(L*i/n,o),at(L*(i+1)/n,o);viga(R,*a,*b,.15,.17,z-.12-(.12 if abs(o)>.6 else 0),1)
    for i in range(n):
        a,b=at(L*(i+.05)/n,-.8),at(L*(i+.95)/n,.8);viga(R,*a,*b,.09,.09,z-.42,0,1);a,b=at(L*(i+.05)/n,.8),at(L*(i+.95)/n,-.8);viga(R,*a,*b,.09,.09,z-.5,0,1)
    m=max(2,round(L/1.33))
    for i in range(m):
        u=L*(i+.5)/m;a,b=at(u,-1.0),at(u,1.0);viga(R,*a,*b,.16,.16,z-.3,1)
        for o in(-.98,.98): x,y=at(u,o);cyl(.09,z+.16,WX(1),(x,y,(z+.16)/2),seg=18);cyl(.085,.012,CORTE(),(x,y,z+.165),seg=18)
    via(R,P,z-.03,vieja=0)
def p_riel(R): caballete(R,rec(-2,0,2,0))
def p_rielc(R): caballete(R,centra(cur(4.8,PI/4)))
def p_vigas(R):
    for y in(-.42,.42): viga(R,-2.2,y+R.uniform(-.02,.02),2.2,y+R.uniform(-.02,.02),.2,.22,.3,vieja=1)
    x=-1.95;k=1
    while x<1.7: viga(R,x,-.34*k,x+.62,.34*k,.12,.1,.27,0,1);x+=.62;k=-k
    for x in(-1.95,-.05,1.9): viga(R,x,-.55,x,.55,.15,.1,.44,1);[clavo(x,y,.5) for y in(-.42,.42)]
def p_tablones(R):
    for i,y in enumerate((-.30,0,.30)): e=R.uniform(0,.12);viga(R,-1.95+e,y,1.95-R.uniform(0,.12),y,.285,.08,.2,i%2)
    for x in(-1.6,-.8,0,.8,1.6): viga(R,x+R.uniform(-.03,.03),-.52,x+R.uniform(-.03,.03),.52,.14,.07,.28,0);[clavo(x,y,.32) for y in(-.3,0,.3)]
def p_suelto(R):
    viga(R,-1.3,.10,1.2,.17,.24,.07,.1,0,1);viga(R,-1.1,-.14,1.35,-.17,.22,.07,.1,0);viga(R,-.85,-.36,-.8,.34,.13,.06,.18,1);viga(R,.7,-.35,.78,.38,.13,.06,.18,1)
def p_curvo(R):
    r=3.6;P=centra(cur(r,PI/3));c=P[0]-np.array([0,r])
    for o in(-.36,.36):
        Q=[(r+o)*np.array([math.cos(a),math.sin(a)])+c for a in np.linspace(PI/2,PI/2-PI/3,9)];[viga(R,*a,*b,.14,.14,.14,1) for a,b in zip(Q[:-1],Q[1:])]
    n=17
    for i in range(n): a=PI/2-(i+.5)/n*PI/3;x,y=r*np.array([math.cos(a),math.sin(a)])+c;box('t',(r+.5)*PI/3/n-.012,1.05+R.uniform(-.09,.09),.07,(x,y,.26+R.uniform(-.01,.01)),WY(int(R.integers(2))) if R.random()<.7 else WV(1),(0,R.normal(0,.015),a-PI/2+R.normal(0,.02)),.01,.005,R)
def p_roto(R):
    for y in(-.5,.5): viga(R,-2,y,-.35,y*.98,.15,.16,.16,1);viga(R,.5,y*1.02,2,y,.15,.16,.16,1)
    tablas(R,-2,-.35,-.68,.68,.3,vieja=1,des=.09,falta=(3,),lib=(1,1));tablas(R,.62,2,-.68,.68,.3,vieja=1,des=.09,falta=(1,))
    for x,y,g,l in((-.12,.2,.35,.9),(.2,-.25,-.5,.7),(.42,.35,.2,.55)): box('t',.18,l,.06,(x,y,.12),WV(1),(.15,.1,g),.01,.012,R)
# ---- pasarelas y plataformas ----
def larg(R,x0,x1,y): viga(R,x0,y,x1,y,.13,.16,.17,1)
def pas(L,post=1):
    def f(R):
        for y in(-.5,0,.5): larg(R,-L/2,L/2,y)
        tablas(R,-L/2,L/2,-.65,.65)
        if post:
            for x in((-L/2+.5,L/2-.5) if L>2.5 else(0,)):
                for y in(-.69,.69): poste(x,y,.5)
    return f
def pas_e90(R):
    for y in(-.5,.5): larg(R,-.95,.65,y)
    tablas(R,-.95,-.65+.0,-.65,.65);tablas(R,-.65,.65,-.65,.65)
    grupo(lambda:tablas(R,-.95,-.65,-.65,.65),(0,0,0),PI/2) if 0 else None
    box('m',1.3,.1,.05,(0,-.6,.365),WX(1),(0,0,0),.01,.004,R);box('m',.1,1.2,.05,(.6,0,.365),WY(1),(0,0,0),.01,.004,R);viga(R,-.6,-.55,.55,.6,.12,.05,.375,0)
    for x,y in((.69,-.69),(-.69,.69),(.69,.69),(-.69,-.69)): poste(x,y,.52)
def pas_e45(R):
    r=1.7;P=centra(cur(r,PI/4));c=P[0]-np.array([0,r]);n=9
    for i in range(n): a=PI/2-(i+.5)/n*PI/4;x,y=r*np.array([math.cos(a),math.sin(a)])+c;box('t',(r+.35)*PI/4/n-.012,1.3+R.uniform(-.05,.05),.07,(x,y,.3+.004*(i%2)),WY(int(R.integers(2))),(0,0,a-PI/2),.01,.004,R)
    for a in(PI/2-.12,PI/2-PI/4+.12):
        for q in(r-.69,r+.69): poste(q*math.cos(a)+c[0],q*math.sin(a)+c[1],.5)
def escal(L,W,n,bar=1):
    def f(R):
        for i in range(n):
            x=-L/2+(i+.5)*L/n;box('c',.03,W-.12,1.5/n,(x-L/n/2,0,1.5-(i+.45)*1.5/n),WY(1));box('e',L/n-.045,W-.1,.06,(x,0,1.5-i*1.5/n),WY(2 if i%4==1 else 0),(0,0,R.normal(0,.006)),.012,.006,R)
        for y in(-W/2+.05,W/2-.05): box('l',math.hypot(L,1.5),.1,.2,(0,y,.86),WX(1),(0,math.atan2(1.5,L),0),.012,.004,R)
        if bar:
            for x in(-L/2+.12,L/2-.12):
                for y in(-W/2+.05,W/2-.05): h=1.9 if x<0 else .6;cyl(.07,h,WX(1),(x,y,h/2),seg=16);cyl(.066,.012,CORTE(),(x,y,h+.004),seg=16)
    return f
def plat(W,H,vieja=0):
    def f(R):
        for y in np.linspace(-H/2+.12,H/2-.12,max(2,round(H/1.0)+1)): larg(R,-W/2,W/2,y)
        tablas(R,-W/2,W/2,-H/2,H/2,vieja=vieja,des=.05 if vieja else .012)
        if not vieja: viga(R,-W/2,-H/2+.02,W/2,-H/2+.02,.1,.1,.34,1);viga(R,-W/2,H/2-.02,W/2,H/2-.02,.1,.1,.34,1)
        for x in(-W/2+.06,W/2-.06):
            for y in(-H/2+.06,H/2-.06): poste(x,y,.52,.095)
        if W>3.5: [poste(0,y,.52,.095) for y in(-H/2+.06,H/2-.06)]
    return f
def plat_vieja(R):
    tablas(R,-1.5,.05,-1,.95,vieja=1,des=.16);tablas(R,.05,1.5,-.85,1.05,.28,vieja=1,des=.2,falta=(4,));viga(R,-1.35,-.35,.6,.25,.17,.06,.38,0,1);viga(R,.2,.75,1.4,.5,.16,.06,.37,1);viga(R,-1.45,-.7,1.4,-.62,.12,.06,.37,0)
def anden(R): # pasarela ancha para el borde de la via
    larg(R,-2,2,-.45);larg(R,-2,2,.45);tablas(R,-2,2,-.6,.6,.24,des=.03)
def andamio(R):
    for x in(-.55,.55):
        for y,q in((-.95,.02),(.95,-.02)): cyl(.06,.9,WX(0),(x,y,.45),seg=14);cyl(.056,.012,CORTE(),(x,y,.905),seg=14)
        cyl(.05,2.1,WY(0),(x,0,.55),(PI/2,0,R.normal(0,.02)),seg=12)
    for y in(-.8,-.27,.27,.8): cyl(.045,1.4,WX(0),(0,y,.64),(0,PI/2,R.normal(0,.03)),seg=12);[rope([(x+.075*math.cos(a),y+.075*math.sin(a),.66+.02*math.sin(3*a)) for a in np.linspace(0,TA,12)],.018,CO()) for x in(-.55,.55)]
    viga(R,-.5,-.75,.5,.7,.07,.05,.7,1)
# ---- barandas ----
def bar_p(x,y): box('p',.17,.17,.6,(x,y,.3),WY(1),(0,0,.1),.02);box('p',.13,.13,.012,(x,y,.605),CORTE(),(0,0,.1),.004)
def bar3(R):
    for x in(-1.3,0,1.3): bar_p(x,0)
    for a,b in((-1.5,0),(0,1.5)): viga(R,a,.01,b,-.01,.075,.06,.50,0);viga(R,a,.03,b,.03,.06,.06,.28,1)
def barc(R):
    P=centra(cur(2.0,PI/2))[::6];P=np.array([P[0],P[len(P)//3],P[2*len(P)//3],P[-1]]);[bar_p(*p) for p in P];[viga(R,*a,*b,.075,.06,.5,i%2) for i,(a,b) in enumerate(zip(P[:-1],P[1:]))]
def barr(R): bar_p(-1.1,0);bar_p(.35,.02);viga(R,-1.3,0,.5,.02,.075,.06,.5,0);viga(R,.4,.0,1.2,-.38,.075,.06,.12,0,1);box('p',.17,.5,.17,(1.05,.2,.09),WY(1),(0,0,.6),.02)
def grua_brazo(R,L,z,x0=0,y0=0,g=0):
    c,s=math.cos(g),math.sin(g);T=lambda a,b:(x0+a*c-b*s,y0+a*s+b*c)
    for o0,o1 in((-.24,-.10),(.24,.10)): viga(R,*T(-L*.32,o0),*T(L*.68,o1),.13,.17,z,0)
    n=int(L/.36)
    for i in range(n):
        u=-L*.30+(i+.5)*L*.6/n;w=.24-.14*(u+L*.32)/L;viga(R,*T(u,-w-.07),*T(u,w+.07),.075,.06,z+.11,1)
    x,y=T(-L*.12,0);cyl(.15,.62,WY(0),(x,y,z+.30),(PI/2,0,g),seg=24)
    for k in range(9): q=-.2+k*.05;xx,yy=T(-L*.12,q);aro2(xx,yy,z+.30,.158,.018,CO(),g)
    for o in(-.36,.36): xx,yy=T(-L*.12,o);box('s',.2,.09,.5,(xx,yy,z+.22),WX(1),(0,0,g),.015)
    xx,yy=T(-L*.12,.46);cyl(.018,.22,NE(),(xx,yy,z+.3),(PI/2,0,g),seg=10);rope([(*T(-L*.12+.12,0),z+.42),(*T(L*.3,0),z+.3),(*T(L*.66,0),z+.26)],.022,CO());xx,yy=T(L*.67,0);cyl(.10,.09,FE(),(xx,yy,z+.18),(PI/2,0,g),seg=24)
def aro2(x,y,z,r,w,m,g):
    bpy.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=w,location=(x,y,z),rotation=(PI/2,0,g),major_segments=28,minor_segments=6);bpy.context.object.data.materials.append(m)
def grua_g(R):
    tablero_r(R,1.5);grupo2=[(-.75,-.5,.75,-.5),(-.75,.5,.75,.5),(-.6,-.75,-.6,.75),(.5,-.75,.5,.75)]
    for a in grupo2: viga(R,*a,.2,.16,.44,1)
    for a in((-.9,-.9,-.2,-.3),(-.9,.9,-.2,.3),(.8,-.8,.3,-.25),(.8,.8,.3,.25)): viga(R,*a,.13,.12,.55,0)
    cyl(.26,.5,WX(1),(0,0,.6),seg=28);cyl(.25,.012,CORTE(),(0,0,.852),seg=28);grua_brazo(R,4.6,.95,.15,0,0);box('cp',.5,.62,.4,(-1.35,0,1.0),RC(3),(0,0,.05),.05,.03,R)
    x=.15+4.6*.68;box('pl',.62,.62,.34,(x-.02,0,.25),mt('blk',lambda:stone('6a675f','9a968c','bdb8ab')),(0,0,.1),.04,.03,R);rope([(x-.33,.02,.43),(x-.02,0,.52),(x+.3,-.02,.43)],.022,CO());rope([(x,.33,.43),(x-.02,0,.52),(x-.03,-.33,.43)],.022,CO())
def grua_c(R):
    for a in((-1.1,-.42,-.1,-.42),(-1.1,.42,-.1,.42),(-1.0,-.55,-1.0,.55),(-.2,-.55,-.2,.55)): viga(R,*a,.15,.14,.1,1)
    viga(R,-.95,-.4,-.35,0,.1,.1,.35,0);viga(R,-.95,.4,-.35,0,.1,.1,.35,0);grua_brazo(R,3.0,.55,-.2,0,0);aro(1.86,0,.5,.07,.02,NE())
def malacate(R):
    for x in(-.8,.8): viga(R,x,-.42,x,.42,.18,.14,.07,1);viga(R,x,-.3,x,.3,.13,.1,.5,0);[box('p',.12,.1,.5,(x,y,.3),WX(1),(y*.6,0,0),.012) for y in(-.17,.17)]
    cyl(.17,1.42,WX(0),(0,0,.56),(0,PI/2,0),seg=28)
    for k in range(15):
        bpy.ops.mesh.primitive_torus_add(major_radius=.185,minor_radius=.022,location=(-.36+k*.05,0,.56),rotation=(0,PI/2,0),major_segments=28,minor_segments=6);bpy.context.object.data.materials.append(CO())
    cyl(.02,.32,NE(),(1.0,0,.56),(0,PI/2,0),seg=10);box('m',.03,.42,.045,(1.14,.17,.56),NE());cyl(.03,.2,WX(1),(1.25,.36,.56),(0,PI/2,0),seg=12);rope([(.36,.17,.6),(.3,.5,.3),(.05,.62,.04),(-.35,.55,.03),(-.3,.78,.03)],.022,CO())
def pozo_reja(R):
    ne=M('negro');ne.base('020202',1);cyl(.5,.02,ne.m,(0,0,.01),seg=48);n=15
    for i in range(n): a=i*TA/n;box('p',.24,.20,.16,(.58*math.cos(a),.58*math.sin(a),.08),RC(3),(0,0,a+R.normal(0,.05)),.03,.012,R)
    aro(0,0,.17,.49,.03,NE())
    for q in(-.3,-.15,0,.15,.3): l=2*math.sqrt(.49**2-q*q);cyl(.018,l,NE(),(q,0,.17),(PI/2,0,0),seg=10)
    for q in(-.2,.2): cyl(.018,2*math.sqrt(.49**2-q*q),NE(),(0,q,.185),(0,PI/2,0),seg=10)
# ---- vagonetas ----
def vag(que):
    def f(R):
        ir=mt('vi',lambda:metal('4b5158',.5));fr=NE();box('b',1.62,.78,.05,(0,0,.34),WX(1) if que=='' else ir)
        if que=='': [viga(R,-.8,y,.8,y,.17,.04,.38,i%2) for i,y in enumerate((-.29,-.1,.1,.29))]
        for y in(-.42,.42): box('l',1.74,.05,.48,(0,y,.58),ir);box('r',1.84,.085,.06,(0,y*1.02,.83),mt('vr',lambda:metal('747b83',.38)))
        for x in(-.86,.86): box('l',.05,.84,.48,(x,0,.58),ir);box('r',.085,.94,.06,(x*1.02,0,.83),mt('vr',lambda:metal('747b83',.38)))
        for x in(-.6,0,.6):
            for y in(-.465,.465): box('h',.06,.03,.44,(x,y,.58),fr)
        for x in(-.52,.52):
            for y in(-.47,.47): cyl(.17,.07,fr,(x,y,.17),(PI/2,0,0))
        for q in(-1,1): aro(q*.98,0,.42,.07,.018,fr)
        if que=='m':
            for i in range(120): x,y=R.uniform(-.76,.76),R.uniform(-.34,.34);col(rock(i+5,R.uniform(.07,.15),RC(int(R.choice((1,3,3)))),(x,y,.62+.2*(1-(x/.85)**2)*(1-(y/.45)**2)+R.uniform(0,.05)),4),R)
        if que=='c':
            for i in range(50): x,y=R.uniform(-.74,.74),R.uniform(-.33,.33);col(rock(i+5,R.uniform(.07,.13),RC(3),(x,y,.58),4),R)
            for i in range(46): x,y=R.uniform(-.68,.68),R.uniform(-.3,.3);prisma(R,(x,y,.62),R.uniform(.2,.42),R.uniform(.05,.085),R.uniform(.5,1.4),R.uniform(0,TA),ROJO())
    return f
def vag_v(R):
    ir=mt('vi',lambda:metal('4b5158',.5));vr=mt('vr',lambda:metal('747b83',.38));fr=NE();box('l',1.74,.52,.05,(0,-.22,.05),ir);box('b',1.62,.05,.84,(0,.05,.45),ir) # de lado: se ve un costado y el fondo
    box('l2',1.74,.52,.05,(0,-.22,.88),ir);[box('l',.05,.52,.8,(x,-.22,.46),ir) for x in(-.86,.86)];box('r',1.84,.06,.085,(0,-.49,.9),vr);[box('r',.085,.06,.9,(x,-.49,.46),vr) for x in(-.88,.88)]
    for x in(-.6,0,.6): box('h',.06,.46,.03,(x,-.22,.92),fr)
    for x in(-.52,.52):
        for z in(.02,.86): cyl(.17,.07,fr,(x,.26,z+.0),(0,0,0))
        cyl(.03,.9,fr,(x,.26,.45),seg=12)
    for i in range(70): a=R.normal(0,.45);col(rock(i+5,R.uniform(.05,.13),RC(int(R.choice((1,3,3)))),(a,-.62-abs(R.normal(0,.28)),.05),4),R)
# ---- cargas ----
def barrilr(R,x,y,s=1,rot=0,acost=0,rojo=1):
    def g():
        w=mt('duela%d'%rojo,lambda:wood(*(('3a0c0a','7d1a16','a8332a') if rojo else('4a3018','7d5630','a87c4a')),2,3));wl=mt('tapa%d'%rojo,lambda:wood(*(('4a0f0c','8f201a','b53a2f') if rojo else('4a3018','7d5630','a87c4a')),1,2.6))
        for k in range(16):
            a=k*TA/16;box('d',.112*s,.05*s,.66*s,(.262*s*math.cos(a),.262*s*math.sin(a),.33*s),w,(0,0,a+PI/2),.01*s)
        for i in range(5): q=(-2+i)*.098*s;box('t',.097*s,2*math.sqrt((.256*s)**2-(max(0,abs(q)-.035*s))**2),.035*s,(q,0,.6*s),wl,(0,0,0),.007*s)
        for z,r in((.635,.292),(.47,.305),(.18,.305)): aro(0,0,z*s,r*s,.02*s,NE())
        if rojo: cyl(.045*s,.04*s,mt('corcho',lambda:colmat2('b08a5a')),(.05*s,.04*s,.635*s),seg=14);rope([(.05*s,.04*s,.65*s),(.12*s,.1*s,.70*s),(.2*s,.06*s,.66*s)],.012*s,CO())
    if acost: return grupo_r(g,(x,y,.30*s),(PI/2,0,rot))
    return grupo_r(g,(x,y,0),(0,0,rot))
def grupo_r(fn,loc,rot):
    an=set(bpy.context.scene.collection.objects);fn();p=bpy.data.objects.new('e',None);bpy.context.scene.collection.objects.link(p)
    for o in list(bpy.context.scene.collection.objects):
        if o not in an and o is not p and o.parent is None: o.parent=p
    p.location=loc;p.rotation_euler=rot;return p
def polv1(R): barrilr(R,0,0,1,.3)
def polv4(R): barrilr(R,-.32,.27,1,.3);barrilr(R,.33,.30,1,1.4);barrilr(R,-.02,-.3,1,2.2);barrilr(R,.75,-.25,1,.4,1,0)
def pila_tab(R):
    for z in range(3):
        for i in range(5):
            if z==2 and i in(0,4): continue
            y=-.5+i*.25+R.uniform(-.02,.02);d=R.uniform(-.1,.1);viga(R,-1.15+d,y,1.15+d+R.uniform(-.08,.08),y+R.uniform(-.02,.02),.225,.08,.05+z*.09,int(R.integers(2)),R.random()<.3)
def pila_vig(R):
    for y,z,h in((-.27,.13,0),(0,.13,1),(.27,.13,0),(-.13,.36,1),(.14,.36,0)):
        d=R.uniform(-.06,.06);cyl(.13,2.2,WX(h),(d,y,z),(0,PI/2,R.normal(0,.01)),seg=24)
        for s in(-1,1): cyl(.122,.012,CORTE(),(d+s*1.105,y,z),(0,PI/2,0),seg=24)
    for x in(-.7,.7): rope([(x+R.uniform(-.02,.02),y,z) for y,z in((-.44,.02),(-.42,.2),(-.25,.47),(-.1,.51),(.12,.51),(.27,.46),(.42,.2),(.44,.02))],.025,CO())
def tab_tir(R):
    for i in range(9): a=R.normal(0,.7);x,y=R.normal(0,.4),R.normal(0,.28);l=R.uniform(.5,1.25);viga(R,x-l/2*math.cos(a),y-l/2*math.sin(a),x+l/2*math.cos(a),y+l/2*math.sin(a),R.uniform(.13,.2),.05,.03+i*.045,int(R.integers(2)),R.random()<.6)
def bloque(R,x,y,z,s,g=0): col(box('b',s*R.uniform(.9,1.02),s*R.uniform(.9,1.02),s*.85,(x,y,z+s*.42),mt('blk',lambda:stone('6a675f','9a968c','bdb8ab')),(0,0,g+R.normal(0,.05)),.035,.018,R),R)
def bloq9(R):
    for i in range(4):
        for j in range(4): bloque(R,-.51+i*.34,-.51+j*.34,0,.335)
    for i in range(3):
        for j in range(3):
            if (i,j)!=(2,0): bloque(R,-.34+i*.34,-.34+j*.34,.29,.33)
def bloq4(R): [bloque(R,x,y,0,.32,g) for x,y,g in((-.17,-.17,0),(.18,-.16,.1),(-.17,.18,0),(.19,.19,-.1),(.6,-.1,.6))]
def caja_(R,x=0,y=0,g=0,lleno='',s=1):
    def f():
        a=.78*s;[viga(R,-a/2,-a/2+(i+.5)*a/4,a/2,-a/2+(i+.5)*a/4,a/4-.01,.04,.04,i%2) for i in range(4)]
        for q in(-1,1): box('l',a+.06,.05,.34*s,(0,q*a/2,.2*s),WX(0),(0,0,0),.01);box('l',.05,a,.34*s,(q*a/2,0,.2*s),WY(1),(0,0,0),.01)
        for u in(-1,1):
            for v in(-1,1): box('e',.1,.1,.38*s,(u*a/2,v*a/2,.21*s),WX(1),(0,0,0),.012)
        if lleno=='m': [col(rock(i+3,R.uniform(.06,.12),RC(int(R.choice((1,3)))) if i%5 else mt('oro',lambda:metal('c08a2a',.3,.9)),(R.uniform(-.3,.3)*s,R.uniform(-.3,.3)*s,.26*s),4),R) for i in range(42)]
    grupo_r(f,(x,y,0),(0,0,g))
def caja_v(R): caja_(R)
def caja_m(R): caja_(R,lleno='m')
def caja_rota(R):
    [viga(R,-.3,y,.3,y+.02,.17,.04,.03,i%2) for i,y in enumerate((-.25,-.05,.16))];box('l',.7,.05,.3,(.02,.33,.13),WX(0),(.5,0,.08),.01)
    for x,y,g,l in((.62,.1,.9,.6),(-.6,.2,2.1,.55),(.45,-.45,.2,.7),(-.4,-.5,-.5,.5),(.75,-.3,1.7,.4),(-.75,-.15,1.2,.35)): viga(R,x-l/2*math.cos(g),y-l/2*math.sin(g),x+l/2*math.cos(g),y+l/2*math.sin(g),.15,.04,.04+R.uniform(0,.05),int(R.integers(2)))
def carre(R): # carreton de mano: caja, dos varas y dos ruedas
    for y in(-.40,.40): viga(R,-1.35,y*.8,.75,y,.09,.09,.32,1)
    for x in(-1.22,-1.0,-.78): viga(R,x,-.4,x,.4,.07,.05,.38,0)
    [viga(R,-.5,y,.7,y,.2,.05,.40,i%2) for i,y in enumerate((-.32,-.11,.11,.32))]
    for y in(-.46,.46): box('l',1.3,.05,.3,(.1,y,.56),WX(1),(0,0,0),.01)
    for x in(-.53,.73): box('l',.05,.92,.3,(x,0,.56),WY(1),(0,0,0),.01)
    for y in(-.60,.60): bpy.ops.mesh.primitive_torus_add(major_radius=.34,minor_radius=.045,location=(.15,y,.38),rotation=(PI/2,0,0),major_segments=40,minor_segments=10);bpy.context.object.data.materials.append(WX(1));cyl(.07,.14,NE(),(.15,y,.38),(PI/2,0,0),seg=16)
    cyl(.03,1.3,NE(),(.15,0,.38),(PI/2,0,0),seg=10)
def pico_(R,x,y,g,z=.05):
    def f():
        cyl(.028,.95,WX(0),(0,0,0),(0,PI/2,0),seg=12)
        for s in(-1,1): o=cyl(.045,.36,NE(),(.45-.035,s*.18,.0),(PI/2*-s,0,s*.18),r2=.008,seg=10)
        box('c',.11,.13,.09,(.45,0,0),NE())
    grupo_r(f,(x,y,z),(0,0,g))
def pala_(R,x,y,g,z=.05):
    def f():
        cyl(.026,.9,WX(1),(-.1,0,0),(0,PI/2,0),seg=12);ico(1,4,mt('hoja',lambda:metal('7d7a74',.4)),(.5,0,-.01),lambda v:(abs(v.x)**4+abs(v.y)**4+abs(v.z)**4)**-.25,(.19,.135,.012));cyl(.03,.2,WX(1),(-.55,0,0),(PI/2,0,0),seg=12)
    grupo_r(f,(x,y,z),(0,0,g))
def herr(R): pico_(R,-.15,.2,.5);pala_(R,.1,-.15,-.35,.09);pico_(R,.25,.1,2.3,.13)
def mesa_h(R,L=1.9,W=.85):
    [viga(R,-L/2,y,L/2,y,W/4-.01,.06,.7,i%2) for i,y in enumerate(np.linspace(-W/2+W/8,W/2-W/8,4))]
    for x in(-L/2+.12,L/2-.12): viga(R,x,-W/2-.02,x,W/2+.02,.12,.05,.75,1)
def banco_t(R):
    mesa_h(R);pico_(R,-.35,.12,.25,.77);box('y',.26,.13,.12,(.62,-.12,.82),NE(),(0,0,.4));cyl(.05,.16,NE(),(.62,-.12,.9),(0,PI/2,.4),r2=.02,seg=14)
    for i in range(7): col(rock(i+40,R.uniform(.035,.07),mt('oro',lambda:metal('c08a2a',.3,.9)) if i%2 else RC(3),(.15+R.normal(0,.09),.18+R.normal(0,.07),.78),4),R)
    box('pl',.42,.3,.006,(-.1,-.2,.735),mt('pap',lambda:colmat2('d8c79c')),(0,0,.15),.001);cyl(.015,.32,WX(0),(.35,-.3,.75),(0,PI/2,.9),seg=8);aro(.72,.24,.76,.09,.02,CO());aro(.72,.24,.79,.075,.02,CO())
def mesa_l(R):
    mesa_h(R,3.4,.95);viga(R,-1.5,.2,-.2,.28,.16,.06,.80,1);viga(R,-1.4,-.05,-.3,.08,.15,.06,.80,0);pala_(R,.35,-.22,.15,.8);pico_(R,-.7,-.3,-.1,.8)
    for x in(.75,1.2): grupo_r(lambda:caja_(R,0,0,0,'m',.5),(x,.16,.72),(0,0,R.normal(0,.1)))
    barr2=lambda:(cyl(.13,.24,WX(1),(0,0,.12),seg=20),aro(0,0,.23,.13,.015,NE()));grupo_r(barr2,(1.5,-.25,.72),(0,0,0))
def lona(R):
    n=260;g=np.linspace(-1,1,n);X,Y=np.meshgrid(g,g);a=np.arctan2(Y,X);r=np.hypot(X,Y);b=.62*(1+.12*np.cos(4*a+.6)+.07*np.cos(3*a+1)+.03*np.cos(9*a));f,h=nz((n,n),(26,9),4),nz((n,n),(8,16),5);k=np.exp(-(f/.35)**2);Z=(.10+.07*k+.04*h)*(1-(r/b).clip(0,1)**5)+.01
    grid(X,Y,Z,lerp(c_('8f8672'),c_('d9cfb6'),(.55+.18*k+.12*h).clip(0,1)),mt('tela',lambda:colmat(.95,.35,70,.1)),r<b)
def fuego(R):
    n=10
    for i in range(n): a=i*TA/n;box('p',.17,.15,.2,(.43*math.cos(a),.43*math.sin(a),.1),NE(),(0,0,a),.02,.01,R);
    aro(0,0,.2,.42,.035,NE());aro(0,0,.08,.42,.035,NE());[box('g',.2,.07,.07,(.54*math.cos(a),.54*math.sin(a),.2),NE(),(0,0,a)) for a in np.arange(4)*PI/2+.4]
    cyl(.4,.05,mt('cen',lambda:colmat2('1a1512')),(0,0,.04),seg=32)
    for i in range(5): a=i*1.26+.3;viga(R,-.3*math.cos(a),-.3*math.sin(a),.3*math.cos(a),.3*math.sin(a),.09,.09,.1+i*.02,1)
    def br():
        k=M('bra');c=k.ramp(k.noise(k.coord(),7,4),[(.35,'7a1403'),(.55,'ff5a10'),(.7,'ffc040')]);k.base(c,.8);k.l(c,k.p.inputs['Emission Color']);k.p.inputs['Emission Strength'].default_value=.9;return k.m
    for i in range(46): a=R.uniform(0,TA);q=.33*math.sqrt(R.random());rock(i,R.uniform(.03,.075),mt('bra',br),(q*math.cos(a),q*math.sin(a),.15+R.uniform(0,.05)),3)
    def ll():
        k=M('lla');k.base('c05008',1);k.p.inputs['Emission Color'].default_value=(1,.27,.015,1);k.p.inputs['Emission Strength'].default_value=1.7;return k.m
    for i in range(9): a=i*TA/9;q=.05+.12*(i%2);cyl(.055,R.uniform(.25,.4),mt('lla',ll),(q*math.cos(a),q*math.sin(a),.34),(R.normal(0,.3),R.normal(0,.3),0),r2=.004,seg=12)
def lampc(R):
    cyl(.24,.05,NE(),(0,0,.03),seg=32);aro(0,0,.06,.24,.022,NE())
    def g():
        k=M('cy');k.base('2aa6b4',.15);k.p.inputs['Emission Color'].default_value=(.02,.55,.70,1);k.p.inputs['Emission Strength'].default_value=1.1;return k.m
    ico(.15,4,mt('cy',g),(0,0,.2));[box('b',.03,.03,.34,(.2*math.cos(a),.2*math.sin(a),.2),NE(),(0,0,a),.005) for a in np.arange(4)*PI/2];aro(0,0,.38,.17,.018,NE());[cyl(.011,.36,NE(),(0,0,.385),(0,PI/2,a),seg=8) for a in(0,PI/2)]
# ---- cristales ----
def crm(n,h1,h2,e=.35):
    def f():
        k=M(n);l=k.n('ShaderNodeLayerWeight');l.inputs[0].default_value=.4;c=k.ramp(l.outputs[1],[(0,h2),(.8,h1)]);k.base(c,.16);k.p.inputs['Coat Weight'].default_value=.35;k.l(c,k.p.inputs['Emission Color']);k.p.inputs['Emission Strength'].default_value=e;return k.m
    return mt(n,f)
ROJO=lambda:crm('rojo','4a020c','c4101f',.30);HIEL=lambda:crm('hiel','3c5a80','9dbfe0',.12)
def prisma(R,o,l,r,t,a,m):
    d=Vector((math.sin(t)*math.cos(a),math.sin(t)*math.sin(a),math.cos(t)));q=d.to_track_quat('Z','Y').to_euler();o=Vector(o);cyl(r*.8,l,m,o+d*l*.5,q,r2=r,seg=6,smooth=False);cyl(r,r*1.9,m,o+d*(l+r*.95),q,r2=.004,seg=6,smooth=False)
def racimo(R,x,y,s,m,n=9,roca=4):
    for i in range(roca): a=R.uniform(0,TA);col(rock(int(R.integers(9999)),R.uniform(.07,.13)*s,RC(int(R.integers(3))),(x+.17*s*math.cos(a),y+.17*s*math.sin(a),.01),4),R)
    for i in range(n): t=.1+1.25*i/max(1,n-1);prisma(R,(x+.05*s*math.cos(i*2.4),y+.05*s*math.sin(i*2.4),0),R.uniform(.26,.46)*s*(1.15-.35*t),R.uniform(.035,.065)*s,t,i*2.4+R.normal(0,.2),m)
def cr_gig(R):
    m=ROJO()
    for i in range(18): a=i*TA/18;q=.62+R.uniform(-.06,.16);col(rock(i+4,R.uniform(.13,.24),RC(i%3),(q*math.cos(a),q*math.sin(a),.02),5),R)
    for i in range(46): t=.05+1.32*(i/46)**.8;prisma(R,(.16*t*math.cos(i*2.4),.16*t*math.sin(i*2.4),.02),R.uniform(.75,1.15)*(1.1-.28*t),R.uniform(.07,.125)*(1.2-.4*t),t,i*2.4+R.normal(0,.12),m)
    for i in range(9): a=R.uniform(0,TA);racimo(R,1.0*math.cos(a),1.0*math.sin(a),.6,m,6,1)
def cr_med(R): racimo(R,0,0,1.7,ROJO(),16,9)
def cr_chi(R): racimo(R,0,0,1.0,ROJO(),9,4)
def cr_agu(R):
    m=ROJO();[prisma(R,(0,0,.05),l,r,t,a,m) for l,r,t,a in((.95,.13,1.15,.5),(.7,.10,1.2,2.3),(.6,.09,1.1,-1.0),(.35,.08,.5,3.9))];[col(rock(i+4,R.uniform(.08,.15),RC(i%3),(.16*math.cos(i*1.05),.16*math.sin(i*1.05),.01),4),R) for i in range(6)]
def borde_cr(m,curva=0):
    def f(R):
        P=centra(cur(2.2,PI/2))[::2] if curva else rec(-1.5,0,1.5,0);n=len(P)
        for i in range(70): p=P[int(R.integers(n))]+R.normal(0,.13,2);col(rock(int(R.integers(9999)),R.uniform(.06,.17),RC(int(R.integers(3))),(*p,.02),4),R)
        for i in range(13): p=P[int((i+.5)*n/13)]+R.normal(0,.12,2);racimo(R,*p,R.uniform(.5,1.05),m(),int(R.integers(5,9)),0)
    return f
def cr_bl(R): racimo(R,0,0,1.0,HIEL(),10,5)
def ra(R,luz):
    m=mt('raiz%d'%luz,lambda:(lambda k:(k.base(k.ramp(k.noise(k.coord(),9,6),[(.3,'5e4526'),(.7,'a8762c' if luz else '9a7a4e')]),.8),luz and(setattr(k.p.inputs['Emission Color'],'default_value',(1,.50,.08,1)),setattr(k.p.inputs['Emission Strength'],'default_value',.32)),k.m)[-1])(M('rz')))
    def rama(p,a,l,w,n):
        pts=[p];q=np.array(p,float);b=a
        for i in range(6): b+=R.normal(0,.28);q=q+np.array([math.cos(b),math.sin(b),0])*l/6;q[2]=max(.02,q[2]+R.normal(0,.02));pts.append(tuple(q))
        rope(pts,w,m)
        if n: [rama(pts[int(R.integers(2,6))],b+R.choice([-1,1])*R.uniform(.4,1),l*R.uniform(.45,.75),w*.6,n-1) for _ in range(3)]
    [rama((-.55,R.uniform(-.25,.25),.1),R.uniform(-.75,.75),R.uniform(.8,1.3),R.uniform(.04,.065),2) for _ in range(5)]
def raices(R): ra(R,0)
def raicesl(R): ra(R,1)
def hbola(R):
    m=mt('hb',lambda:(lambda k:(k.base(k.ramp(k.noise(k.coord(),14,6,.6),[(.35,'4a2418'),(.55,'7a4230'),(.72,'a8765a')]),.6),k.bump(k.noise(k.coord(),20,5),.5,.03),k.m)[2])(M('hb')))
    for x,y,r in((0,0,.34),(.42,.16,.19),(-.36,-.22,.16),(.2,-.38,.13),(-.28,.34,.10),(.56,-.16,.09)): ico(r,5,m,(x,y,r*.75),lambda v:1+.04*noise.noise(v*3),(1,1,.85))
def hset(R):
    m=mt('hs',lambda:colmat2('b9822f'));m2=mt('hs2',lambda:colmat2('d8c59a'))
    for i in range(34): x,y=R.normal(0,.24,2);r=R.uniform(.03,.085);z=.05+r*1.3;cyl(r*.25,z,m2,(x,y,z/2),seg=8);ico(r,3,m,(x,y,z),lambda v:1+.05*noise.noise(v*4),(1,1,.5))
# ---- roca ----
def worley(X,Y,pts,seed):
    from scipy.spatial import cKDTree
    d,i=cKDTree(pts).query(np.c_[X.ravel(),Y.ravel()],2);R=np.random.default_rng(seed);tx,ty=R.normal(0,.42,(2,len(pts)));h=R.uniform(-.1,.1,len(pts));v=R.uniform(-.16,.16,len(pts));j=i[:,0];pl=h[j]+tx[j]*(X.ravel()-pts[j,0])+ty[j]*(Y.ravel()-pts[j,1]);return pl.reshape(X.shape),(d[:,1]-d[:,0]).reshape(X.shape),v[j].reshape(X.shape)
def ladera(R,X,Y,U,V,alto,dens_,seed,osc=0,keep=None,tapa=0):
    """V 0 arriba .. 1 abajo: cara de roca que baja; osc oscurece hacia abajo"""
    a,b=X.min(),X.max();c,d=Y.min(),Y.max();n=int((b-a)*(d-c)*dens_)+8;pts=np.c_[R.uniform(a,b,n),R.uniform(c,d,n)];sh=X.shape;q=sh[0]/max(d-c,.01)/100;n1,n2,n3=nz(sh,14*q,seed+1),nz(sh,4*q,seed+2),nz(sh,1.1*q,seed+3);wx,wy=nz(sh,9*q,seed+4),nz(sh,9*q,seed+5);pl,e,v=worley(X+.055*wx+.02*n2,Y+.055*wy,pts,seed);g=np.exp(-(e/.03)**2)*(.55+.45*n1).clip(0,1)
    t=V.clip(0,1);Z=alto*(1-t**1.15)+pl*.55*np.sin(PI*t.clip(.04,.96))+.035*n1+.024*n2+.009*n3-.05*g*(t>.03)
    k=(.47+.8*v+.12*n1+.10*n2+.08*n3-.17*g*np.minimum(1,t*8)).clip(0,1);C=lerp(c_('2a2420'),c_('8d7d68'),k);C=C*(1-osc*np.clip(t*1.12,0,1)**.8)[...,None]
    grid(X,Y,Z,C,mt('roc',lambda:colmat(.93,.65,26,.2)),keep)
    if osc<.9 and keep is not None:
        J=np.argwhere(keep&(V>.12)&(V<.95));m=int(len(J)*(b-a)*(d-c)/X.size*9)
        for j in R.integers(len(J),size=m): p=tuple(J[j]);f=.75+.5*R.random();col(rock(int(R.integers(9999)),R.uniform(.05,.17)*f,RC(int(R.integers(3))),(X[p],Y[p],Z[p]-.02),4),R)
def desn(R):
    g=np.linspace(-2,2,900);h=np.linspace(.62,-.62,300);X,Y=np.meshgrid(g,h);w=nz(X.shape,(60,34),3)[150:151]*.07;w2=nz(X.shape,(60,26),7)[150:151]*.08;up=.42+w;lo=-.40+w2;V=(up-Y)/(up-lo);ladera(R,X,Y,X,V,.95,5,11,.35,(V>-.05)&(V<1.0));rocas_pie(R,[(x,float(np.interp(x,g,lo[0]))) for x in R.uniform(-1.95,1.95,44)])
def rocas_pie(R,P):
    for x,y in P: col(rock(int(R.integers(9999)),R.uniform(.035,.12),RC(int(R.integers(3))),(x,y+R.normal(-.01,.05),.02),4),R)
def desn_c(ext):
    def f(R):
        n=620;g=np.linspace(-.3,2.7,n);X,Y=np.meshgrid(g,g);r=np.hypot(X,Y);a=np.arctan2(Y,X);wa=.06*np.sin(5*a+1)+.04*np.sin(11*a);w2=.06*np.sin(6*a+2.2)+.04*np.sin(13*a+1);r0,r1=1.55+wa,2.38+w2;V=(r-r0)/(r1-r0) if ext else (r1-r)/(r1-r0);k=(a>-.001)&(a<PI/2+.001)&(V>-.05)&(V<1.0);ladera(R,X-1.2,Y-1.2,X,V,.95,5,17+ext,.35,k)
        q=2.38 if ext else 1.55;P=[(q*math.cos(t)-1.2,q*math.sin(t)-1.2) for t in R.uniform(.05,PI/2-.05,38)];rocas_pie(R,P)
    return f
def forma(R,k=1.):
    ph=R.uniform(0,TA,5);return lambda a:1+k*(.13*np.sin(2*a+ph[0])+.08*np.sin(3*a+ph[1])+.05*np.sin(5*a+ph[2])+.025*np.sin(9*a+ph[3])+.015*np.sin(17*a+ph[4]))
def abismo(W,H,k=1.):
    def f(R):
        n=int(min(1100,max(W,H)*230));X,Y=np.meshgrid(np.linspace(-W/2,W/2,n),np.linspace(-H/2,H/2,int(n*H/W)));fn=forma(R,k);a=np.arctan2(Y/H,X/W);r=np.hypot(X/(W/2),Y/(H/2))/(.80*fn(a));esc=min(W,H)/2;d=(1.0-r)*esc*.8  # distancia hacia adentro
        an=min(.46,esc*.34);V=d/an;ladera(R,X,Y,X,V,1.0,5.5 if esc>.8 else 14,23,1.0,(V>-.06)&(V<1.03));ne=mt('neg',lambda:(lambda m:(m.base('010101',1),setattr(m.p.inputs['Specular IOR Level'],'default_value',0),m.m)[2])(M('neg')));grid(X,Y,0*X-.05,np.zeros((*X.shape,3)),ne,V>.9)
        m=int(26*(W+H)/2)
        for t in R.uniform(0,TA,m): q=.80*float(fn(np.array(t)))*(1+R.normal(.03,.035));col(rock(int(R.integers(9999)),R.uniform(.035,.12)*min(1,.6+esc*.25),RC(int(R.integers(3))),(q*W/2*math.cos(t),q*H/2*math.sin(t),1.0),4),R)
    return f
def meseta(R):
    n=900;W=3.6;g=np.linspace(-W/2,W/2,n);X,Y=np.meshgrid(g,g);fn=forma(R,.45);r=np.hypot(X,Y)/(W/2)/(.84*fn(np.arctan2(Y,X)));V=(r-.66)/(1-.66);a,b,c=nz((n,n),40,2),nz((n,n),11,3),nz((n,n),2.5,4);cr=np.exp(-(a/.035)**2)*(b>-.6)
    k=V<.02;Z=.9+.03*a+.012*b+.004*c-.02*cr;grid(X,Y,Z,lerp(c_('3a322a'),c_('94836c'),(.52+.1*a+.1*b+.08*c-.3*cr).clip(0,1)),mt('roc',lambda:colmat(.93,.65,26,.2)),k);ladera(R,X,Y,X,V,.92,5,31,.35,(V>-.01)&(V<1.0))
    rocas_pie(R,[(1.42*float(fn(np.array(t)))*math.cos(t)*1.05,1.42*float(fn(np.array(t)))*math.sin(t)*1.05) for t in R.uniform(0,TA,60)])
def derr(R):
    for i in range(170): x=R.uniform(-1.45,1.45);e=1-abs(x)/1.6;y=R.normal(0,.24)*(.5+e);col(rock(int(R.integers(9999)),R.uniform(.06,.24)*(.55+.55*e),RC(int(R.choice((0,1,2,2)))),(x,y,.02+.42*e*math.exp(-(y/.3)**2)),5 if i%3==0 else 4),R)
def penas(R): ico(.78,6,RC(3),(0,0,.3),rockfn(31),(1.05,.78,.5));[col(rock(i+3,R.uniform(.05,.15),RC(3 if i%2 else 0),(.85*math.cos(i*.7),.62*math.sin(i*.7),.02),4),R) for i in range(9)]
A=[('mina_riel_recto_corto',2,1.4,r2),('mina_riel_curva_45',3.4,3,r_c45),('mina_riel_curva_abierta',5,3.6,r_c45g),('mina_riel_desvio_doble',6,4.6,r_desv),('mina_riel_desvio',4.6,5,r_lado),('mina_riel_cruce',3,3,r_cruz),('mina_riel_tope',2.2,1.8,r_tope),('mina_riel_enterrado',4,1.7,r_ent),('mina_riel_enterrado_curva',5.2,3.8,r_entc),('mina_riel_roto',4,1.9,r_roto),('mina_tornamesa',3.1,3.1,torna),('mina_puente_riel',4,2.2,p_riel),('mina_puente_riel_curva',5.8,4.8,p_rielc)]
B=[('mina_puente_vigas',4.6,1.3,p_vigas),('mina_puente_tablones',4,1.15,p_tablones),('mina_puente_suelto',3,1.1,p_suelto),('mina_puente_curvo',4.2,2.9,p_curvo),('mina_puente_roto',4,1.6,p_roto),('mina_pasarela',4,1.6,pas(4)),('mina_pasarela_corta',2,1.6,pas(2)),('mina_pasarela_esquina',2.6,2,pas_e90),('mina_pasarela_giro_45',2.6,2.4,pas_e45),('mina_escalera_ancha',2.6,1.4,escal(2.5,1.3,9)),('mina_escalera_corta',1.5,1.8,escal(1.2,1.5,4,0)),('mina_plataforma_grande',4.2,3.2,plat(4,3)),('mina_plataforma_mediana',3.2,2.2,plat(3,2)),('mina_plataforma_chica',2.2,2.2,plat(2,2)),('mina_plataforma_vieja',3.3,2.5,plat_vieja),('mina_anden',4,1.4,anden),('mina_andamio',1.6,2.3,andamio),('mina_baranda',3,.4,bar3),('mina_baranda_curva',3,3,barc),('mina_baranda_rota',2.8,1.1,barr)]
C=[('mina_grua_giratoria',7.6,3.3,grua_g),('mina_grua_chica',5,1.7,grua_c),('mina_malacate',3.2,2.2,malacate),('mina_pozo_con_reja',1.5,1.5,pozo_reja),('mina_vagoneta_vacia',2.3,1.2,vag('')),('mina_vagoneta_piedra',2.3,1.2,vag('m')),('mina_vagoneta_cristales',2.5,1.7,vag('c')),('mina_vagoneta_volcada',2.8,3.2,vag_v),('mina_barril_polvora',.9,.9,polv1),('mina_barriles_polvora',3.4,2.4,polv4),('mina_pila_de_tablones',2.7,1.4,pila_tab),('mina_pila_de_troncos',2.5,1.1,pila_vig),('mina_tablones_tirados',3.6,2.8,tab_tir),('mina_bloques_de_piedra',1.6,1.6,bloq9),('mina_bloques_sueltos',2.2,1.3,bloq4),('mina_caja_abierta',1.1,1.1,caja_v),('mina_caja_con_mineral',1.1,1.1,caja_m),('mina_caja_rota',2.1,1.5,caja_rota),('mina_carreton',2.4,1.6,carre),('mina_herramientas_tiradas',2,2.2,herr),('mina_banco_de_trabajo',2.2,1.1,banco_t),('mina_mesa_larga',3.7,1.2,mesa_l),('mina_lona',1.7,1.7,lona),('mina_brasero_de_hierro',1.4,1.4,fuego),('mina_lampara_azul',.7,.7,lampc)]
D=[('mina_cristal_rojo_gigante',3.4,3.4,cr_gig),('mina_cristal_rojo_mediano',2,2,cr_med),('mina_cristal_rojo_chico',1.2,1.2,cr_chi),('mina_cristal_rojo_agujas',2.6,2.4,cr_agu),('mina_borde_cristal_rojo',3.8,1.6,borde_cr(ROJO)),('mina_borde_cristal_rojo_curva',3.4,3.4,borde_cr(ROJO,1)),('mina_cristal_blanco_chico',1.2,1.2,cr_bl),('mina_raices',3.6,3.8,raices),('mina_raices_luminosas',3.6,3.8,raicesl),('mina_hongos_bola',1.6,1.3,hbola),('mina_hongos_dorados',2.2,2.2,hset),('mina_desnivel',4,1.4,desn),('mina_desnivel_curva_afuera',2.8,2.8,desn_c(1)),('mina_desnivel_curva_adentro',2.8,2.8,desn_c(0)),('mina_meseta',4.2,4.2,meseta),('mina_derrumbe',4,2.4,derr),('mina_penasco',2.1,1.7,penas)]
E_=[('mina_abismo_grande',7.6,6.8,abismo(7,6)),('mina_abismo_mediano',4.4,4.2,abismo(4,3.4)),('mina_abismo_chico',2.4,2.4,abismo(2,1.7,.8)),('mina_abismo_largo',8.6,3.4,abismo(8,3,.7))]
if __name__=='__main__':
    q=sys.argv[1];spp=int(sys.argv[2]);ppu=int(sys.argv[3]);so=set(sys.argv[4:])
    l=dict(A=A,B=B,C=C,D=D,E=E_)[q];l=[x for x in l if not so or x[0][5:] in so];hoja(l,spp,ppu,18,.5,ord(q))
