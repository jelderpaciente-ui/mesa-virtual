#!/usr/bin/env python3
"""Agrega los robots gigantes, sus animaciones y sus armas (3d/robot.py) al Taller: python3 robots_lista.py [carpeta de PNG]"""
import os,sys,subprocess,json,glob,re
from PIL import Image
A=os.path.dirname(os.path.abspath(__file__));OUT=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else A+'/3d/out');TA=os.environ.get('TALLER') or A+'/../taller';env={**os.environ,'TALLER':TA};LI=TA+'/extra/lista.json'
# robot | nombre | color de su luz | nombre del otro color | su luz | casillas que avanza en dos pasos
R='''asalto|Robot de asalto verde|255,176,64|Robot de asalto gris|255,110,70|3.7
artillero|Robot artillero gris|255,150,70|Robot artillero arena|255,176,64|1.9
explorador|Robot explorador blanco|96,255,208|Robot explorador negro|255,150,60|3.1
demoledor|Robot demoledor rojo|255,208,90|Robot demoledor amarillo|255,130,80|2.9
duelista|Robot duelista morado|255,90,180|Robot duelista plateado|255,90,70|4
francotirador|Robot francotirador café|90,255,130|Robot francotirador claro|90,200,255|3.8'''
O='''rifle|Rifle de robot
espada|Espada de robot
canon|Cañón de robot
ametralladora|Ametralladora de robot
misiles|Caja de misiles de robot'''
def pon(i,n,paso,z): r=subprocess.run([sys.executable,A+'/agrega.py',f'{OUT}/robot_{i}.png','robot_'+i,'--nombre',n,'--cat','robot','--catnombre','Robots gigantes','--ppu','150','--paso',paso,'--altura',z,'--sin-realce','--mueve'],capture_output=True,text=True,env=env);print((r.stdout+r.stderr).strip()[-140:])
AN=json.load(open(OUT+'/robots.json')) if os.path.exists(OUT+'/robots.json') else {};an={}
for l in R.split('\n'):
    i,a,ca,b,cb,p=l.split('|')
    for k,n,c in((i,a,ca),(i+'_b',b,cb)):
        q=AN.get('robot_'+k);v=glob.glob(f'{TA}/extra/robot_{k}_an*.webp');pon(k,n,'tope','2')
        if not q: continue
        N=1+max([int((re.search(r'_an-(\d+)\.',f) or [0,1])[1]) for f in v] or [0]);[os.remove(f) for f in v];f=f'robot_{k}_an'+(f'-{N}' if N>1 else '')+'.webp';Image.open(f'{OUT}/robot_{k}_an.png').save(f'{TA}/extra/{f}',quality=84,method=6);r3=lambda x:round(x,3)
        an['robot_'+k]=dict(f=f,t=q['t'],c=c,cw=r3(q['w']),ch=r3(q['h']),x=r3(q['cx']-q['sx']),y=r3(q['cy']-q['sy']),co=q['co'],np=q['np'],na=q['na'],p=float(p),m=[[r3(x-q['sx']),r3(y-q['sy']),t] for x,y,t in q['m']]);print(f,os.path.getsize(f'{TA}/extra/{f}')//1024,'KB')
for l in O.split('\n'): i,n=l.split('|');pon(i,n,'dificil','1')
J=json.load(open(LI,encoding='utf8'))
for p in J['piezas']:
    if p['id'] in an: p['anim']=an[p['id']]
open(LI,'w',encoding='utf8').write('{"categorias":'+json.dumps(J['categorias'],ensure_ascii=False)+',\n"piezas":[\n'+',\n'.join(json.dumps(p,ensure_ascii=False) for p in J['piezas'])+'\n]}\n')
