#!/usr/bin/env python3
"""Agrega de una vez las naves espaciales (3d/astros.py) y los barcos de fantasia (3d/mitos.py) con sus objetos (3d/raros.py) al Taller:
python3 raros_lista.py [carpeta de PNG]. Con --reglas solo cambia las reglas y no toca las imagenes"""
import os,sys,json,subprocess
from PIL import Image
import numpy as np
A=os.path.dirname(os.path.abspath(__file__));SOLO='--reglas' in sys.argv and not sys.argv.remove('--reglas');OUT=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else A+'/3d/out');TA=os.environ.get('TALLER') or A+'/../taller'
NAVE,OBJ=112,220
# nave|nombre|color de los motores
N='''exploradora|Nave exploradora por dentro|90,180,255
interceptor|Interceptor|255,112,70
carguero|Nave de carga por dentro|255,160,80
fragata|Fragata de guerra espacial|120,150,255
platillo|Platillo volador|90,255,160
chatarrera|Nave chatarrera|255,186,70
capsula|Cápsula de escape por dentro|110,220,255
viva|Nave viva|70,255,220'''
# barco|nombre|nombre con velas abiertas|estela|color|deja espuma en el agua|vergas [x desde el centro del casco, largo de la vela]
F='''fantasma|Barco fantasma|Barco fantasma a toda vela|niebla|110,220,175|1|.13,2.5;6.0,2.3;-5.1,1.8
huesos|Barco de huesos|Barco de huesos a toda vela|niebla|176,150,128|1|.42,2.4;-4.45,1.7
elfico|Barco élfico|Barco élfico a toda vela|magia|150,215,255|1|
hielo|Barco de hielo|Barco de hielo a toda vela|hielo|200,235,255|1|1.3,2.5;-2.0,1.9
volador|Barco volador|Barco volador con las alas abiertas|nube|235,242,250|0|
infernal|Barco infernal|Barco infernal a toda vela|fuego|255,110,30|1|.12,2.8;5.4,2.2;-4.85,1.7
arbol|Barco árbol vivo|Barco árbol vivo a toda vela|hojas|150,190,80|1|
submarino|Submarino enano||burbujas|220,245,250|1|'''
O='''astro_motor|Motor de nave|tope|1|--mueve
astro_motor_grande|Motor de nave grande|tope|1.5|--mueve
astro_canon_laser|Cañón láser de nave|tope|1.5|--mueve
astro_rampa|Rampa de abordaje|puente|.7
mito_farol|Farol fantasma|libre|2|--mueve|--luz|3|--color|90,255,170
mito_fuego_fatuo|Fuego fatuo|libre|2.5|--luz|3.2|--color|90,255,170
mito_timon_huesos|Timón de huesos|tope|1
mito_trono_huesos|Trono de huesos|tope|1|--mueve
mito_brasero|Brasero infernal|tope|1|--mueve|--luz|3.8|--color|255,120,40
mito_jaula|Jaula con cadena|tope|1|--mueve
mito_balista|Balista|tope|1|--mueve
mito_orbe|Orbe de mando|tope|1|--luz|2.4|--color|130,200,255
mito_cristal|Cristales de levitación|tope|1|--mueve|--luz|2.6|--color|90,160,255
mito_helice|Hélice de barco volador|dificil|1|--mueve
mito_periscopio|Periscopio|tope|1
mito_tempano|Témpano|tope|1'''
env={**os.environ,'TALLER':TA};LI=TA+'/extra/lista.json';CAS=json.load(open(OUT+'/cascos.json'))
def corre(*a): r=subprocess.run([sys.executable,A+'/agrega.py',*a],capture_output=True,text=True,env=env);print((r.stdout+r.stderr).strip()[-160:])
def centro(i):
    """centro de la imagen recortada, medido desde el centro del casco (x a la derecha, y hacia abajo)"""
    im=Image.open(f'{OUT}/{i}.png');b=im.getchannel('A').point(lambda v:255 if v>6 else 0).getbbox();return ((b[0]+b[2])/2-im.width/2)/NAVE-CAS[i]['dx'],((b[1]+b[3])/2-im.height/2)/NAVE
