# Espuma: tira que se repite cada 4 casillas y estela detras de un barco. Blanco translucido, para ir sobre el agua
import numpy as np;from PIL import Image
G=170
def rui(w,h,sx,sy,seed): r=np.random.default_rng(seed).normal(size=(h,w));f=np.exp(-2*np.pi**2*((np.fft.fftfreq(w)*sx)**2+(np.fft.fftfreq(h)[:,None]*sy)**2));n=np.fft.ifft2(np.fft.fft2(r)*f).real;return n/n.std()
def encaje(w,h,k=1.):
    a,b,c,d=rui(w,h,30*k,20*k,1),rui(w,h,12*k,9*k,2),rui(w,h,4.5,3.5,3),rui(w,h,1.6,1.4,4);v=(.42+.20*a+.20*b+.13*c).clip(0,1);v=v*v*(3-2*v);hu=1-.75*np.exp(-((b+.4*c)/.42)**2)*(a<.5);return (v*hu).clip(0,1)*1.15,(c+.8*d)*.9
def guarda(al,n,seed=9):
    h,w=al.shape;t=(.90+.05*rui(w,h,3,3,seed)).clip(0,1);Image.fromarray((np.dstack([t*.965,t*.995,t*1.,al.clip(0,1)*.92])*255).clip(0,255).astype(np.uint8)).save(f'out/{n}.png')
w,h=4*G,round(1.1*G);v,c=encaje(w,h);y=(np.arange(h)[:,None]/h-.5)*2;bo=rui(w,h,40,60,5)*.12;d=np.abs(y+bo*.6);env=(1-d.clip(0,1)**1.6);nuc=np.exp(-((y+bo)/.30)**2);guarda(env*(v*.72+.03)+nuc*(.34+.13*c+.45*v)*env,'t_espu')
W,H=7,4.6;w,h=round(W*G),round(H*G);v,c=encaje(w,h,1.25);X,Y=np.meshgrid(np.linspace(0,W,w),np.linspace(-H/2,H/2,h));lat=.55+X*.26;wob=.10*rui(w,h,50,50,6);dv=np.abs(np.abs(Y)-lat+wob)/(.16+.05*X);fade=(1-X/W).clip(0,1);V=np.exp(-dv**2)*(.18+.85*v+.12*c)*fade**.8;C=np.exp(-(Y/(.45+.05*X))**2)*(.10+.8*v+.14*c)*fade**1.5*np.exp(-X*.18);b=np.minimum(X/.15,1)*np.minimum((W-X)/.8,1);guarda((V+C)*b,'barco_estela')
