# Objetos sueltos para naves espaciales y barcos de fantasia: python3 raros.py SPP PPU [nombres]
from mitos import *
import mitos as M_,cosas_mar as CM
def motor_s(r,L):
    def f(R):
        x=L*.5;box('ba',L*.9,r*1.5,.12,(-.02,0,.06),MET('2a2d31',.45),(0,0,0),.03);motor(x-L*.25,0,r*1.02,r,L*.75);ext(esp([(x-L*.30,0),(x-L*.30,r*1.0),(x-.10,r*.80),(x,r*.45),(x,0)]),.1,r*1.45,MET('4d5258',.42),.05);[ico(.024*r/.6,2,MET('8a8f93'),(x-.06-L*.24*q*0-(.02),s*r*.55*0+s*r*(.2+.2*q),r*1.45)) for q in range(2) for s in(-1,1)];tripas(R,rect(x-L*.27,-r*.62,x-.12,r*.62),r*1.45,14,alto=.12);[tubo([(x-L*.32,s*r*.35,r*1.72),(x-L*.55,s*r*.35,r*1.98),(x-L*.62,s*r*.75,r*1.80)],.035,MET('8a5a34',.35)) for s in(-1,1)]
    return f
def canon_l(R):
    cyl(.95,.14,MET('24272b',.45),(0,0,.07),seg=64);[ico(.03,2,MET('6a6f73'),(.86*math.cos(a),.86*math.sin(a),.15)) for a in np.arange(16)*TA/16];cyl(.78,.16,MET('4a4f55',.38),(0,0,.20),r2=.70,seg=64)
    h=esp([(-1.0,0),(-1.0,.42),(-.62,.62),(.10,.58),(.62,.34),(.62,0)]);ext(h,.28,.74,MET('59616a',.4),.05);ext(rect(-.55,-.20,.10,.20),.74,.84,MET('54200f',.5),.03);tripas(R,rect(-.95,-.34,-.60,.34),.74,9,alto=.10)
    for s in(-1,1):
        cyl(.13,1.1,MET('2b2e33',.3),(1.0,s*.22,.52),(0,PI/2,0),seg=28);cyl(.085,1.5,MET('3b3f45',.28),(1.9,s*.22,.52),(0,PI/2,0),r2=.07,seg=26);[cyl(.115,.07,MET('8a8f93',.3),(x,s*.22,.52),(0,PI/2,0),seg=26) for x in(1.15,1.35,1.55,2.55)];cyl(.05,.04,FUE('ff5030',1.4),(2.655,s*.22,.52),(0,PI/2,0),seg=18);tubo([(-.35,s*.5,.70),(.3,s*.44,.72),(.62,s*.26,.66)],.03,MET('8a5a34',.35))
    ico(.10,4,VID('1f5a5a',.9),(.30,0,.80),None,(1.4,1,.5))
def rampa(R):
    m=piso_tex('ramP',5,3,170,17,[(rect(-2,-1,2,1),'placa')],.4);ext(rect(-1.7,-.62,1.7,.62),.42,.47,m,.012)
    for s in(-1,1): ext(rect(-1.75,min(s*.60,s*.72),1.75,max(s*.60,s*.72)),.38,.54,MET('c0891e',.5),.02);[box('ne',.17,.125,.006,(x,s*.66,.543),MET('1a1a1a',.6),(0,0,0),.002) for x in np.arange(-1.55,1.7,.36)];[ico(.032,3,LUZ('9fe0ff',2.),(x,s*.56,.485),None,(1,1,.5)) for x in np.linspace(-1.5,1.5,7)]
    [box('li',.05,1.16,.025,(x,0,.485),MET('8a8f93',.4),(0,0,0),.006) for x in np.arange(-1.5,1.6,.25)];[cyl(.055,1.36,MET('565b60',.3),(s*1.72,0,.45),(PI/2,0,0),seg=22) for s in(-1,1)]
def farol_f(R):
    lat=lat_f;box('ba',.34,.34,.06,(0,0,.03),lat(),(0,0,.4),.02);far_f(0,0,.05,1.35);aro(0,0,.80,.10,.018,lat(),(PI/2,0,.4))
