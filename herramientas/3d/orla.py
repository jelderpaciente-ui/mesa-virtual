# Orilla de pasto para los caminos: matas que caen hacia la tierra. Se repite cada 4 casillas
import numpy as np,math
try: import cairocffi as cairo
except ImportError: import cairo
from PIL import Image,ImageFilter
P=170;L=4;H=.76;S=2;w,h=L*P*S,round(H*P*S);R=np.random.default_rng(5)
def capa(n,lo,hi,lum,seed,sombra=0):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h);g=cairo.Context(s);g.scale(P*S,P*S);g.set_line_cap(cairo.LINE_CAP_ROUND);r=np.random.default_rng(seed)
    for i in range(n):
        x=r.uniform(0,L);bulto=.5+.5*math.sin(x*math.pi*2*3/L+1)*math.sin(x*math.pi*2*7/L);y=H*.5+r.normal(-.04,.085)+(bulto-.5)*.22;l=r.uniform(lo,hi);a=r.normal(math.pi/2,.95) if r.random()<.72 else r.uniform(0,6.28);b=a+r.normal(0,.7);c=np.array([.27,.36,.12])*r.uniform(*lum)*np.array([r.uniform(.85,1.25),1,r.uniform(.7,1.2)])
        for d in(-L,0,L):
            X=x+d
            if X<-.4 or X>L+.4: continue
            for k in range(1):
                g.set_source_rgba(*((.02,.03,.01,.5) if sombra else (*c.clip(0,1),1)));g.set_line_width(.016 if sombra else r.uniform(.009,.016));o=.018 if sombra else 0
                g.move_to(X+o,y+o);g.curve_to(X+o+math.cos(a)*l*.5,y+o+math.sin(a)*l*.5,X+o+math.cos(a)*l*.7,y+o+math.sin(a)*l*.7,X+o+math.cos(b)*l,y+o+math.sin(b)*l);g.stroke()
    s.flush();a=np.frombuffer(bytes(s.get_data()),np.uint8).reshape(h,s.get_stride()//4,4)[:,:w];return Image.fromarray(np.dstack([a[...,2],a[...,1],a[...,0],a[...,3]]),'RGBA')
C=capa(500,.07,.15,(1,1),1,1).filter(ImageFilter.GaussianBlur(3))
for n,lo,hi,lu,sd in((700,.07,.15,(.72,1.0),1),(1000,.06,.15,(.95,1.35),2),(700,.06,.13,(1.3,1.85),3)): # premultiplicado a mano
    C.alpha_composite(capa(n,lo,hi,lu,sd))
C.resize((L*P,round(H*P)),Image.LANCZOS).save('out/t_orla.png')
