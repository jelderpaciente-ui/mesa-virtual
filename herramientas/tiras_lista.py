#!/usr/bin/env python3
"""Arma taller/tiras/ (lo que se dibuja siguiendo una linea) con los PNG de 3d/tiras.py y 3d/alfombras.py.
   uso: python3 tiras_lista.py [carpeta de PNG]     (TALLER=carpeta del taller, si no ../taller)
   Para agregar una: dibuja su tramo (se repite de izquierda a derecha), agrega su linea abajo y vuelve a correrlo."""
import sys,os,json,glob,numpy as np
from PIL import Image
A=os.path.dirname(os.path.abspath(__file__));O=sys.argv[1] if len(sys.argv)>1 else A+'/3d/out';TA=os.environ.get('TALLER') or A+'/../taller';D=TA+'/tiras';os.makedirs(D,exist_ok=True);G=170
ab=lambda n:Image.open(f'{O}/{n}.png').convert('RGBA')
IM={}
def pon(n,im,w,h): im.save(f'{D}/{n}.webp',quality=88,method=6,alpha_quality=95);IM[n]=[im.width,im.height,round(w,4),round(h,4)];return n
def tramo(n,recorta=None): # recorta: alto que se queda, en casillas
    im=ab('t_'+n)
    if recorta: k=round((im.height-recorta*G)/2);im=im.crop((0,k,im.width,im.height-k))
    return pon(n,im,im.width/G,im.height/G)
def cose(n,L): # une el final con el principio
    a=np.asarray(ab('t_'+n)).astype(np.float32);l=round(L*G);x=a.shape[1]-l;a[...,:3]*=a[...,3:]/255;t=a[:,:l].copy();f=np.linspace(0,1,x)[None,:,None];f=f*f*(3-2*f);t[:,:x]=a[:,:x]*f+a[:,l:l+x]*(1-f);al=t[...,3:];t[...,:3]=np.where(al>0,t[...,:3]*255/np.maximum(al,1),0);im=Image.fromarray((t.clip(0,255)+.5).astype(np.uint8));return pon(n,im,L,im.height/G)
def suelto(n): # varias versiones de una pieza en una fila
    k=0
    L=[]
    while os.path.exists(f'{O}/s_{n}{k}.png'): L.append(ab(f's_{n}{k}'));k+=1
    w,h=L[0].size;C=Image.new('RGBA',(w*k,h));[C.paste(q,(i*w,0)) for i,q in enumerate(L)];pon('s_'+n,C,w*k/G,h/G);return {'i':'s_'+n,'n':k}
dob=lambda i,**k:{'t':'dobla','i':i,**k}
cada=lambda n,paso,**k:{'t':'cada',**suelto(n),'cada':paso,**k}
T=[]
def tira(id,nombre,g,paso,an,capas,modo='prop',R=1,z=0,**k): T.append(dict(id=id,nombre=nombre,g=g,paso=paso,an=an,capas=capas,modo=modo,R=R,z=z,**k))
# --- vias
tira('rieles','Vía de tren','via','libre',1.4,[cada('dur',.4,giro=2,so=.05),dob(tramo('riel'),co=.3)],R=2,cruza=1,Rm=1.25)
tira('rieles_viejos','Vía oxidada','via','libre',1.4,[cada('durv',.43,giro=7,corre=.05,so=.05),dob(tramo('rielv'),co=.3)],R=2,cruza=1,Rm=1.25)
tira('via_elevada','Puente con vía','via','puente',2.2,[dob(tramo('caba')),cada('dur',.4,giro=1),dob('riel',co=.3)],R=2.4,so=.16,Rm=1.5)
# --- alfombras
for c,n in(('roja','roja'),('azul','azul'),('verde','verde'),('morada','morada'),('negra','negra'),('arena','del desierto')):
    a=pon('alf_'+c,ab('t_alf_'+c),1.2,1.6);p=pon('alf_'+c+'_p',ab(f't_alf_{c}_p'),.62,1.6);tira('alfombra_'+c,'Alfombra '+n,'alf','libre',1.6,[dob(a,p=p,ent=1)],R=1.1,so=.035,une=1)