def fatuo(R): llama_f(0,0,.15,.42,'14e07c','7dffc0')
def timon_h(R):
    for i in range(8): a=i*PI/4;c,s=math.cos(a),math.sin(a);hueso_l([(.10*c,.10*s,.5),(.42*c,.42*s,.52),(.80*c,.80*s,.5)],.042)
    t=np.linspace(0,TA,120);soga([(.52*math.cos(a),.52*math.sin(a),.53+.012*math.sin(a*24)) for a in t],.062,HUESO(),lados=14,suave=0);[soga([(.52*math.cos(a)+.075*math.cos(a)*math.cos(q),.52*math.sin(a)+.075*math.sin(a)*math.cos(q),.53+.075*math.sin(q)) for q in np.linspace(0,TA,12)],.012,CABO(),lados=6) for a in np.arange(8)*PI/4+.39];ico(1,5,HUESO(),(0,0,.60),lambda v:1+.05*noise.noise(v*3),(.17,.14,.13));[ico(.036,3,NEG(),(.10,q*.055,.70)) for q in(-1,1)];ico(.018,3,NEG(),(.155,0,.665));[cyl(.015,.05,HUESO(),(.17,q*.022,.60),(0,PI/2,0),seg=6) for q in(-1.5,-.5,.5,1.5)]
def trono(R):
    box('as',.95,.95,.12,(.05,0,.42),MB(1,1,1),(0,0,0),.03);T=grid(*(lambda u,v:(u*.40+.08,v*.40,.52+.05*(1-u**2)*(1-v**2)+.006*nz(u.shape,(6,6),4)))(*np.meshgrid(np.linspace(-1,1,70),np.linspace(-1,1,70))),lerp(c_('3a0d10'),c_('7a2420'),(.5+.2*nz((70,70),(8,8),3)).clip(0,1)),TELA(.3))
    for s in(-1,1): hueso_l([(-.42,s*.50,.72),(.1,s*.54,.78),(.55,s*.50,.74)],.062);[hueso_l([(x,s*.50,.1),(x,s*.52,.70)],.05) for x in(-.35,.48)];craneo_h(.62,s*.50,.78,.62,0)
    for i in range(9): a=(i-4)/4;l=.62-.22*a*a;soga([(-.42,a*.42,.6),(-.62,a*.60,1.0),(-.62-l*.55,a*.80,1.25),(-.62-l,a*.92,1.15)],.055,HUESO(),lados=12);cyl(.05,.2,HUESO(),(-.62-l-.08,a*.945,1.12),(0,-PI/2-.3,a*.3),r2=.005,seg=10)
    craneo_h(-.52,0,1.12,1.15,0);[hueso_l([(-.44,q*.22,.55),(-.44,q*.24,.95)],.045) for q in(-1,0,1)]
def craneo_h(x,y,z,s,g):
    def f(): ico(1,5,HUESO(),(0,0,0),lambda v:1+.05*noise.noise(v*3),(.17,.135,.12));ico(1,4,HUESO(),(.13,0,-.03),None,(.09,.085,.07));[ico(1,3,NEG(),(.115,q*.055,.055),None,(.040,.034,.03)) for q in(-1,1)];ico(.018,3,NEG(),(.185,0,.015))
    e=grupo_r(f,(x,y,z),(0,0,g));e.scale=(s,)*3
def brasero_i(R): brasero(0,0,.12,.42);[cyl(.045,.42,HNEGRO(),(.40*math.cos(a),.40*math.sin(a),.12),(math.sin(a)*-.9,math.cos(a)*.9,0),r2=.006,seg=8) for a in np.arange(6)*TA/6]
def balista(R):
    [box('p',.16,1.25,.14,(x,0,.09),MB(1,0,1),(0,0,0),.02) for x in(-.75,.45)];box('p',1.7,.18,.12,(-.15,0,.16),MB(2,0,1),(0,0,0),.02);[box('p',.75,.09,.09,(.45-.25,s*.30,.26),MB(4,0,1),(0,0,-s*.62),.015) for s in(-1,1)]
    box('eje',2.5,.24,.17,(-.05,0,.48),MB(3,0,1),(0,0,0),.03);box('can',2.4,.07,.02,(-.05,0,.575),NEG(),(0,0,0),.004);box('cab',.34,.92,.24,(.78,0,.48),MB(2,0,1),(0,0,0),.03);[box('h',.06,.96,.26,(.78+q*.13,0,.48),IRO(),(0,0,0),.008) for q in(-1,1)]
    for s in(-1,1): cyl(.11,.40,CABO(),(.78,s*.36,.52),seg=22);[aro(.78,s*.36,.38+.045*i,.112,.022,CABO()) for i in range(8)];soga([(.78,s*.36,.60),(.70,s*.85,.60),(.45,s*1.28,.60)],.055,MB(4,0,2),lados=12);ico(.07,3,IRO(),(.45,s*1.28,.60));soga([(.45,s*1.28,.62),(-.72,s*.03,.62)],.016,CABO(),lados=8)
    cyl(.028,2.35,MB(6,0,2),(.45,0,.63),(0,PI/2,0),seg=14);ext(pul2((1.60,0),(1.55,.10),(1.95,0),(1.55,-.10)),.60,.66,IRO(),.01);[ext(affinity.translate(pul2((0,0),(-.22,s*.10),(-.34,s*.10),(-.26,0)),-.42,0),.62,.635,mt('plum',lambda:colmat2('b8b0a0')),.002) for s in(-1,1)];cyl(.10,.62,MB(1,0,0),(-1.12,0,.48),(PI/2,0,0),seg=20);[cyl(.018,.5,IRO(),(-1.12,s*.34,.48),(0,a,0),seg=8) for s in(-1,1) for a in(.5,.5+PI/2)]
