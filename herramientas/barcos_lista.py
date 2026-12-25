#!/usr/bin/env python3
"""Agrega de una vez el astillero (3d/barcos.py y 3d/espuma.py) al Taller: python3 barcos_lista.py [carpeta de PNG]"""
import os,sys,json,subprocess,numpy as np
from PIL import Image
A=os.path.dirname(os.path.abspath(__file__));OUT=sys.argv[1] if len(sys.argv)>1 else A+'/3d/out';TA=os.environ.get('TALLER') or A+'/../taller';PI=np.pi
PPU=dict(H1=170,H2=140,H3=115,V=150,D=220,E=170)
L='''canoa|Canoa vacía|H1|casco|.15
bote|Bote vacío|H1|casco|.15
barca|Barca de pesca vacía|H1|casco|.15
drakkar|Barco vikingo vacío|H1|casco|.15
balsa|Balsa chica|H1|puente|.15
balsa_grande|Balsa grande|H1|puente|.15
velero|Velero vacío|H2|casco|.15
carabela|Carabela vacía|H2|casco|.15
carabela_popa|Carabela, cubierta alta de popa|H2|casco|.4
carabela_proa|Carabela, cubierta alta de proa|H2|casco|.4
galeon|Galeón vacío|H3|casco|.15
galeon_popa|Galeón, cubierta alta de popa|H3|casco|.4
galeon_proa|Galeón, cubierta alta de proa|H3|casco|.4
naufragio_proa|Naufragio, proa|H2|dificil|.15
naufragio_popa|Naufragio, popa|H2|dificil|.15
mastil|Mástil|V|tronco|1
mastil_cofa|Mástil con cofa|V|tronco|4
vela|Vela|V|libre|3
vela_grande|Vela grande|V|libre|3
vela_rayada|Vela rayada|V|libre|3
vela_negra|Vela negra rota|V|libre|3
vela_recogida|Vela recogida|V|libre|3
foque|Vela triangular|V|libre|3
baupres|Bauprés|V|libre|.6
jarcia|Escala de cuerda al mástil|V|libre|3
mastil_caido|Mástil caído|V|dificil|1
timon|Timón|D|tope|1
cana_de_timon|Caña de timón|D|dificil|1
bitacora|Brújula de barco|D|tope|1
cabrestante|Cabrestante|D|tope|1
escotilla_reja|Escotilla con reja|D|libre|.5
escotilla_abierta|Escotilla abierta|D|libre|.5
escotilla_cerrada|Escotilla cerrada|D|libre|.5
ancla_grande|Ancla con cabo|D|dificil|1|--mueve
canon|Cañón de hierro|D|tope|1|--mueve
canon_bronce|Cañón de bronce|D|tope|1|--mueve
falconete|Falconete|D|libre|2|--mueve
balas|Balas de cañón|D|dificil|1|--mueve
cornamusa|Cornamusa con cabo|D|libre|.6
cabo|Cabo enrollado|D|libre|1|--mueve
remo|Remo largo|D|libre|1|--mueve
banco|Banco de bote|D|libre|.6
banco_con_remos|Banco con dos remos|D|libre|1
cabeza_dragon|Cabeza de dragón|D|libre|2
farol|Farol de popa|D|libre|2|--luz|3.4|--color|255,176,90
bote_tapado|Bote tapado con lona|D|tope|1|--mueve
red|Red de pesca|D|dificil|1|--mueve
caja_pescado|Caja de pescado|D|dificil|1|--mueve
arpones|Arpones|D|libre|1|--mueve
mesa_mapas|Mesa de mapas|D|dificil|1|--mueve
catalejo|Catalejo|D|libre|2|--mueve
bandera_pirata|Bandera pirata|D|libre|3
bandera_roja|Bandera roja|D|libre|3
escudos|Fila de escudos|D|libre|1.5
plancha|Plancha para abordar|D|puente|.7
boya|Boya|D|tope|1
pilotes|Pilotes amarrados|D|tope|1
bolardo|Bolardo con cabo|D|dificil|1
tablas_flotando|Restos flotando|D|dificil|1
estela|Estela de barco|E|libre|.05'''
def forma(t,u):
    if t=='nave': return np.where(u<.34,.70+.30*np.sin(np.clip(u/.34,0,1)*PI/2),np.where(u<.60,1,(1-(np.clip((u-.60)/.40,0,1))**2.15)**.72))
    if t=='bote': return np.where(u<.40,.66+.34*np.sin(np.clip(u/.40,0,1)*PI/2),(1-(np.clip((u-.40)/.60,0,1))**2.2)**.78)
    return (1-np.abs(2*np.clip(u,0,1)-1)**2.5)**.80