def enciende(i,col):
    """la misma nave con los motores encendidos: el fuego se pinta encima, con sitio de sobra alrededor"""
    sys.path.insert(0,A+'/3d' if os.path.isdir(A+'/3d') else OUT+'/..');from nave import resplandor,suma_luz
    im=Image.open(f'{OUT}/{i}.png').convert('RGBA');g=CAS[i];m=g.get('mot') or [];P=round((max([r for *_,r in m]+[.5])*4.6)*NAVE);T=Image.new('RGBA',(im.width+2*P,im.height+2*P));T.paste(im,(P,P));h='%02x%02x%02x'%tuple(map(int,col.split(',')))
    ex=None
    if i=='astro_platillo':
        k=(np.array(list(map(int,col.split(','))))/255.)**2.2;ex=lambda x,y:(lambda r,a:((np.exp(-((r-6.15)/.16)**2)*(.75+.25*np.cos(a*32))+.42*np.exp(-((r-6.15)/.55)**2)*(r>5.75))[...,None]*k*1.25).astype(np.float32))(np.hypot(x,y),np.arctan2(y,x))
    O_=resplandor(None,NAVE,T.width/NAVE,T.height/NAVE,[(x+g['dx'],y,r,h,5.2) for x,y,r in m],ex);suma_luz(T,O_).save(f'{OUT}/{i}_on.png');CAS[i+'_on']=dict(g)
NA=[l.split('|') for l in N.split('\n')];FA=[l.split('|') for l in F.split('\n')];BA=[]
for i,n,c in NA: BA+=[('astro_'+i,n,'astro'),('astro_'+i+'_on',n+', motores encendidos','astro')]
BA+=[('astro_velero_solar','Velero solar','astro'),('astro_velero_solar_velas','Velero solar a toda vela','astro')]
for i,n,v,*_ in FA: BA+=[('mito_'+i,n,'mito')]+([('mito_'+i+'_velas',v,'mito')] if v else [])
CN=dict(astro='Naves espaciales',mito='Barcos de fantasía')
for i,n,c in NA: enciende('astro_'+i,c)
if not SOLO:
    for i,n,c in BA: corre(f'{OUT}/{i}.png',i,'--nombre',n,'--cat',c,'--catnombre',CN[c],'--ppu',str(NAVE),'--paso','casco','--altura','.15','--sin-realce')
    for l in O.split('\n'): i,n,paso,z,*x=l.split('|');corre(f'{OUT}/{i}.png',i,'--nombre',n,'--cat',i.split('_')[0],'--catnombre',CN[i.split('_')[0]],'--ppu',str(OBJ),'--paso',paso,'--altura',z,'--sin-realce',*x)
J=json.load(open(LI,encoding='utf8'));ID={p['id']:p for p in J['piezas']};q3=lambda v:round(v,3)
for i,_,c in BA:
    p=ID[i];g=CAS[i];dx,dy=centro(i);r=lambda P:[[round(x-dx,2),round(-y-dy,2)] for x,y in P];p['borde'],p['piso']=[r(q) for q in g['borde']],r(g['piso'])
def abre(a,b,palos):
    (dx,dy),(ex,ey)=centro(a),centro(b);ID[a]['velas']=dict(n=b,ox=q3(ex-dx),oy=q3(ey-dy),palos=[[round(x-dx,2),l] for x,l in palos])
for i,_,c in NA:
    i='astro_'+i;abre(i,i+'_on',[]);m=[[-4.2,0,1.3],[-3.,3.3,1.],[-3.,-3.3,1.]] if i=='astro_platillo' else CAS[i]['mot']
    for k in(i,i+'_on'): dx,dy=centro(k);ID[k]['estela']=dict(t='motor',c=c,m=[[round(x-dx,2),round(-y-dy,2),round(r,2)] for x,y,r in m])
abre('astro_velero_solar','astro_velero_solar_velas',[])
for k in('astro_velero_solar','astro_velero_solar_velas'): ID[k]['estela']=dict(t='magia',c='255,214,120')
for i,_,v,t,c,ag,pa in FA:
    i='mito_'+i;v and abre(i,i+'_velas',[list(map(float,q.split(','))) for q in pa.split(';') if q])
    for k in(i,i+'_velas') if v else (i,): ID[k]['estela']={'t':t,'c':c,**({'agua':1} if ag=='1' else {})}
orden={k:n for n,k in enumerate([b[0] for b in BA]+[l.split('|')[0] for l in O.split('\n')])}
I=[k for k,p in enumerate(J['piezas']) if p['id'] in orden];Q=sorted((J['piezas'][k] for k in I),key=lambda p:orden[p['id']])
for k,q in zip(I,Q): J['piezas'][k]=q
open(LI,'w',encoding='utf8').write('{"categorias":'+json.dumps(J['categorias'],ensure_ascii=False)+',\n"piezas":[\n'+',\n'.join(json.dumps(p,ensure_ascii=False) for p in J['piezas'])+'\n]}\n')
