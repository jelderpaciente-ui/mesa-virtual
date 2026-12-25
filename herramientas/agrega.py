"""Agrega (o quita) piezas del Taller de mapas. Uso:
  python3 agrega.py cerezo.png arbol_cerezo --nombre "Cerezo" --cat bosque --lado 3.4 --paso tronco --altura 4
  python3 agrega.py silla.png objeto_silla_oro --nombre "Silla de oro" --cat objeto --lado 0.8 --paso libre --altura 1 --mueve
  python3 agrega.py farol.png cosa_farol_azul --nombre "Farol azul" --cat cosa --lado 0.6 --mueve --luz 2.4 --color 96,176,255
  python3 agrega.py arena.png arena_negra --nombre "Arena negra" --suelo --lado 5
  python3 agrega.py --quitar arbol_cerezo
"""
import argparse,json,os,re,sys
from PIL import Image,ImageEnhance
AQUI=os.path.dirname(os.path.abspath(__file__));TALLER=os.environ.get('TALLER',os.path.join(AQUI,'..','taller'));EX=os.path.join(TALLER,'extra');LISTA=os.path.join(EX,'lista.json')
a=argparse.ArgumentParser();a.add_argument('png',nargs='?');a.add_argument('id',nargs='?');a.add_argument('--nombre');a.add_argument('--cat',default='objeto');a.add_argument('--catnombre');a.add_argument('--lado',type=float,help='lado mayor en casillas (una casilla = 1.5 m)');a.add_argument('--ppu',type=float,help='en vez de --lado: pixeles por casilla del dibujo');a.add_argument('--arco',action='store_true',help='puente curvo: anota su forma')
a.add_argument('--paso',default='libre',choices=['libre','dificil','tope','muro','agua','puente','puerta','tronco','abismo','casco']);a.add_argument('--altura',type=float,default=1,help='0 piso, 1 mueble, 2 encima de muebles, 3 pared, 4 copa de arbol o techo');a.add_argument('--mueve',action='store_true');a.add_argument('--luz',type=float);a.add_argument('--color',default='255,190,110');a.add_argument('--suelo',action='store_true');a.add_argument('--sin-realce',action='store_true');a.add_argument('--sin-margen',action='store_true',help='para tramos que se ponen uno tras otro');a.add_argument('--quitar')
o=a.parse_args();os.makedirs(EX,exist_ok=True)
L=json.load(open(LISTA,encoding='utf8')) if os.path.exists(LISTA) else dict(categorias=[],piezas=[])
def guarda():
    with open(LISTA,'w',encoding='utf8') as f: f.write('{"categorias":'+json.dumps(L['categorias'],ensure_ascii=False)+',\n"piezas":[\n'+',\n'.join(json.dumps(p,ensure_ascii=False) for p in L['piezas'])+'\n]}\n')
if o.quitar:
    q=[p for p in L['piezas'] if p['id']==o.quitar]
    if not q: sys.exit('no existe '+o.quitar)
    L['piezas'].remove(q[0]);os.remove(os.path.join(EX,q[0]['archivo']));guarda();sys.exit('quitada '+o.quitar)
if not(o.png and o.id and o.nombre and(o.lado or o.ppu)): sys.exit(__doc__)
if not re.fullmatch('[a-z0-9_]{2,60}',o.id): sys.exit('el id lleva solo minusculas, numeros y _')
base=json.load(open(os.path.join(TALLER,'piezas.json'),encoding='utf8'))
if o.id in base['piezas'] or o.id in base['suelos']: sys.exit('ese id ya existe en las piezas de siempre')
im=Image.open(o.png).convert('RGBA')
if o.suelo:
    n=min(im.size);im=im.crop((0,0,n,n));l=min(1200,n,round(o.lado)*200);im=im.convert('RGB').resize((l,l),Image.LANCZOS);w=h=round(o.lado)
else:
    al=im.getchannel('A')
    if al.getextrema()[0]>8: sys.exit('la imagen no tiene fondo transparente')
    b=al.point(lambda v:255 if v>6 else 0).getbbox();im=im.crop(b);q=0 if o.sin_margen else 4;t=Image.new('RGBA',(im.width+2*q,im.height+2*q));t.paste(im,(q,q));im=t
    k=1/o.ppu if o.ppu else o.lado/max(im.size);w,h=im.width*k,im.height*k;d=min(im.width/w,150 if max(w,h)>1.9 else 300);im=im.resize((max(1,round(w*d)),max(1,round(h*d))),Image.LANCZOS)
    if not o.sin_realce:
        al=im.getchannel('A');im=ImageEnhance.Color(ImageEnhance.Brightness(im.convert('RGB')).enhance(1.16)).enhance(1.14).convert('RGBA');im.putalpha(al)
viejo=next((p for p in L['piezas'] if p['id']==o.id),None);v=1
if viejo:
    v=int((re.search(r'-(\d+)\.webp$',viejo['archivo']) or [0,1])[1])+1;os.remove(os.path.join(EX,viejo['archivo']))
f=o.id+(f'-{v}' if v>1 else '')+'.webp';im.save(os.path.join(EX,f),quality=88,method=6)
p=dict(id=o.id,nombre=o.nombre,cat=o.cat,archivo=f,w=round(w,3),h=round(h,3),px=[im.width,im.height],paso=o.paso,altura=o.altura,mueve=o.mueve)
if o.arco:
    import numpy as np
    m=np.asarray(im.getchannel('A'))>128;n=11;ar=[];ab=[]
    for i in range(n):
        x=int(4+(m.shape[1]-9)*i/(n-1));y=np.nonzero(m[:,max(0,x-3):x+4].any(1))[0];ar.append([round(x/m.shape[1]-.5,3),round(y[0]/m.shape[0]-.5,3)]);ab.append([round(x/m.shape[1]-.5,3),round(y[-1]/m.shape[0]-.5,3)])
    p['pol']=ar+ab[::-1]
if o.suelo: p['suelo']=True
if o.luz: p['luz']=dict(r=o.luz,color=o.color)
if viejo: L['piezas'][L['piezas'].index(viejo)]=p
else: L['piezas'].append(p)
if o.catnombre and not any(c[0]==o.cat for c in L['categorias']): L['categorias'].append([o.cat,o.catnombre])
guarda();print('lista',o.id,p['w'],'x',p['h'],'casillas',im.size,os.path.getsize(os.path.join(EX,f))//1024,'KB')