def linea(W,Lg,t,a=0,b=1): u=a+(b-a)*(.5-.5*np.cos(PI*np.linspace(0,1,17)));h=forma(t,u)*W/2;x=(u-.5)*Lg;return x,h
CAS=dict(canoa=(3.2,.86,'doble'),bote=(3.4,1.5,'bote'),barca=(6,2.4,'bote'),drakkar=(11.2,2.6,'doble'),velero=(8.4,3,'nave'),carabela=(13.2,4.6,'nave'),galeon=(19,6.6,'nave'))
ALT=dict(carabela_popa=(13.2,4.6,0,.30,.95),carabela_proa=(13.2,4.6,.76,1,.9),galeon_popa=(19,6.6,0,.32,1.05),galeon_proa=(19,6.6,.76,1,1.05))
def casco(n,dx,dy):
    if n in CAS: Lg,W,t=CAS[n];x,h=linea(W,Lg,t);P=[(a,-b) for a,b in zip(x,h)]+[(a,b) for a,b in zip(x[::-1],h[::-1])];B=[P+[P[0]]];F=P
    else:
        Lg,W,a,b,hu=ALT[n];x,h=linea(W,Lg,'nave',a,b);x=x-((a+b)/2-.5)*Lg;popa=a==0
        if not popa: x,h=x[::-1],h[::-1]
        lado=[(u,-v) for u,v in zip(x[::-1],h[::-1])]+[(u,v) for u,v in zip(x,h)];xf,hf=x[-1],h[-1] # empieza y termina en el frente; el hueco de la escalera queda arriba
        F=lado;B=[lado,[(xf,-hf+hu+.1),(xf,hf)]]
    r=lambda P:[[round(u-dx,2),round(v-dy,2)] for u,v in P];return [r(q) for q in B],r(F)
env={**os.environ,'TALLER':TA};LI=TA+'/extra/lista.json'
def corre(*a): r=subprocess.run([sys.executable,A+'/agrega.py',*a],capture_output=True,text=True,env=env);print((r.stdout+r.stderr).strip()[-160:])
for l in L.split('\n'):
    i,n,g,paso,z,*x=l.split('|');corre(f'{OUT}/barco_{i}.png','barco_'+i,'--nombre',n,'--cat','barco','--catnombre','Barcos','--ppu',str(PPU[g]),'--paso',paso,'--altura',z,*(['--sin-realce'] if g!='D' else []),*x)
for i,n in(('cub','Cubierta de barco'),('cubo','Cubierta de barco oscura')): corre(f'{OUT}/t_{i}.png','madera_de_barco'+('_oscura' if i=='cubo' else ''),'--nombre',n,'--suelo','--lado','4')
J=json.load(open(LI,encoding='utf8'))
for p in J['piezas']:
    n=p['id'][6:]
    if p['id'].startswith('barco_') and(n in CAS or n in ALT):
        g=next(l.split('|')[2] for l in L.split('\n') if l.split('|')[0]==n);im=Image.open(f'{OUT}/{p["id"]}.png');b=im.getchannel('A').point(lambda v:255 if v>6 else 0).getbbox();dx,dy=((b[0]+b[2])/2-im.width/2)/PPU[g],((b[1]+b[3])/2-im.height/2)/PPU[g];p['borde'],p['piso']=casco(n,dx,dy)
open(LI,'w',encoding='utf8').write('{"categorias":'+json.dumps(J['categorias'],ensure_ascii=False)+',\n"piezas":[\n'+',\n'.join(json.dumps(p,ensure_ascii=False) for p in J['piezas'])+'\n]}\n')
