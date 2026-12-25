# Alfombras largas: un dibujo que se repite y una punta con flecos. Tejido, polvo y ondas para que no se vea plana
import numpy as np,math
try: import cairocffi as cairo
except ImportError: import cairo
from PIL import Image
P=170;W=1.6;L=1.2;CAP=.62;FL=.13
C={'roja':('6e1216','4a0a0e','b98f45','d9bf83'),'azul':('1c3a66','10233f','b79048','dcc68f'),'verde':('1f4a33','122d1f','b3904a','d8c592'),'morada':('4a2458','2c1436','b99350','dcc79a'),'negra':('26242a','141317','94908c','c9c4bb'),'arena':('a47c4c','6d3a24','4a2a1c','e2cfa4')}
rgb=lambda h:tuple(int(h[i:i+2],16)/255 for i in(0,2,4))
def ruido(w,h,sx,sy,seed): # repetible en los dos sentidos
    r=np.random.default_rng(seed).normal(size=(h,w));fx=np.fft.fftfreq(w);fy=np.fft.fftfreq(h);k=np.exp(-2*math.pi**2*((fx*sx)**2+(fy[:,None]*sy)**2));n=np.fft.ifft2(np.fft.fft2(r)*k).real;return n/n.std()
def dibuja(c,lar):
    """alfombra completa de largo CAP+3L+CAP"""
    fo,os,o1,o2=map(rgb,C[c]);w,h=round(lar*P),round(W*P);s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h);g=cairo.Context(s);g.scale(P,P);y0,y1=.03,W-.03;x0,x1=FL,lar-FL
    R=np.random.default_rng(7);g.set_line_cap(cairo.LINE_CAP_ROUND)
    for X,d in((x0,-1),(x1,1)):
        for i in range(64):
            y=y0+.015+(y1-y0-.03)*i/63;t=R.uniform(.7,1);kk=R.uniform(.62,.95);col=[q*kk for q in o2];g.set_source_rgb(*col);g.set_line_width(.013);g.move_to(X,y);g.curve_to(X+d*FL*.4,y,X+d*FL*.6*t,y+R.normal(0,.01),X+d*FL*.95*t,y+R.normal(0,.016));g.stroke()
    def marco(m,col): g.set_source_rgb(*col);g.rectangle(x0+m,y0+m,x1-x0-2*m,y1-y0-2*m);g.fill()
    marco(0,os);marco(.035,o1);marco(.055,os);marco(.075,fo);marco(.225,os);marco(.245,o1);marco(.265,os);marco(.28,fo)
    def flor(x,y,r,a,b,n=8):
        for i in range(n): t=i*2*math.pi/n;g.set_source_rgb(*(a if i%2==0 else b));g.save();g.translate(x,y);g.rotate(t);g.scale(1,.42);g.arc(r*.58,0,r*.42,0,7);g.restore();g.fill()
        g.set_source_rgb(*a);g.arc(x,y,r*.2,0,7);g.fill()
    def rombo(x,y,a,b,col): g.set_source_rgb(*col);g.move_to(x-a,y);g.line_to(x,y-b);g.line_to(x+a,y);g.line_to(x,y+b);g.close_path();g.fill()
    # cenefa: cuadra con el dibujo que se repite (L/8)
    p=L/8;n=round((x1-x0)/p)
    for i in range(-2,n+3):
        x=CAP+(i-round(CAP/p))*p+p/2
        for y in(y0+.15,y1-.15):
            if x0+.12<x<x1-.12: (flor(x,y,.052,o2,o1,6) if i%2 else rombo(x,y,.034,.05,o1))
    m=int((y1-y0-.3)/p)
    for i in range(m+1):
        y=W/2+(i-m/2)*p
        for x in(x0+.15,x1-.15): (flor(x,y,.052,o2,o1,6) if i%2 else rombo(x,y,.05,.034,o1))
    # centro
    for i in range(round((lar-2*CAP)/L)):
        x=CAP+(i+.5)*L;y=W/2
        for a,b,col in((.44,.40,o1),(.415,.375,os),(.36,.325,o1),(.34,.305,fo),(.23,.205,o2),(.215,.19,os)): rombo(x,y,a,b,col)
        flor(x,y,.16,o2,o1,12)
        for sx in(-1,1):
            for sy in(-1,1):
                g.set_source_rgb(*o1);g.set_line_width(.014);cx,cy=x+sx*.44,y+sy*.30
                for q in(0,1): g.save();g.translate(cx,cy);g.scale(sx*(1 if q else -1),sy);g.move_to(0,0);g.curve_to(.04,-.10,.15,-.09,.13,.01);g.curve_to(.12,.05,.06,.05,.07,0);g.restore();g.stroke()
                flor(cx,cy+sy*.02,.045,o2,o1,6)
    for i in range(round((lar-2*CAP)/L)+1): flor(CAP+i*L,W/2,.075,o2,o1,8);rombo(CAP+i*L,W/2-.19,.03,.045,o1);rombo(CAP+i*L,W/2+.19,.03,.045,o1)
    s.flush();a=np.frombuffer(bytes(s.get_data()),np.uint8).reshape(h,s.get_stride()//4,4)[:,:w].astype(np.float32)/255;al=a[...,3:];return np.concatenate([np.where(al>0,a[...,2::-1]/np.maximum(al,1e-3),0),al],-1)
def teje(a,x0,sem):
    h,w=a.shape[:2];T=round(L*P);tl=lambda n:np.take(n,(np.arange(w)-x0)%T,1);y,x=np.mgrid[0:h,0:w]
    x=(x-x0)%T;f=T/round(T/3.4);hi=.5+.5*np.cos(2*math.pi*x/f)*np.cos(2*math.pi*y/3.4);v=.80+.22*hi+tl(ruido(T,h,1.2,.5,sem))*.055+tl(ruido(T,h,9,3,sem+1))*.03
    o=tl(ruido(T,h,34,55,sem+2));gx=np.gradient(o,axis=1)*9+np.gradient(o,axis=0)*9;v=v*(1-.55*gx.clip(-.22,.22))*(1+.03*o)
    d=np.minimum(y,h-1-y)/P;v=v*(.72+.28*np.clip((d-.03)/.10,0,1))
    polvo=np.clip(tl(ruido(T,h,16,16,sem+3))*.05+.04,0,.13)[...,None];c=(a[...,:3]*v[...,None]).clip(0,1);c=c*(1-polvo)+np.array([.42,.37,.30])*polvo;return np.concatenate([c,a[...,3:]],-1)
for k in C:
    a=teje(dibuja(k,2*CAP+3*L),round(CAP*P),3);c,t=round(CAP*P),round(L*P);sv=lambda q,n:Image.fromarray((q.clip(0,1)*255+.5).astype(np.uint8)).save(f'out/{n}.png');sv(a[:,:c],'t_alf_%s_p'%k);sv(a[:,c+t:c+2*t],'t_alf_%s'%k);sv(a,'x_alf_%s'%k)