def orbe(R):
    P_=[.62,.62,.52,.44,.44];[cyl(.55-.09*i,.08,(MB(1,0,0),ORO(),MB(2,0,1),ORO())[i],(0,0,.04+.08*i),seg=44) for i in range(4)];g_=np.linspace(-.31,.31,180);X,Y=np.meshgrid(g_,g_);q=np.hypot(X,Y);wn=nz(X.shape,(9,9),8)*7;ii,jj=np.mgrid[0:180,0:180];nb=nz(X.shape,(15,15),5)*.6+nz(X.shape,(6,6),6)*.4;nb=nb[(ii+wn).clip(0,179).astype(int),(jj+wn.T).clip(0,179).astype(int)];grid(X,Y,.62+np.sqrt((.31**2-q**2).clip(0)),lerp(c_('081c4c'),c_('8fd0f4'),(.46+.30*nb-.25*(q/.31)**4).clip(0,1)),mt('orb',lambda:(lambda m:(m.base(m.n('ShaderNodeVertexColor',layer_name='col').outputs[0],.05),m.l(m.n('ShaderNodeVertexColor',layer_name='col').outputs[0],m.p.inputs['Emission Color']),setattr(m.p.inputs['Emission Strength'],'default_value',.22),m.m)[3])(M('orb'))),q<.309)
    for i in range(4): a=i*PI/2+PI/4;c,s=math.cos(a),math.sin(a);soga([(.50*c,.50*s,.10),(.56*c,.56*s,.40),(.42*c,.42*s,.70),(.22*c,.22*s,.86)],.035,ORO(),lados=10);ico(.045,3,ORO(),(.21*c,.21*s,.88))
    aro(0,0,.62,.40,.018,ORO(),(.18,.10,0))
def cristales(R):
    q=np.random.default_rng(3);sector(.30,.62,0,TA,0,.14,LATON());[ico(.025,2,LATON(),(.46*math.cos(a),.46*math.sin(a),.15)) for a in np.arange(12)*TA/12];cr=CRV()
    for i in range(11): a=i*2.4;k=math.sqrt(i/11);cristal(.30*k*math.cos(a),.30*k*math.sin(a),.05,q.uniform(.45,.75)*(1.35-.5*k),.115-.03*k,a,.12+.75*k,0,cr)
def helice_s(R):
    cyl(.95,.06,MB(1,0,0),(0,0,.03),seg=60) if 0 else None;aro(0,0,.25,1.02,.045,LATON());[box('sp',2.0,.05,.04,(0,0,.18),IRO(),(0,0,a),.01) for a in(0,PI/2)]
    for i in range(5): # palas de madera torcidas, con canto de laton
        a=i*TA/5+.3;u,v=np.meshgrid(np.linspace(0,1,60),np.linspace(-1,1,24));w=.075+.13*np.sin((u*.80+.08)*PI);X=.14+.80*u;Y=v*w+.10*np.sin(u*2.2);Zz=.30+v*w*(.75-.45*u);C=lerp(c_('4a2c16'),c_('b07c48'),(.5+.16*np.sin(v*w*95+3*nz(u.shape,(5,16),i+3))+.12*nz(u.shape,(3,22),i)).clip(0,1));C=np.where((u>.93)[...,None],c_('a07a34'),C);c,q=math.cos(a),math.sin(a);o=grid(X*c-Y*q,X*q+Y*c,Zz,C,mt('pala',lambda:colmat(.42,.2,30,.5)));m=o.modifiers.new('s','SOLIDIFY');m.thickness=.03
    cyl(.20,.26,LATON(),(0,0,.34),r2=.13,seg=36);ico(.13,4,LATON(),(0,0,.47),None,(1,1,.7));[ico(.022,2,IRO(),(.17*math.cos(a),.17*math.sin(a),.44)) for a in np.arange(6)*PI/3]
