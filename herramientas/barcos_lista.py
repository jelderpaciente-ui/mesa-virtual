#!/usr/bin/env python3
"""Agrega de una vez los barcos (3d/barcos2.py, 3d/cosas_mar.py y 3d/espuma.py) al Taller: python3 barcos_lista.py [carpeta de PNG]. Con --reglas solo cambia las reglas y no toca las imagenes"""
import os,sys,json,subprocess
from PIL import Image
A=os.path.dirname(os.path.abspath(__file__));SOLO='--reglas' in sys.argv and not sys.argv.remove('--reglas');OUT=sys.argv[1] if len(sys.argv)>1 else A+'/3d/out';TA=os.environ.get('TALLER') or A+'/../taller'
# al navegar se abren las velas: pieza cerrada -> (pieza abierta, [(x de la verga desde el centro del casco, largo de la vela)])
VELAS=dict(galeon_palos=('galeon_velas',[(-.39,2.4),(6.7,2.4),(-6.27,2.4),(8.8,4.8)]),carabela_palos=('carabela_velas',[(-.26,2.2),(4.6,2.),(-4.55,1.8),(5.95,3.8)]),velero_palos=('velero_velas',[]),drakkar_remos=('drakkar_velas',[(.30,1.9)]),vela_recogida=('vela',[(-.1,1.7)]))
PPU=dict(G=112,C=135,N=140,B=160,V=160,D=220,E=170)
VIEJO=('carabela_popa','carabela_proa','galeon_popa','galeon_proa') # ya van dentro del barco; quedan solo para mapas hechos antes
L='''galeon|Galeón|G|casco|.15
galeon_palos|Galeón con velas recogidas|G|casco|.15
galeon_velas|Galeón a toda vela|G|casco|.15
carabela|Carabela|C|casco|.15
carabela_palos|Carabela con velas recogidas|C|casco|.15
carabela_velas|Carabela a toda vela|C|casco|.15
velero|Velero|N|casco|.15
velero_palos|Velero con vela recogida|N|casco|.15
velero_velas|Velero a toda vela|N|casco|.15
drakkar|Barco vikingo|N|casco|.15
drakkar_remos|Barco vikingo con remos|N|casco|.15
drakkar_velas|Barco vikingo a toda vela|N|casco|.15
barca|Barca de pesca|B|casco|.15
bote|Bote|B|casco|.15
canoa|Canoa|B|casco|.15
balsa|Balsa chica|B|puente|.15
balsa_grande|Balsa grande|B|puente|.15
naufragio_proa|Naufragio, proa|B|dificil|.15
naufragio_popa|Naufragio, popa|B|dificil|.15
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
bandera_azul|Bandera azul y blanca|D|libre|3
gallardete|Gallardete|D|libre|3
escudos|Fila de escudos|D|libre|1.5
plancha|Plancha para abordar|D|puente|.7
boya|Boya|D|tope|1
pilotes|Pilotes amarrados|D|tope|1
bolardo|Bolardo con cabo|D|dificil|1
tablas_flotando|Restos flotando|D|dificil|1
estela|Estela de barco|E|libre|.05'''
def centro(n):
    """centro de la imagen recortada, medido desde el centro del casco (x a la derecha, y hacia abajo)"""
    ppu=PPU[next(l.split('|')[2] for l in L.split('\n') if l.split('|')[0]==n)];im=Image.open(f'{OUT}/barco_{n}.png');b=im.getchannel('A').point(lambda v:255 if v>6 else 0).getbbox();return ((b[0]+b[2])/2-im.width/2)/ppu-CAS.get('barco_'+n,{}).get('dx',0),((b[1]+b[3])/2-im.height/2)/ppu
env={**os.environ,'TALLER':TA};LI=TA+'/extra/lista.json';CAS=json.load(open(OUT+'/cascos.json'))
def corre(*a): r=subprocess.run([sys.executable,A+'/agrega.py',*a],capture_output=True,text=True,env=env);print((r.stdout+r.stderr).strip()[-160:])
for l in [] if SOLO else L.split('\n'):
    i,n,g,paso,z,*x=l.split('|');corre(f'{OUT}/barco_{i}.png','barco_'+i,'--nombre',n,'--cat','barco','--catnombre','Barcos','--ppu',str(PPU[g]),'--paso',paso,'--altura',z,'--sin-realce',*x)
for i,n in() if SOLO else(('cubG','Cubierta de barco'),('cuboG','Cubierta de barco oscura')): corre(f'{OUT}/t_{i}.png','madera_de_barco'+('_oscura' if i=='cuboG' else ''),'--nombre',n,'--suelo','--lado','4')
J=json.load(open(LI,encoding='utf8'));orden={'barco_'+l.split('|')[0]:k for k,l in enumerate(L.split('\n'))}
for p in J['piezas']:
    n=p['id'][6:]
    if p['id'].startswith('barco_') and n in VIEJO: p['viejo']=True
    if p['id'] in CAS: # borda y cubierta, medidas desde el centro de la imagen recortada
        dx,dy=centro(n);c=CAS[p['id']];r=lambda P:[[round(x-dx,2),round(-y-dy,2)] for x,y in P];p['borde'],p['piso']=[r(q) for q in c['borde']],r(c['piso'])
    if n.startswith('balsa'): p['flota']=True
    if p['id'].startswith('barco_') and n in VELAS: # donde cae la imagen con velas abiertas respecto de la cerrada
        a,pa=VELAS[n];(dx,dy),(ex,ey)=centro(n),centro(a);p['velas']=dict(n='barco_'+a,ox=round(ex-dx,3),oy=round(ey-dy,3),palos=[[round(x-dx,2),l] for x,l in pa])
I=[k for k,p in enumerate(J['piezas']) if p['id'] in orden];Q=sorted((J['piezas'][k] for k in I),key=lambda p:orden[p['id']])
for k,q in zip(I,Q): J['piezas'][k]=q
open(LI,'w',encoding='utf8').write('{"categorias":'+json.dumps(J['categorias'],ensure_ascii=False)+',\n"piezas":[\n'+',\n'.join(json.dumps(p,ensure_ascii=False) for p in J['piezas'])+'\n]}\n')