# --- escaleras
tira('escalera_madera','Escalera de madera','esc','libre',1.5,[dob(tramo('escm'))],'ancho',1.5,so=.09,abre=1)
tira('escalera_piedra','Escalera de piedra','esc','libre',2.1,[dob(tramo('escp'))],'ancho',1.9,so=.09,abre=1)
tira('escalera_marmol','Escalera de mármol','esc','libre',2.1,[dob(tramo('escb'))],'ancho',1.9,so=.09,abre=1)
# --- puentes
tb=cada('tab',.215,giro=1,cubre=1);po=cada('pos',2,y=[-.70,.70],orilla=.25)
tira('pasarela','Pasarela de madera','pue','puente',1.4,[dob(tramo('largs'),co=.4),tb,po],'ancho',1.4,so=.14,une=1)
tira('puente_colgante','Puente colgante','pue','puente',1.35,[dob(tramo('colg')),{**cada('poscer',9,y=[-.64,.64],orilla=.03),'puntas':1}],'ancho',1.4,so=.12)
tira('puente_piedra','Puente de piedra','pue','puente',2.1,[dob(tramo('ppie'))],'ancho',2,so=.13,une=1)
tira('pasarela_metal','Pasarela de metal','pue','puente',1.35,[dob(tramo('pmet'))],'ancho',1.4,so=.12,une=1)
# --- muelles y agua (los tres 'viejo' ya no se ofrecen; quedan para mapas hechos antes)
bo=tramo('borda')
tira('barco','Casco de barco','nav','casco',3.4,[dob(tramo('cub'),punta='nave',alto=4),{'t':'bordo','i':bo,'co':.3}],'ancho',3,so=.12,Rm=4,viejo=1)
tira('barco_oscuro','Casco oscuro','nav','casco',3.4,[dob(tramo('cubo'),punta='nave',alto=4),{'t':'bordo','i':bo,'co':.3}],'ancho',3,so=.12,Rm=4,viejo=1)
tira('muelle','Muelle de madera','nav','puente',2.15,[cada('tabm',.228,giro=.8,cubre=1),cada('pil',2.4,y=[-1.06,1.06],orilla=.3)],'ancho',1.6,so=.17,une=1)
tira('borda','Borda suelta','nav','tope',.25,[dob(bo,co=.3)],R=.8,z=2,so=.08,linea=1,viejo=1)
tira('espuma','Espuma de agua','nav','libre',.9,[dob(tramo('espu'),punta='aguda')],R=1,z=.06)
# --- caminos
fun=lambda suelo,cas,**k:{'t':'funde','suelo':suelo,'cas':cas,**k}
tira('camino_tierra','Camino de tierra','cam','libre',1.7,[fun('tierra',4,huella=1)],R=1.6)
tira('camino_hierba','Camino con hierba','cam','libre',2,[fun('tierra',4,huella=1,tono=[1.42,1.36,1.22]),{'t':'orla','i':tramo('orla')}],R=1.8)
tira('camino_adoquin','Calle de adoquín','cam','libre',1.8,[dob(tramo('adoq'))],R=1.6,so=.04,une=1)
tira('camino_arena','Camino de arena','cam','libre',1.7,[fun('arena_desierto',4)],R=1.6)
tira('camino_losas','Losas de jardín','cam','libre',1.1,[cada('losa',.78,giro=9,corre=.05,so=.05)],R=1)
# --- barandas y cercas
tira('baranda','Baranda de madera','bar','tope',.2,[dob(tramo('bvig'),co=.4),cada('posc',1.3,orilla=.09)],R=.5,z=2,so=.10,linea=1)
tira('cerca','Cerca de troncos','bar','tope',.2,[dob(tramo('cvig'),co=.4),cada('poscer',1.6,orilla=.09)],R=.5,z=2,so=.10,linea=1)
tira('reja','Reja de hierro','bar','tope',.15,[dob(tramo('rejh')),cada('poshi',2,orilla=.06)],R=.4,z=2,so=.09,linea=1)
tira('cuerda','Cuerda con postes','bar','dificil',.15,[dob(tramo('cuer'),co=.2),cada('pos',1.8,orilla=.09)],R=.5,z=2,so=.08,linea=1)
# --- terreno
tira('grieta','Grieta o abismo','ter','abismo',2.3,[fun('roca_de_cueva',3.2,hoyo=1,punta='aguda',tono=[1.08,1.0,.92]),{'t':'orla','i':tramo('orr'),'piedra':1}],R=1.2,z=0,ep=.8)
tira('desnivel','Desnivel de roca','ter','tope',1.1,[dob(cose('desl',4),punta='aguda')],R=.9,z=0,ep=.8,une=1)
json.dump({'grupos':[['via','Vías'],['alf','Alfombras largas'],['esc','Escaleras'],['pue','Puentes y pasarelas'],['nav','Muelles y espuma'],['cam','Caminos'],['bar','Barandas y cercas'],['ter','Terreno']],'imagenes':IM,'tiras':T},open(D+'/lista.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(T),'tiras',sum(os.path.getsize(f) for f in glob.glob(D+'/*'))//1024,'KB')