def perisc(R):
    cyl(.40,.10,LATON(),(0,0,.05),seg=44);[ico(.026,2,IRO(),(.33*math.cos(a),.33*math.sin(a),.11)) for a in np.arange(10)*TA/10];cyl(.15,.9,LATON(),(0,0,.5),seg=34);aro(0,0,.55,.165,.03,LATON());box('ca',.40,.26,.22,(.10,0,1.0),LATON(),(0,0,0),.05);[cyl(.055,.12,NEG(),(-.14,q*.07,1.0),(0,PI/2,0),seg=18) for q in(-1,1)];[cyl(.032,.42,MB(1,0,0),(0,s*.34,.80),(PI/2,0,0),seg=16) for s in(-1,1)];[ico(.045,3,LATON(),(0,s*.56,.80)) for s in(-1,1)];cyl(.09,.02,VID('2a8a8a',.95),(.305,0,1.0),(0,PI/2,0),seg=24);aro(.10,0,1.115,.07,.012,LATON())
def tempano(R):
    q=np.random.default_rng(9);an=np.arange(16)*TA/16;r=1.25+q.uniform(-.28,.28,16);C=Polygon(np.c_[r*np.cos(an)*1.15,r*np.sin(an)*.9]).buffer(0);ext(C,-.1,.10,HIELO(1),.1);W,H=4,3.4;ext(C.buffer(-.13,join_style=2),.08,.22,piso_tex('temP',W,H,170,5,[(C,'hielo')],.2),.04)
    for x,y,n,s in((-.45,.25,9,1.),(.55,-.25,7,.75),(.15,.55,4,.5)): [cristal(x+.30*s*math.sqrt(i/n)*math.cos(i*2.4),y+.30*s*math.sqrt(i/n)*math.sin(i*2.4),.15,q.uniform(.6,1.0)*s,q.uniform(.15,.24)*s,i*2.4,.10+.45*math.sqrt(i/n),i%2) for i in range(n)]
def jaula(R):
    cyl(.52,.07,MB(1,2,1),(0,0,.05),seg=40);[box('tb',1.0,.14,.03,(0,y,.10),MB(int(y*9)%7,0,1),(0,0,0),.008) for y in np.arange(-.36,.40,.15) if 0];aro(0,0,.10,.52,.035,HNEGRO());aro(0,0,.85,.52,.028,HNEGRO());[cyl(.018,.8,HNEGRO(),(.52*math.cos(a),.52*math.sin(a),.48),seg=10) for a in np.arange(12)*TA/12];[soga([(.52*math.cos(a),.52*math.sin(a),.85),(.40*math.cos(a),.40*math.sin(a),1.12),(.06*math.cos(a),.06*math.sin(a),1.28)],.022,HNEGRO(),lados=8) for a in np.arange(6)*TA/6];aro(0,0,1.32,.09,.022,HNEGRO());hueso_l([(-.25,.1,.12),(.05,.22,.13)],.03);craneo_h(.12,-.16,.18,1.,.6);cadena([(.05,0,1.32),(.35,.10,1.33),(.62,.32,1.0),(.80,.30,.1)],.042)
LS=[('astro_motor',2.6,2.0,motor_s(.62,1.9)),('astro_motor_grande',3.8,3.0,motor_s(1.0,2.9)),('astro_canon_laser',5.8,2.4,canon_l),('astro_rampa',4.0,1.9,rampa),('mito_farol',1.1,1.1,farol_f),('mito_fuego_fatuo',1.4,1.4,fatuo),('mito_timon_huesos',2.1,2.1,timon_h),('mito_trono_huesos',3.4,2.4,trono),('mito_brasero',1.6,1.6,brasero_i),('mito_jaula',2.2,1.5,jaula),('mito_balista',4.0,3.0,balista),('mito_orbe',1.4,1.4,orbe),('mito_cristal',1.7,1.7,cristales),('mito_helice',2.4,2.4,helice_s),('mito_periscopio',1.4,1.5,perisc),('mito_tempano',4.0,3.4,tempano)]
if __name__=='__main__':
    spp,ppu=int(sys.argv[1]),float(sys.argv[2]);so=set(sys.argv[3:]);l=[x for x in LS if not so or x[0].split('_',1)[1] in so]
    for x in l: hoja([x],spp,ppu,60,.4,sum(map(ord,x[0])))
