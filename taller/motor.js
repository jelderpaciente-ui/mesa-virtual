/* Motor del taller de mapas: datos, dibujo y acciones.
   Coordenadas en casillas (1 casilla = 1,5 m). Las paredes pasan por el centro de su casilla.
   El suelo va por medias casillas. Los líquidos usan losas de 2x2 casillas. */
const NIVEL=[37.5,75,150], TROZO=8, SEN=['arriba','derecha','abajo','izquierda'];
const T={P:{},S:{},X:{},E:null,mias:{},img:{},alCargar:()=>{},alCambiar:()=>{}};
const capaVacia=()=>({suelo:{},muros:{},liq:{},obj:{}});
T.nuevo=(m)=>({nombre:'Mapa nuevo',w:30,h:22,base:'cueva',noche:0,...m,...capaVacia()});
T.blob=id=>'/_blob/'+id; // en la mesa lo cambia local.js
const hay=n=>!!(T.P[n]||T.mias[n]);T.med=o=>T.medida(o.n);T.esTira=()=>false; // tiras.js los cambia
T.hay=hay;
/* Piezas agregadas despues: carpeta extra/ y su lista.json (ver herramientas/LEEME.md). Cada una trae sus reglas. */
const urlX=n=>'extra/'+T.X[n].archivo,urlS=n=>T.X[n]?urlX(n):'p/s_'+n+'.webp',PASOS=['libre','dificil','tope','muro','agua','puente','puerta','tronco','abismo','casco'];
T.urlX=urlX;
T.ponExtras=l=>{let k=0;for(const e of(l&&Array.isArray(l.piezas)?l.piezas:[]))try{
  if(!/^[a-z0-9_]{2,60}$/.test(e.id)||T.P[e.id]||T.S[e.id]||!/^[\w-]+\.webp$/.test(e.archivo)||!(e.w>0&&e.h>0&&e.w<=40&&e.h<=40))continue;
  T.X[e.id]={nombre:String(e.nombre||e.id).slice(0,60),cat:String(e.cat||'objeto'),archivo:e.archivo,suelo:!!e.suelo,paso:PASOS.includes(e.paso)?e.paso:'libre',z:Number.isFinite(e.altura)?Math.min(5,Math.max(0,e.altura)):1,mueve:!!e.mueve,viejo:!!e.viejo,luz:e.luz&&e.luz.r>0?[/$^/,+e.luz.r,/^\d+,\d+,\d+$/.test(e.luz.color)?e.luz.color:'255,190,110']:null,n:k,pol:Array.isArray(e.pol)&&e.pol.length>3?e.pol.map(q=>[+q[0]||0,+q[1]||0]):null,
    // barcos: borde = líneas que no se cruzan, piso = cubierta donde se camina aunque abajo haya agua (casillas desde el centro)
    borde:Array.isArray(e.borde)?e.borde.map(l=>l.map(q=>[+q[0]||0,+q[1]||0])):null,piso:Array.isArray(e.piso)?e.piso.map(q=>[+q[0]||0,+q[1]||0]):null,
    // flota: balsa que se mueve; velas: la misma pieza con las velas abiertas, para cuando navega
    flota:!!e.flota,velas:e.velas&&typeof e.velas.n==='string'?{n:e.velas.n,ox:+e.velas.ox||0,oy:+e.velas.oy||0,palos:(Array.isArray(e.velas.palos)?e.velas.palos:[]).map(q=>[+q[0]||0,+q[1]||1])}:null,
    // anim: hoja con los cuadros de caminar y atacar (robots)
    anim:e.anim&&/^robot_[a-z_]{2,40}_an(-\d+)?\.webp$/.test(e.anim.f)?e.anim:null,
    // estela: lo que deja al moverse (motor, niebla, fuego...), color y bocas de los motores [x,y,radio]
    estela:e.estela&&/^[a-z]{3,12}$/.test(e.estela.t)?{t:e.estela.t,c:/^\d+,\d+,\d+$/.test(e.estela.c)?e.estela.c:'160,210,255',ag:e.estela.agua?1:0,m:(Array.isArray(e.estela.m)?e.estela.m:[]).slice(0,8).map(q=>[+q[0]||0,+q[1]||0,+q[2]||.4])}:null};
  if(e.suelo)T.S[e.id]=[Math.round(e.w),-1];else T.P[e.id]=['x:'+e.id,0,0,e.px[0],e.px[1],e.w,e.h,-1];k++}catch(x){console.warn('extra',e&&e.id,x)}return k};

/* ---------- imágenes ---------- */
function pide(clave,url){
  let r=T.img[clave]; if(r) return r;
  r=T.img[clave]={ok:false}; const i=new Image();
  r.p=new Promise(res=>{
    i.onload=()=>{r.bm=i;r.w=i.naturalWidth;r.h=i.naturalHeight;r.ok=true;res(r);T.alCargar(clave)};
    i.onerror=()=>{r.mal=true;res(r);setTimeout(()=>{if(T.img[clave]===r)delete T.img[clave]},8000)};
  });
  i.src=url; return r;
}
function sombra(r){
  if(r.so) return r.so;
  const c=document.createElement('canvas'); c.width=Math.max(1,r.w>>2); c.height=Math.max(1,r.h>>2);
  const g=c.getContext('2d'); g.imageSmoothingQuality='high'; g.drawImage(r.bm,0,0,c.width,c.height);
  g.globalCompositeOperation='source-in'; g.fillStyle='#05080a'; g.fillRect(0,0,c.width,c.height);
  return r.so=c;
}
T.pideImg=pide;
T.pieza=n=>{
  const p=T.P[n]; if(p) return {r:pide(p[0],T.X[n]?urlX(n):'p/'+p[0]+'.webp'),x:p[1],y:p[2],a:p[3],b:p[4],w:p[5],h:p[6]};
  const m=T.mias[n]; if(m){const r=pide(n,T.blob(m.blob));return {r,x:0,y:0,a:r.w||1,b:r.h||1,w:m.w,h:m.h}}
  return null;
};
T.medida=n=>{const p=T.P[n]||0,m=T.mias[n];return p?[p[5],p[6]]:m?[m.w,m.h]:[1,1]};

/* ---------- cambios, deshacer ---------- */
let tx=null; const hechos=[],rehacer=[];
const igual=(a,b)=>a===b||(a&&b&&typeof a==='object'&&JSON.stringify(a)===JSON.stringify(b));
T.sucio=new Set();
function pon(capa,k,v){
  const c=T.E[capa],a=c[k]; if(v===undefined)v=null; if(igual(a??null,v)) return;
  if(v===null) delete c[k]; else c[k]=v;
  if(tx) tx.push([capa,k,a??null,v]);
  T.sucio.add(capa); mancha(capa,k,a==='macizo'||v==='macizo'); toco(capa,k,a,v);
}
/* zonas del mapa que cambiaron desde el último dibujo: la pantalla solo repinta eso */
T.tocado={l:[]};
function toco(capa,k,a,v){const t=T.tocado,une=(c,x,y,m)=>{const q=t[c];if(q){q[0]=Math.min(q[0],x-m);q[1]=Math.min(q[1],y-m);q[2]=Math.max(q[2],x+m);q[3]=Math.max(q[3],y+m)}else t.l.push(t[c]=[x-m,y-m,x+m,y+m])};
  if(capa==='suelo')une('suelo',k%1000/2,Math.floor(k/1000)/2,a==='macizo'||v==='macizo'||T.E.base==='macizo'?5:3);
  else if(capa==='muros'){const[x,y]=k.split(',').map(Number);une('muros',x+.5,y+.5,4)}
  else if(capa==='liq'){const[i,j]=k.slice(1).split(',').map(Number);une('liq',i*2+1,j*2+1,6)}
  else for(const o of[a,v])if(o){const[w,h]=T.med(o),tr=o.p||T.comoTrazos&&T.comoTrazos(o).length,l=T.luz(o.n),R=Math.hypot(w,h)*o.s/2+(tr?2:.6)+(l?l[1]*Math.max(1,o.s)*1.3:0);if(tr)t.trazo=1;if(t.l.length>60)une('obj',o.x,o.y,R);else t.l.push([o.x-R,o.y-R,o.x+R,o.y+R])}}
const GL=()=>typeof Pincel!=='undefined'&&Pincel.vivo; T.GL=GL;
function mancha(capa,k,maciza){ // qué parte del terreno hay que volver a dibujar
  if(capa==='suelo'){const x=+k%1000,y=Math.floor(k/1000);if(typeof Pincel!=='undefined'){Pincel.ensucia('suelo');if(maciza||T.E.base==='macizo'){Pincel.ensucia('muros');ensucia(x,y,7);return}}ensucia(x,y)}
  else if(capa==='muros'){Pincel.ensucia('muros');ensuciaMuro(k)}
  else if(capa==='liq'){Pincel.ensucia('liq');const [i,j]=k.slice(1).split(',').map(Number);ensucia(i*4,j*4,9)}
}
const ensuciaMuro=k=>{const [x,y]=k.split(',').map(Number);ensucia(x*2,y*2,5)};
T.pon=pon;
T.abre=()=>{if(!tx)tx=[]};
T.cierra=()=>{ if(tx&&tx.length){hechos.push(tx);if(hechos.length>200)hechos.shift();rehacer.length=0} tx=null; T.alCambiar() };
T.deshaz=()=>{const t=hechos.pop(); if(!t)return false; for(let i=t.length-1;i>=0;i--)pon(t[i][0],t[i][1],t[i][2]); rehacer.push(t);T.alCambiar();return true};
T.rehaz=()=>{const t=rehacer.pop(); if(!t)return false; for(const q of t)pon(q[0],q[1],q[3]); hechos.push(t);T.alCambiar();return true};
T.puede=()=>[hechos.length>0,rehacer.length>0];
T.olvida=()=>{hechos.length=rehacer.length=0;tx=null};

/* ---------- suelo ---------- */
const DURO=/^(madera|tablas|losas|marmol|metal|adoquin|espacio|nada)/;
const trozos=new Map(); let gen=0;
function ensucia(x,y,m=3){ // media casilla -> trozos afectados
  const n=TROZO*2; for(const a of [Math.floor((x-m)/n),Math.floor((x+m)/n)]) for(const b of [Math.floor((y-m)/n),Math.floor((y+m)/n)]) for(const L of [0,1,2]) trozos.delete(L+','+a+','+b);
}
T.limpiaSuelo=()=>{trozos.clear();if(typeof Pincel!=='undefined')Pincel.reinicia()};
const azar=(x,y)=>{let h=Math.imul(x|0,374761393)+Math.imul(y|0,668265263);h=Math.imul(h^(h>>>13),1274126177);return((h^(h>>>16))>>>0)/4294967296};
function ruido(x,y){const i=Math.floor(x),j=Math.floor(y),f=x-i,g=y-j,u=f*f*(3-2*f),v=g*g*(3-2*g);
  return (azar(i,j)*(1-u)+azar(i+1,j)*u)*(1-v)+(azar(i,j+1)*(1-u)+azar(i+1,j+1)*u)*v}
T.casSuelo=n=>T.mias[n]?T.mias[n].w:T.S[n]?T.S[n][0]:4;
T.imgSuelo=n=>{if(n==='macizo')n='roca_de_cueva';return T.mias[n]?pide(n,T.blob(T.mias[n].blob)):T.S[n]?pide('s_'+n,urlS(n)):null};
/* matas, piedritas y flores sueltas para que el terreno no se vea vacío */
let det=null;function detalles(){if(det)return det;det={mata:[],piedra:[],flor:[]};const mk=(w,f)=>{const c=document.createElement('canvas');c.width=c.height=w;const g=c.getContext('2d');g.translate(w/2,w/2);f(g);return c};let s=1;const R=()=>azar(s++,77);
  for(let i=0;i<8;i++)det.mata.push(mk(90,g=>{g.lineCap='round';for(let q=0;q<2;q++)for(let k=0;k<44;k++){const a=R()*6.28,l=9+R()*R()*30,b=a+(R()-.5)*1.5,o=q?0:3,ox=(R()-.5)*30+o,oy=(R()-.5)*24+o;g.strokeStyle=q?`hsl(${70+R()*24},${30+R()*18}%,${17+k/44*20+R()*8}%)`:'rgba(8,14,4,.22)';g.lineWidth=1.3+R()*1.7;g.beginPath();g.moveTo(ox,oy);g.quadraticCurveTo(Math.cos(a)*l*.6+ox,Math.sin(a)*l*.6+oy,Math.cos(b)*l+ox,Math.sin(b)*l+oy);g.stroke()}}));
  for(let i=0;i<8;i++)det.piedra.push(mk(60,g=>{const n=7+R()*4|0,P=[];for(let k=0;k<n;k++){const a=k/n*6.28,l=13+R()*8;P.push([Math.cos(a)*l*1.15,Math.sin(a)*l])}const f=(o,c)=>{g.beginPath();P.forEach((p,k)=>g[k?'lineTo':'moveTo'](p[0]*c+o,p[1]*c+o));g.closePath()};g.fillStyle='rgba(6,6,8,.45)';f(4,1);g.fill();const q=g.createLinearGradient(-16,-16,14,16),l=40+R()*18;q.addColorStop(0,`hsl(${30+R()*20},8%,${l+16}%)`);q.addColorStop(.55,`hsl(30,7%,${l-6}%)`);q.addColorStop(1,`hsl(30,8%,${l-24}%)`);g.fillStyle=q;f(0,1);g.fill();g.fillStyle='rgba(255,250,235,.13)';f(-3,.55);g.fill()}));
  for(const c of['#f2efe2','#e9c84a','#c9688c','#8f86d6'])for(let i=0;i<2;i++)det.flor.push(mk(70,g=>{for(let k=0;k<7;k++){const x=(R()-.5)*44,y=(R()-.5)*44;g.fillStyle='rgba(8,14,4,.4)';g.beginPath();g.arc(x+2,y+2,4.5,0,7);g.fill();g.fillStyle=c;for(let p=0;p<5;p++){g.beginPath();g.arc(x+Math.cos(p*1.257)*2.9,y+Math.sin(p*1.257)*2.9,2.3,0,7);g.fill()}g.fillStyle='#8a5a18';g.beginPath();g.arc(x,y,1.5,0,7);g.fill()}}));return det}
function siembra(g,cx,cy,px){const E=T.E,D=detalles(),z=px/TROZO;for(let j=-2;j<=TROZO*2+1;j++)for(let i=-2;i<=TROZO*2+1;i++){const X=cx*TROZO*2+i,Y=cy*TROZO*2+j;if(X<0||Y<0||X>=E.w*2||Y>=E.h*2)continue;const n=E.suelo[Y*1000+X]||E.base,a=azar(X*3+11,Y*5+7),x=(X+azar(X,Y+500))/2,y=(Y+azar(X+500,Y))/2;let q=null,t=0;
    const gr=/^(hierba|pasto)/.test(n);if(gr){const den=ruido(X*.13,Y*.13);if(a<.1+den*.32){q=D.mata[a*997%8|0];t=.36+azar(X,Y)*.36}else if(a>.985){q=D.piedra[a*9973%8|0];t=.16+azar(X,Y)*.2}else if(a>.955&&den>.52){q=D.flor[Math.floor(ruido(X*.07,Y*.07+9)*7.99)];t=.42}}
    else if(/^(cueva|tierra|roca|volc|luna|planeta|arena|nieve)/.test(n)){if(a>.93){q=D.piedra[a*9973%8|0];t=.12+azar(X,Y)**2*.34}else if(n==='tierra'&&a<.05){q=D.mata[a*997%8|0];t=.3}}
    if(!q||Pincel.mojado(x,y)>70||Pincel.solido(x,y)>45)continue;const w=t*z*1.35;g.save();g.translate((x-cx*TROZO)*z,(y-cy*TROZO)*z);if(gr&&q!==D.piedra[0])g.rotate((azar(X+9,Y)-.5)*1.2);g.drawImage(q,-w/2,-w/2,w,w);g.restore()}}
function patron(n,L){ if(n==='macizo')n='roca_de_cueva';
  const own=T.mias[n]; const r=own?pide(n,T.blob(own.blob)):T.S[n]?pide('s_'+n,urlS(n)):null;
  if(!r||!r.ok) return null; r.pat=r.pat||{}; if(r.pat[L]) return r.pat[L];
  const cas=own?own.w:T.S[n][0], lado=Math.max(1,Math.round(cas*NIVEL[L])), c=document.createElement('canvas');
  c.width=lado;c.height=own?Math.max(1,Math.round(own.h*NIVEL[L])):lado; const g=c.getContext('2d'); g.imageSmoothingQuality='high'; g.drawImage(r.bm,0,0,c.width,c.height);
  return r.pat[L]=c;
}
const auxA=document.createElement('canvas'), auxM=document.createElement('canvas');
function guardaTrozo(id,c){trozos.set(id,{c,gen}); let mem=0; for(const [k,v] of [...trozos].reverse()){mem+=v.c.width**2*4; if(mem>26e7)trozos.delete(k)}}
function trozo(L,cx,cy){
  const id=L+','+cx+','+cy; let t=trozos.get(id); if(t&&t.gen===gen){return t.c}
  const E=T.E,px=Math.round(TROZO*NIVEL[L]),n=TROZO*2; let falta=false;
  const c=document.createElement('canvas'); c.width=c.height=px; const g=c.getContext('2d');
  if(typeof Pincel!=='undefined'&&Pincel.arranca()){try{const q=Pincel.trozo(L,cx,cy,px);g.drawImage(q.c,0,0,px,px,0,0,px,px);siembra(g,cx,cy,px);if(!q.falta)guardaTrozo(id,c);return c}catch(e){console.warn('trozo',e)}}
  const llena=(ctx,nom)=>{const p=patron(nom,L); if(!p){falta=true;return false}
    const q=ctx.createPattern(p,'repeat'),ox=(cx*px)%p.width,oy=(cy*px)%p.height;
    ctx.save();ctx.translate(-ox,-oy);ctx.fillStyle=q;ctx.fillRect(ox,oy,px,px);ctx.restore();return true};
  if(E.base&&E.base!=='nada') llena(g,E.base);
  const m=3,N=n+2*m,x0=cx*n-m,y0=cy*n-m,ven=new Set(),oc=new Array(N*N);
  for(let j=0;j<N;j++)for(let i=0;i<N;i++){const X=x0+i,Y=y0+j;
    const v=X<0||Y<0||X>=E.w*2||Y>=E.h*2?E.suelo[Math.min(Math.max(Y,0),E.h*2-1)*1000+Math.min(Math.max(X,0),E.w*2-1)]:E.suelo[Y*1000+X]; if(v){oc[j*N+i]=v;ven.add(v)}}
  const ord=[...ven].sort((a,b)=>(DURO.test(a)-DURO.test(b))||(a<b?-1:1));
  for(const nom of ord){
    const duro=DURO.test(nom),f=8,q=n*f; auxM.width=auxM.height=q; const gm=auxM.getContext('2d');
    if(duro){gm.fillStyle='#fff';for(let j=0;j<n;j++)for(let i=0;i<n;i++)if(oc[(j+m)*N+i+m]===nom)gm.fillRect(i*f,j*f,f,f)}
    else{
      const d=gm.createImageData(q,q),D=d.data,en=(i,j)=>oc[j*N+i]?(oc[j*N+i]===nom||DURO.test(oc[j*N+i])?1:0):0;
      for(let y=0;y<q;y++)for(let x=0;x<q;x++){
        const wx=(x+.5)/f+cx*n,wy=(y+.5)/f+cy*n;
        const q2=E.muros[Math.floor(wx/2)+','+Math.floor(wy/2)]?.06:1, jx=q2*(ruido(wx*.9,wy*.9)-.5)*1.5+q2*(ruido(wx*3+9,wy*3)-.5)*.6, jy=q2*(ruido(wx*.9+50,wy*.9)-.5)*1.5+q2*(ruido(wx*3,wy*3+70)-.5)*.6;
        const u=(x+.5)/f+m-.5+jx,v=(y+.5)/f+m-.5+jy,i=Math.floor(u),j=Math.floor(v),a=u-i,b=v-j;
        let s=(en(i,j)*(1-a)+en(i+1,j)*a)*(1-b)+(en(i,j+1)*(1-a)+en(i+1,j+1)*a)*b; s=Math.min(1,Math.max(0,(s-.3)/.4));
        D[(y*q+x)*4+3]=255*s*s*(3-2*s);
      } gm.putImageData(d,0,0);
    }
    if(nom==='nada'){g.save();g.globalCompositeOperation='destination-out';g.imageSmoothingEnabled=!duro;g.drawImage(auxM,0,0,px,px);g.restore();continue}
    auxA.width=auxA.height=px; const ga=auxA.getContext('2d'); if(!llena(ga,nom)) continue;
    ga.globalCompositeOperation='destination-in'; ga.imageSmoothingEnabled=!duro; ga.drawImage(auxM,0,0,px,px);
    g.drawImage(auxA,0,0);
  }
  if(!falta){trozos.set(id,{c,gen}); let mem=0; for(const [k,v] of [...trozos].reverse()){mem+=v.c.width**2*4; if(mem>22e7)trozos.delete(k)}}
  return c;
}

/* ---------- qué losa toca ---------- */
const bits=m=>SEN.filter((_,i)=>m>>i&1);
function dosNombres(m){const b=bits(m);return (b.includes('arriba')?'arriba':'abajo')+'_'+(b.includes('derecha')?'derecha':'izquierda')}
const cuenta=m=>(m&1)+(m>>1&1)+(m>>2&1)+(m>>3&1);
const HUECO={p:'puerta_cerrada',a:'paso_abierto',v:'ventana',r:'roto'};
T.HUECO=HUECO;
T.muroPieza=(v,x,y)=>{ // -> [nombre, recorteX, recorteY] (recorte en casillas para muros largos)
  const [mat,m,va]=v,b='muro_'+mat+'_',c=cuenta(m);
  if(c===0) return [b+'pilar'];
  if(c===1) return [b+'final_'+bits(m)[0]];
  if(m===10||m===5){const o=m===10?'horizontal':'vertical';
    if(HUECO[va]&&T.P[b+HUECO[va]+'_'+o]) return [b+HUECO[va]+'_'+o];
    const l=b+o+'_largo_4'; if(T.P[l]) return m===10?[l,((x%4)+4)%4,0]:[l,0,((y%4)+4)%4];
    return [b+'recto_'+o]}
  if(c===2) return [b+(va==='c'?'curva_':va==='d'?'diagonal_':'esquina_')+dosNombres(m)];
  if(c===3) return [b+'T_'+SEN[(SEN.findIndex((_,i)=>!(m>>i&1))+2)%4]];
  return [b+'cruz'];
};
const LIQ=['agua','lava','acido']; T.LIQ=LIQ;
T.losas=(i,j)=>{ // piezas de líquido en la losa i,j
  const q=T.E.liq,o=[],a=q['v'+i+','+j],b=q['v'+(i+1)+','+j],c=q['v'+i+','+(j+1)],d=q['v'+(i+1)+','+(j+1)],r=q['r'+i+','+j];
  let rio=r;
  for(const l of LIQ){
    const w=(a===l)+(b===l)*2+(c===l)*4+(d===l)*8; if(!w) continue; const p='liquido_'+l+'_lago_';
    const u={15:['centro'],14:['rincon_arriba_izquierda'],13:['rincon_arriba_derecha'],11:['rincon_abajo_izquierda'],7:['rincon_abajo_derecha'],
      12:['orilla_arriba'],3:['orilla_abajo'],10:['orilla_izquierda'],5:['orilla_derecha'],
      8:['esquina_arriba_izquierda'],4:['esquina_arriba_derecha'],2:['esquina_abajo_izquierda'],1:['esquina_abajo_derecha'],9:['esquina_arriba_izquierda','esquina_abajo_derecha'],6:['esquina_arriba_derecha','esquina_abajo_izquierda']}[w];
    if(rio&&rio[0]===l){ if(cuenta(w)>2) rio=null; else if(u[0].startsWith('orilla_')){const s=u[0].slice(7);if(rio[1]>>SEN.indexOf(s)&1){u[0]=null;o.push('liquido_'+l+'_desembocadura_'+s)} rio=null}}
    for(const z of u) if(z) o.push(p+z);
  }
  if(rio){const E=T.E,l=rio[0];let m=rio[1]; // en la orilla del mapa el río sigue de largo
    if(cuenta(m)===1){const d=(SEN.findIndex((_,k)=>m>>k&1)+2)%4;if([j<=0,i*2+2>=E.w,j*2+2>=E.h,i<=0][d])m|=1<<d}
    const p='liquido_'+l+'_rio_',c2=cuenta(m);
    o.unshift(c2===0?'liquido_'+l+'_charco_mediano_1':c2===1?p+'final_'+bits(m)[0]:m===10?p+'recto_horizontal':m===5?p+'recto_vertical':c2===2?p+'curva_'+dosNombres(m):c2===3?p+'T_'+SEN[(SEN.findIndex((_,i)=>!(m>>i&1))+2)%4]:p+'cruz')}
  return o;
};

/* ---------- orden y luces de los objetos ---------- */
T.altura=n=>{
  if(T.TI&&T.TI[n]) return T.TI[n].z||({ter:0,cam:.1,nav:.15,pue:.2,esc:.3,alf:.4,via:.5}[T.TI[n].g]||0); if(T.X[n]) return T.X[n].z; if(T.mias[n]) return T.mias[n].z??1;
  if(/arbol_|pino_|roble_|pueblo_casa|pueblo_iglesia|pueblo_taberna|pueblo_cobertizo|pueblo_molino|con_techo|_techo$|estacion_espacial|galaxia_planeta/.test(n)) return 4;
  if(/^muro_|^mazmorra_muro|pared_|muralla|objeto_puerta|mazmorra_puerta|mazmorra_reja/.test(n)) return 3;
  if(/alfombra|camino_|rieles|rio_|^liquido|^lago_|circulo_magico|cueva_charco|cueva_lava|trampa|vacio_|cascada|ascensor|teletransp|plataforma|escotilla|tierra_arada|agujero|luz_techo|piedras_para|puente|telarana|suelo/.test(n)) return 0;
  const [w,h]=T.medida(n); return Math.max(w,h)<.62&&!/silla|taburete|barril|caja|cubo|calabaza|huesos|craneo/.test(n)?2:1;
};
const LUCES=[[/antorcha|fogata|brasero|farol|chimenea|fragua|cocina_piedra/,3.6,'255,168,84'],[/(^|_)velas?(_|$)|candelabro|lampara/,2.2,'255,190,110'],[/lava/,3.2,'255,96,34'],
 [/cristales_azules|energia_azul|holomesa|teletransp|celda_energia|reactor$|cristal_energia_azul|hongos_luminosos/,2.8,'96,176,255'],[/morado.*cristal|cristales_morados|circulo_magico|caldero_morado|bola_de_cristal|planta_alien_morada/,2.4,'186,110,255'],
 [/acido|energia_verde|caldero_verde|bidon_toxico|huevos_alien/,2.3,'130,255,96'],[/energia_roja|energia_rojo|reactor_inestable|planta_alien_roja/,2.6,'255,80,70'],[/luz_techo|lampara_/,3.6,'225,240,255']];
const luzMem={}; T.luz=n=>T.TI&&T.TI[n]?null:T.X[n]?T.X[n].luz:luzMem[n]!==undefined?luzMem[n]:(luzMem[n]=(LUCES.find(l=>l[0].test(n))||null));

/* ---------- dibujo ---------- */
const auxN=document.createElement('canvas'),auxB=document.createElement('canvas');
const polis=new Map();let poliV=-1;
function poli(x,y,R){ // hasta dónde llega la luz antes de topar con una pared
  if(!GL())return null;const k=Pincel.campos(),F=Pincel.F,M=Pincel.M;if(poliV!==k.ver||polis.E!==T.E){polis.clear();polis.E=T.E;poliV=k.ver}const id=x+','+y+','+R;let p=polis.get(id);if(p)return p;p=[];const s=(a,b)=>{const i=Math.floor((b+M)*F),j=Math.floor((a+M)*F);return i>=0&&j>=0&&i<k.h&&j<k.w&&k.luz[i*k.w+j]};
  for(let q=0;q<120;q++){const a=q/120*6.2832,c=Math.cos(a),e=Math.sin(a);let d=0;while(d<.6&&s(x+c*d,y+e*d))d+=.1;if(d>=.6)d=.1;else for(;d<R;d+=.12)if(s(x+c*d,y+e*d)){d+=.34;break}p.push([x+c*Math.min(d,R),y+e*Math.min(d,R)])}
  if(polis.size>600)polis.clear();polis.set(id,p);return p}
function luzMapa(g,W,H,v,luces,n,hay){
  const f=3,a=Math.ceil(W/f),b=Math.ceil(H/f),z=v.z/f,mez=(p,q)=>Math.round(p+(q-p)*Math.pow(n,.8));for(const c of[auxN,auxB])if(c.width!==a||c.height!==b){c.width=a;c.height=b}
  if(!n&&!hay)return;const N=auxN.getContext('2d'),B=auxB.getContext('2d');N.globalCompositeOperation='source-over';N.fillStyle=`rgb(${mez(hay?238:255,20)},${mez(hay?236:255,26)},${mez(hay?240:255,58)})`;N.fillRect(0,0,a,b);B.globalCompositeOperation='source-over';B.fillStyle='#000';B.fillRect(0,0,a,b);N.globalCompositeOperation=B.globalCompositeOperation='lighter';
  for(const l of luces){const R=l[2]*1.25,cx=(l[0]-v.x)*z,cy=(l[1]-v.y)*z,q=R*z;if(cx+q<0||cy+q<0||cx-q>a||cy-q>b)continue;const p=poli(l[0],l[1],R);
    for(const[c,al]of[[N,l[4]*(.12+.88*n)],[B,l[4]*(.09+.14*n)*(l[5]?.45:1)]]){const gr=c.createRadialGradient(cx,cy,0,cx,cy,q);for(const[t,e]of[[0,1],[.18,.78],[.42,.38],[.7,.12],[1,0]])gr.addColorStop(t,`rgba(${l[3]},${al*e})`);c.fillStyle=gr;c.beginPath();if(p)p.forEach((o,i)=>c[i?'lineTo':'moveTo']((o[0]-v.x)*z,(o[1]-v.y)*z));else c.arc(cx,cy,q,0,7);c.fill()}}
  g.save();g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';g.globalCompositeOperation='multiply';g.drawImage(auxN,0,0,a*f,b*f);g.globalCompositeOperation='lighter';g.drawImage(auxB,0,0,a*f,b*f);g.restore()}
/* v:{x,y,z}  esquina superior izquierda en casillas y píxeles por casilla */
T.dibuja=(g,W,H,v,op={})=>{
  const E=T.E,z=v.z,X=x=>Math.round((x-v.x)*z+1e-4),Y=y=>Math.round((y-v.y)*z+1e-4); let pend=0;
  g.save(); g.beginPath(); g.rect(X(0),Y(0),X(E.w)-X(0),Y(E.h)-Y(0)); g.clip();
  g.fillStyle='#0b0c0c'; g.fillRect(X(0),Y(0),X(E.w)-X(0),Y(E.h)-Y(0));
  g.imageSmoothingEnabled=true; g.imageSmoothingQuality='high';
  const x0=Math.max(0,v.x),y0=Math.max(0,v.y),x1=Math.min(E.w,v.x+W/z),y1=Math.min(E.h,v.y+H/z);
  const L=z>85?2:z>42?1:0;
  for(let b=Math.floor(y0/TROZO);b*TROZO<y1;b++)for(let a=Math.floor(x0/TROZO);a*TROZO<x1;a++){
    const c=trozo(L,a,b),p=X(a*TROZO),q=Y(b*TROZO); g.drawImage(c,p,q,X((a+1)*TROZO)-p,Y((b+1)*TROZO)-q)}
  const luces=[];
  const losa=(n,x,y,w,h,rx=0,ry=0,rw=0,rh=0,so=0)=>{const p=T.pieza(n); if(!p) return; if(!p.r.ok){pend++;return}
    const k=p.a/p.w,sx=p.x+rx*k,sy=p.y+ry*k,sw=rw?rw*k:p.a,sh=rh?rh*k:p.b,X0=X(x),Y0=Y(y),w2=X(x+w)-X0,h2=Y(y+h)-Y0;
    if(so){const s=sombra(p.r),f=s.width/p.r.w,d=z*.075; g.globalAlpha=.42; g.drawImage(s,sx*f,sy*f,sw*f,sh*f,X0+d,Y0+d,w2,h2); g.globalAlpha=1}
    else g.drawImage(p.r.bm,sx,sy,sw,sh,X0,Y0,w2,h2)};
  // líquidos
  const gl=GL();
  if(gl){for(const k in E.liq){if(k[0]!=='v'&&k[0]!=='r')continue;const w=E.liq[k],l=k[0]==='v'?w:w[0];if(l==='agua')continue;const[i,j]=k.slice(1).split(',').map(Number),x=i*2+(k[0]==='r'?1:0),y=j*2+(k[0]==='r'?1:0);if(x+5>x0&&x-5<x1&&y+5>y0&&y-5<y1)luces.push([x,y,l==='lava'?4.2:3,l==='lava'?'255,104,36':'130,255,90',l==='lava'?.5:.34,1])}}
  else if(Object.keys(E.liq).length) for(let j=Math.floor(y0/2)-1;j*2<y1;j++)for(let i=Math.floor(x0/2)-1;i*2<x1;i++) for(const n of T.losas(i,j)){
    const [w,h]=T.medida(n); losa(n,i*2+1-w/2,j*2+1-h/2,w,h); const l=T.luz(n); if(l) luces.push([i*2+1,j*2+1,l[1],l[2],.75])}
  // objetos
  const vis=[],k1={}; let k=0; for(const id in E.obj){const o=E.obj[id];k++;if(op.sin&&op.sin.has(id))continue;const [w,h]=T.med(o),R=Math.hypot(w,h)*o.s/2+.5,vt=T.comoTrazos?T.comoTrazos(o):[],kv=vt.map(v=>k1[v.n+'|'+(v.z??'')+'|'+(v.o||0)]??=k),kt=!vt.length&&T.esTira(o)?(k1[o.n+'|'+(o.z??'')+'|'+(o.o||0)]??=k):k;
    if(o.x+R<x0||o.x-R>x1||o.y+R<y0||o.y-R>y1){const l=T.luz(o.n);if(l&&(E.noche||op.region)&&o.x+6>x0&&o.x-6<x1&&o.y+6>y0&&o.y-6<y1)luces.push([o.x,o.y,l[1]*o.s,l[2],1]);continue} if(vt.length){vt.forEach((v,i)=>vis.push([v.z??T.altura(v.n),kv[i],id,v,w,h]));continue}vis.push([o.z??T.altura(o.n),kt,id,o,w,h])}
  vis.sort((a,b)=>a[0]-b[0]||(a[3].o||0)-(b[3].o||0)||a[1]-b[1]);
  const uno=q=>{const o=q[3],p=T.pieza(o.n); if(!p)return; const l=T.luz(o.n); if(l)luces.push([o.x,o.y,l[1]*Math.sqrt(o.s),l[2],1]);
    if(!p.r.ok){pend++;return} T.sello(g,p,(o.x-v.x)*z,(o.y-v.y)*z,o.r,o.s,o.f,z,q[0]>0&&!l&&!T.mias[o.n]?.sinSombra?(q[0]>3?.42:q[0]===2?.035:Math.min(.17,.07+.05*Math.min(q[4],q[5])*o.s)):0)};
  const varios=i=>{const o=vis[i][3];if(!T.esTira(o)){uno(vis[i]);return i}const l=[[o]];while(i+1<vis.length&&T.esTira(vis[i+1][3])&&vis[i+1][0]<3===vis[i][0]<3){const q=vis[++i],u=l[l.length-1];if(q[3].n===u[0].n&&q[0]===vis[i-1][0])u.push(q[3]);else l.push([q[3]])}pend+=T.pintaTiras(g,l,v,z,[W,H]);return i};
  let i=0; for(;i<vis.length&&vis[i][0]<3;i++) i=varios(i);
  // paredes
  const mu=[]; for(let y=Math.floor(y0)-1;y<y1+1;y++)for(let x=Math.floor(x0)-1;x<x1+1;x++){const m=E.muros[x+','+y]; if(m&&!(gl&&m[0]==='roca')){const t=T.muroPieza(m,x,y);if(hay(t[0]))mu.push([t,x,y,m])}}
  if(!gl) for(const [t,x,y] of mu) t.length>1?losa(t[0],x,y,1,1,t[1],t[2],1,1,1):losa(t[0],x,y,1,1,0,0,0,0,1);
  const ab=[]; for(const q of mu){if(HUECO[q[3][2]]&&/puerta|paso|ventana|roto/.test(q[0][0]))ab.push(q);else muro(q)} for(const q of ab)muro(q,1);
  function muro([t,x,y,m],abre){const e=m[0]==='seto'||m[0]==='empalizada'?1.2:1.5,q=1/e,o=(1-q)/2;
    if(abre){losa(t[0],x-(e-1)/2,y-(e-1)/2,e,e);return}
    if(t.length>1){const L=m[1]===10?x:y,n=T.P[t[0]][5]>2||T.P[t[0]][6]>2?Math.floor((4-q)/(q*1.02))+1:1,a=n>1?((L%n)+n)%n*q*1.02:o;m[1]===10?losa(t[0],x,y,1,1,a,o,q,q):losa(t[0],x,y,1,1,o,a,q,q);return}
    if(/_(curva|diagonal)_/.test(t[0])){const l='muro_'+m[0]+'_horizontal_largo_4',re=T.P[l]?l:'muro_'+m[0]+'_recto_horizontal',p=T.pieza(re);if(!p)return;if(!p.r.ok){pend++;return}
      const b=m[1],sx=b&2?1:0,sy=b&4?1:0,k=p.b,tira=(X0,Y0,an,la,u)=>{g.save();g.translate((X0-v.x)*z,(Y0-v.y)*z);g.rotate(an);g.drawImage(p.r.bm,p.x+u*k,p.y+o*k,la*q*k,q*k,-la*z/2-.5,-z/2,la*z+1,z);g.restore()};
      if(/_diagonal_/.test(t[0])){const an=Math.atan2((sy?.5:-.5),(sx?-.5:.5));tira(x+(sx?.75:.25),y+(sy?.75:.25),an,.86,(((x+y)%4)+4)%4*.7);return}
      const cx=x+sx,cy=y+sy,n=12,a0=Math.atan2(sy?-1:1,0),a1=Math.atan2(0,sx?-1:1);let d=a1-a0;while(d>Math.PI)d-=2*Math.PI;while(d<-Math.PI)d+=2*Math.PI;
      for(let i=0;i<n;i++){const a=a0+d*(i+.5)/n;tira(cx+Math.cos(a)*.5,cy+Math.sin(a)*.5,a+Math.PI/2,.785/n*1.35,i*.785/n*q)}return}
    losa(t[0],x,y,1,1,o,o,q,q)}
  for(;i<vis.length;i++) i=varios(i);
  T.huboLuces=luces.length>0;luzMapa(g,W,H,v,luces,E.noche/100,op.luz??luces.length>0);
  if(op.rejilla){g.strokeStyle='rgba(0,0,0,.26)';g.lineWidth=Math.max(1,z/70);g.beginPath();
    for(let x=Math.ceil(x0);x<=x1;x++){const p=X(x)+.5;g.moveTo(p,Y(y0));g.lineTo(p,Y(y1))} for(let y=Math.ceil(y0);y<=y1;y++){const p=Y(y)+.5;g.moveTo(X(x0),p);g.lineTo(X(x1),p)} g.stroke()}
  g.restore(); return pend;
};
T.sello=(g,p,x,y,r=0,s=1,f=0,z,so=0)=>{
  const w=p.w*s*z,h=p.h*s*z,a=r*Math.PI/180,pon=(dx,dy,m,al)=>{g.save();g.translate(x+dx,y+dy);if(a)g.rotate(a);if(f)g.scale(-1,1);if(al){const c=sombra(p.r),k=c.width/p.r.w;g.globalAlpha*=al;g.drawImage(c,p.x*k,p.y*k,p.a*k,p.b*k,-w/2-m/2,-h/2-m/2,w+m,h+m)}else g.drawImage(p.r.bm,p.x,p.y,p.a,p.b,-w/2,-h/2,w,h);g.restore()};
  if(so){const m=Math.min(.1*z,Math.min(w,h)*.16),n=so>.12?4:3;pon(0,0,m*1.3,.42);for(let i=1;i<=n;i++)pon(so*z*i/n,so*z*i/n,m*(i/n),.52/n*1.25)}
  pon(0,0,0,0)};
T.esperaTodo=async()=>{ // carga todo lo que usa el mapa
  const E=T.E,c=new Set(); const n=[...Object.values(E.obj).map(o=>o.n)];
  for(const k in E.muros){const [x,y]=k.split(',').map(Number);n.push(T.muroPieza(E.muros[k],x,y)[0])}
  for(const k in E.liq){const [i,j]=k.slice(1).split(',').map(Number);for(const a of[0,-1])for(const b of[0,-1])n.push(...T.losas(i+a,j+b))}
  if(T.comoTrazos)for(const o of Object.values(E.obj))for(const v of T.comoTrazos(o))n.push(v.n);for(const q of new Set(n)){if(T.TI&&T.TI[q]){for(const p of T.tiraCarga(q))c.add(p);continue}const p=T.pieza(q);if(p)c.add(p.r.p)}
  for(const s of new Set([E.base,...Object.values(E.suelo)])) if(s&&s!=='nada'){const r=T.imgSuelo(s);if(r)c.add(r.p)}
  c.add(T.imgSuelo('roca_de_cueva').p);if(E.base==='macizo')c.add(T.imgSuelo('cueva_oscura').p);
  for(const m of new Set(Object.values(E.muros).map(q=>q[0]))){const p=T.pieza('muro_'+m+'_horizontal_largo_4')||T.pieza('muro_'+m+'_recto_horizontal');if(p)c.add(p.r.p)}
  await Promise.all(c);
};

/* ---------- herramientas de construcción ---------- */
const dentro=(x,y)=>x>=0&&y>=0&&x<T.E.w&&y<T.E.h;
const DX=[0,1,0,-1],DY=[-1,0,1,0];
T.une=(x,y,X,Y,mat,esq)=>{ // une dos casillas vecinas con pared
  const d=[0,1,2,3].find(d=>x+DX[d]===X&&y+DY[d]===Y); if(d===undefined) return;
  for(const [a,b,e] of [[x,y,d],[X,Y,(d+2)%4]]){ if(!dentro(a,b))continue; const k=a+','+b,v=T.E.muros[k]; const m=(v?v[1]:0)|1<<e; let va=v?v[2]:''; if(!va||'cd'.includes(va))va=esq||(v?va:''); pon('muros',k,[mat,m,va||''])}
};
T.quitaMuro=(x,y)=>{const v=T.E.muros[x+','+y]; if(!v) return; pon('muros',x+','+y,null);
  for(let d=0;d<4;d++) if(v[1]>>d&1){const k=(x+DX[d])+','+(y+DY[d]),q=T.E.muros[k]; if(q){const m=q[1]&~(1<<(d+2)%4); pon('muros',k,m?[q[0],m,q[2]]:null)}}};
T.paso=(a,b)=>{ // camino de casillas vecinas entre dos puntos
  const o=[a.slice()];let [x,y]=a;const dx=Math.abs(b[0]-x),dy=Math.abs(b[1]-y),sx=Math.sign(b[0]-x),sy=Math.sign(b[1]-y);let ix=0,iy=0;
  while(ix<dx||iy<dy){ if((1+2*ix)*dy<(1+2*iy)*dx){x+=sx;ix++}else{y+=sy;iy++} o.push([x,y])} return o;};
T.linea=(pts,mat,esq,cerrar)=>{ const q=pts.map(p=>[Math.floor(+p[0]),Math.floor(+p[1])]); if(cerrar)q.push(q[0]); if(q.length===1){pon('muros',q[0]+'',[mat,0,'']);return}
  for(let i=1;i<q.length;i++){const c=T.paso(q[i-1],q[i]);for(let j=1;j<c.length;j++)T.une(...c[j-1],...c[j],mat,esq)}};
T.sala=(x,y,w,h,mat,esq,suelo)=>{ x=Math.floor(x);y=Math.floor(y);w=Math.max(2,Math.round(w));h=Math.max(2,Math.round(h));
  if(suelo) T.sueloRect(x+.5,y+.5,w-1,h-1,suelo);
  T.linea([[x,y],[x+w-1,y],[x+w-1,y+h-1],[x,y+h-1]],mat,esq,true)};
T.hueco=(x,y,t)=>{const k=Math.floor(x)+','+Math.floor(y),v=T.E.muros[k]; if(!v) return 'no hay pared en '+k; if(v[1]!==10&&v[1]!==5) return 'la pared en '+k+' no es recta';
  if(t&&!hay('muro_'+v[0]+'_'+HUECO[t]+'_horizontal')) return 'el material '+v[0]+' no trae '+HUECO[t]; pon('muros',k,[v[0],v[1],t||'']); return ''};
T.sueloRect=(x,y,w,h,n,redondo)=>{const E=T.E,a=Math.round(x*2),b=Math.round(y*2),c=Math.round(w*2),d=Math.round(h*2),v=n===E.base?null:n;
  for(let j=Math.max(0,b);j<Math.min(E.h*2,b+d);j++)for(let i=Math.max(0,a);i<Math.min(E.w*2,a+c);i++){ if(redondo){const u=(i+.5-a)/c*2-1,q=(j+.5-b)/d*2-1;if(u*u+q*q>1)continue} pon('suelo',j*1000+i,v)}};
T.lago=(x,y,w,h,l)=>{const n=Math.max(1,Math.round(w/2)),m=Math.max(1,Math.round(h/2)),a=Math.round((x+1)/2),b=Math.round((y+1)/2); // vértices de losa
  for(let j=0;j<m;j++)for(let i=0;i<n;i++) if(((i+.5)/n*2-1)**2+((j+.5)/m*2-1)**2<=1.1) pon('liq','v'+(a+i)+','+(b+j),l)};
T.boca=(i,j)=>{ // un río que termina en la esquina de un lago: abre la desembocadura
  const q=T.E.liq,r=q['r'+i+','+j]; if(!r||cuenta(r[1])!==1) return; const e=[[i,j],[i+1,j],[i,j+1],[i+1,j+1]],w=e.map(c=>q['v'+c]===r[0]);
  if(!w.some(Boolean)||w.filter(Boolean).length>2) return; const d=(SEN.findIndex((_,k)=>r[1]>>k&1)+2)%4;
  for(const k of [[0,1],[1,3],[2,3],[0,2]][d]) pon('liq','v'+e[k],r[0]); for(const k of [[2,3],[0,2],[0,1],[1,3]][d]) pon('liq','v'+e[k],null)};
T.uneRio=(i,j,I,J,l)=>{const d=[0,1,2,3].find(d=>i+DX[d]===I&&j+DY[d]===J);if(d===undefined)return;
  for(const [a,b,e] of [[i,j,d],[I,J,(d+2)%4]]){const k='r'+a+','+b,v=T.E.liq[k];pon('liq',k,[l,(v?v[1]:0)|1<<e])}};
T.rio=(pts,l)=>{const q=pts.map(p=>[Math.floor(p[0]/2),Math.floor(p[1]/2)]); if(q.length===1) pon('liq','r'+q[0],[l,0]);
  for(let i=1;i<q.length;i++){const c=T.paso(q[i-1],q[i]);for(let j=1;j<c.length;j++)T.uneRio(...c[j-1],...c[j],l)} if(!GL()){T.boca(...q[0]);T.boca(...q[q.length-1])}};
T.quitaLiq=(x,y)=>{const q=T.E.liq; pon('liq','v'+Math.round(x/2)+','+Math.round(y/2),null); const i=Math.floor(x/2),j=Math.floor(y/2),v=q['r'+i+','+j];
  if(v){pon('liq','r'+i+','+j,null);for(let d=0;d<4;d++)if(v[1]>>d&1){const k='r'+(i+DX[d])+','+(j+DY[d]),w=q[k];if(w){const m=w[1]&~(1<<(d+2)%4);pon('liq',k,m?[w[0],m]:null)}}}};
let cont=0; T.idNuevo=()=>Date.now().toString(36)+(cont++).toString(36)+Math.random().toString(36).slice(2,4);
const red=v=>Math.round(v*100)/100;
T.pone=(n,x,y,o={})=>{const id=T.idNuevo(),q={n,x:red(x),y:red(y),r:red(((+o.r||0)%360+360)%360),s:red(Math.min(6,Math.max(.1,+o.s||1)))}; if(o.f)q.f=1; if(o.z!=null&&isFinite(o.z))q.z=+o.z; pon('obj',id,q); return id};

/* ---------- acciones en texto (las usa Claude) ---------- */
const sinT=s=>String(s).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').trim().replace(/[\s-]+/g,'_');
T.sinT=sinT;
T.busca=n=>{ n=sinT(n); if(hay(n))return n; const ks=Object.keys(T.P).filter(k=>!T.X[k]?.viejo),ig=ks.find(k=>k.toLowerCase()===n); if(ig)return ig; const e=ks.filter(k=>{const q=k.toLowerCase();return q.endsWith('_'+n)||q.endsWith('_'+n+'_real')}); if(e.length)return e[0];
  const t=n.split('_').filter(q=>q.length>2),c=ks.filter(k=>!/^(muro|liquido)_/.test(k)&&t.every(q=>k.toLowerCase().includes(q))); return c.length?c.sort((a,b)=>a.length-b.length)[0]:null};
T.buscaSuelo=n=>{n=sinT(n).replace(/^suelo_/,'');if(n==='nada'||n==='vacio')return'nada';if(/maciz/.test(n))return'macizo';if(T.S[n]||T.mias[n])return n;return Object.keys(T.S).find(k=>k.includes(n)||n.includes(k))||null};
T.materiales=()=>[...new Set(Object.keys(T.P).filter(n=>n.startsWith('muro_')&&n.endsWith('_cruz')).map(n=>n.slice(5,-5)))];
const TH={puerta:'p',puerta_cerrada:'p',paso:'a',paso_abierto:'a',ventana:'v',roto:'r',muro:'',pared:''},TE={recta:'',curva:'c',curvas:'c',corte:'d',diagonal:'d',cortada:'d'};
T.aplica=(ac)=>{ const mal=[]; let ok=0; const E=T.E,num=(...v)=>v.map(Number).every(isFinite);
  const mat=m=>{m=sinT(m||'piedra');const l=T.materiales();return l.includes(m)?m:l.find(q=>q.includes(m)||m.includes(q))||'piedra'};
  const liq=l=>LIQ.includes(sinT(l))?sinT(l):'agua';
  for(const a of Array.isArray(ac)?ac.slice(0,900):[]){ try{ let e='';
    switch(a.a){
      case'suelo':{const n=T.buscaSuelo(a.n);if(!n){e='suelo desconocido: '+a.n;break}if(!num(a.x,a.y,a.w,a.h)){e='medidas';break}T.sueloRect(+a.x,+a.y,+a.w,+a.h,n,a.forma==='circulo');break}
      case'sala':{if(!num(a.x,a.y,a.w,a.h)){e='medidas';break}T.sala(+a.x,+a.y,+a.w,+a.h,mat(a.m),TE[a.esquinas]||'',a.suelo?T.buscaSuelo(a.suelo):null);
        for(const [k,t] of [['puertas','p'],['pasos','a'],['ventanas','v']])for(const p of a[k]||[]){const r=T.hueco(p[0],p[1],t);if(r)mal.push(r)}break}
      case'muro':T.linea(a.puntos,mat(a.m),TE[a.esquinas]||'',!!a.cerrar);break;
      case'hueco':e=T.hueco(+a.x,+a.y,TH[sinT(a.tipo)]??'p');break;
      case'lago':T.lago(+a.x,+a.y,+a.w,+a.h,liq(a.l));break;
      case'rio':T.rio(a.puntos,liq(a.l));break;
      case'poner':{const n=T.busca(a.n);if(!n){e='no existe la pieza '+a.n;break}if(!num(a.x,a.y)){e='posición';break}T.pone(n,+a.x,+a.y,a);break}
      case'trazo':{const n=T.buscaTira(a.n);if(!n){e='no existe el trazo '+a.n;break}const P=(a.puntos||[]).filter(p=>Array.isArray(p)&&num(p[0],p[1]));if(P.length<2){e='faltan puntos';break}T.ponTrazo(n,P,{recta:!a.libre,cerrar:!!a.cerrar,an:Math.min(4,Math.max(.25,+a.ancho||1)),suelto:1});break}
      case'esparcir':{const ns=(Array.isArray(a.n)?a.n:[a.n]).map(T.busca).filter(Boolean);if(!ns.length){e='piezas desconocidas';break}T.esparce(ns,+a.x,+a.y,+a.w,+a.h,Math.min(300,+a.cantidad||8),+a.s||1);break}
      case'cambiar':{const o=E.obj[a.id];if(!o){e='no existe el objeto '+a.id;break}const q={...o};for(const k of['x','y','r','s','z','f'])if(a[k]!=null&&isFinite(a[k]))q[k]=red(+a[k]);if(a.n&&!o.p){const n=T.busca(a.n);if(n)q.n=n}pon('obj',a.id,q);break}
      case'quitar':pon('obj',a.id,null);break;
      case'borrar':T.borra(+a.x,+a.y,+a.w,+a.h,a.capas);break;
      case'noche':E.noche=Math.min(100,Math.max(0,+a.v||0));T.sucio.add('meta');break;
      case'base':{const n=T.buscaSuelo(a.n);if(n){E.base=n;T.sucio.add('meta');T.limpiaSuelo()}break}
      default:e='acción desconocida: '+a.a}
    if(e)mal.push(e);else ok++;
  }catch(x){mal.push(String(x&&x.message||x))} } return{ok,mal}};
T.ocupada=(x,y)=>{const E=T.E;if(GL())return Pincel.mojado(x,y)>60||Pincel.solido(x,y)>40;if(E.muros[Math.floor(x)+','+Math.floor(y)])return true;return T.losas(Math.floor(x/2),Math.floor(y/2)).length>0};
T.esparce=(ns,x,y,w,h,c,s)=>{const E=T.E,oc=Object.values(E.obj).filter(o=>T.esTira(o)).flatMap(o=>{const W=T.linea2(o).W*o.s/2;return T.trazoMapa(o).filter((_,i)=>i%8===0).map(p=>[p[0],p[1],W])}).concat(Object.values(E.obj).filter(o=>!o.p&&(o.z??T.altura(o.n))>0).map(o=>{const m=T.medida(o.n);return[o.x,o.y,Math.max(...m)*o.s*.47]}));
  for(let i=0,t=0;i<c&&t<c*30;t++){const n=ns[Math.random()*ns.length|0],px=x+Math.random()*w,py=y+Math.random()*h,e=s*(.8+Math.random()*.4),R=Math.max(...T.medida(n))*e*.47;
    if(px<0||py<0||px>E.w||py>E.h||T.ocupada(px,py)||oc.some(o=>Math.hypot(o[0]-px,o[1]-py)<o[2]+R))continue;T.pone(n,px,py,{r:Math.random()*360,s:e});oc.push([px,py,R]);i++}};
T.borra=(x,y,w,h,capas)=>{const E=T.E,q=c=>!capas||!capas.length||capas.includes(c);
  if(q('objetos'))for(const id in E.obj){const o=E.obj[id];if(T.esTira(o)){T.cortaTira(id,(a,b)=>a>=x&&a<=x+w&&b>=y&&b<=y+h);continue}if(o.x>=x&&o.x<=x+w&&o.y>=y&&o.y<=y+h)pon('obj',id,null)}
  if(q('paredes'))for(let j=Math.floor(y);j<y+h;j++)for(let i=Math.floor(x);i<x+w;i++)T.quitaMuro(i,j);
  if(q('liquidos')){for(let j=Math.floor(y);j<=y+h;j++)for(let i=Math.floor(x);i<=x+w;i++)T.quitaLiq(i,j)}
  if(q('suelo'))for(let j=Math.max(0,Math.round(y*2));j<Math.min(E.h*2,(y+h)*2);j++)for(let i=Math.max(0,Math.round(x*2));i<Math.min(E.w*2,(x+w)*2);i++)pon('suelo',j*1000+i,null)};
T.plano=()=>{const E=T.E,o=[];for(let y=0;y<E.h;y++){let l='';for(let x=0;x<E.w;x++){const m=E.muros[x+','+y];l+=m?(m[2]==='p'?'D':m[2]==='a'?'A':m[2]==='v'?'V':m[2]==='r'?'R':'#'):T.losas(Math.floor(x/2),Math.floor(y/2)).length?'~':(E.suelo[(y*2+1)*1000+x*2+1]?',':'.')}o.push(l)}return o.join('\n')};

/* ---------- guardar compacto ---------- */
T.empaca=c=>{const E=T.E;
  if(c==='suelo'){const pal=[],f=[];for(let y=0;y<E.h*2;y++){let r='',u=-1,n=0;const saca=()=>{if(n)r+=(u<0?'':u.toString(36))+'.'+n+' '};for(let x=0;x<E.w*2;x++){const v=E.suelo[y*1000+x];let i=-1;if(v){i=pal.indexOf(v);if(i<0)i=pal.push(v)-1}if(i===u)n++;else{saca();u=i;n=1}}saca();f.push(r.trim())}return{pal,f}}
  if(c==='obj'){const d={};for(const k in E.obj){const o=E.obj[k];d[k]=[o.n,o.x,o.y,o.r||0,o.s||1,o.f||0,o.z??null,o.o||0,...(o.p?[o.t||'',o.p]:o.t?[o.t]:[])]}return{d}}
  return{d:E[c]}};
T.abreCapa=(c,j)=>{const o={}; if(!j)return o;
  if(c==='suelo'){(j.f||[]).forEach((r,y)=>{let x=0;for(const t of String(r).split(' ')){if(!t)continue;const [a,n]=t.split('.');if(a!==''){const v=(j.pal||[])[parseInt(a,36)];for(let i=0;i<+n;i++)o[y*1000+x+i]=v}x+=+n}});return o}
  if(c==='obj'){for(const k in j.d||{}){const a=j.d[k];if(!Array.isArray(a)||!isFinite(a[1])||!isFinite(a[2]))continue;const q={n:String(a[0]),x:+a[1],y:+a[2],r:+a[3]||0,s:+a[4]||1};if(a[5])q.f=1;if(a[6]!=null)q.z=+a[6];if(a[7])q.o=+a[7];if('ldtm'.includes(a[8]||'-'))q.t=a[8];if(Array.isArray(a[9])&&a[9].length>4&&a[9].length%2===1&&a[9].every(Number.isFinite))q.p=a[9].slice();else if(/^tira_/.test(q.n))continue;o[k]=q}return o}
  for(const k in j.d||{})o[k]=Array.isArray(j.d[k])?[...j.d[k]]:j.d[k]; return o};
T.fundir=(c,base,rem)=>{ // mezcla lo que llegó con lo que aún no se guardó
  const loc=T.E[c],ks=new Set([...Object.keys(loc),...Object.keys(rem)]);let n=0;
  for(const k of ks){const l=loc[k]??null,b=base[k]??null,r=rem[k]??null;if(igual(l,r)||!igual(l,b))continue;if(r===null)delete loc[k];else loc[k]=r;n++;mancha(c,k,l==='macizo'||r==='macizo')}return n};
T.igual=igual;
/* ---------- para la mesa virtual: muros, puertas y luces en casillas ---------- */
const simple=(p,e)=>{if(p.length<3)return p;let m=0,k=0;const [a,b]=p[0],[c,d]=p[p.length-1],L=Math.hypot(c-a,d-b);for(let i=1;i<p.length-1;i++){const q=L<1e-6?Math.hypot(p[i][0]-a,p[i][1]-b):Math.abs((c-a)*(b-p[i][1])-(a-p[i][0])*(d-b))/L;if(q>m){m=q;k=i}}return m>e?[...simple(p.slice(0,k+1),e).slice(0,-1),...simple(p.slice(k),e)]:[p[0],p[p.length-1]]};
/* Qué es cada pieza al jugar: muro (tapa vista y paso), tope (no se pasa), dificil, agua, puente, puerta, tronco, plano o libre */
const TIPO=[['puente',/^puente|puente_cueva|puente_de_roca|piedras_para_cruzar/],['agua',/^rio_|cascada|lago_agua|cueva_charco|^liquido_agua/],['dificil',/lava|^liquido_acido/],
 ['libre',/^muro_.*(paso|roto)|puerta_abierta|puerta_con_puente|alfombra|camino|rieles|circulo|trampa|silla|taburete|(^|_)velas?(_|$)|antorcha|luz_|plataforma|ascensor|escotilla|teletransp|escalera|galaxia_planeta|estacion_espacial|satelite|cueva_entrada|^flores_real|helecho|escudo|robot_|cadenas|saco_dormir/],
 ['tope',/^muro_.*ventana|barrera|reja/],['puerta',/^muro_.*puerta|puerta_cerrada|objeto_puerta/],['tronco',/^(arbol|pino|roble)_/],
 ['muro',/^muro_|mazmorra_muro|cueva_pared|muralla|castillo_torre|torreon|pueblo_(casa|iglesia|taberna|cobertizo|molino)|con_techo|casa_domo/],
 ['tope',/pozo|fuente|columna$|estatua|trono|chimenea|cocina_|librero|estante|armario|carreta|catapulta|contenedor|nave_|tanque|deslizador|moto_|reactor|generador|sarcofago|altar|consola|casilleros|barra_|telar$|muela|vagoneta|fragua|capsula|tienda_campana|pabellon|jaula|panel_solar|antena|holomesa|torreta|puesto_|cerca|piedras_grupo|brasero|espejo|armadura|caldero|asteroide|pacas|lena_apilada|veta_|terminal/],
 ['dificil',/cultivo_|piedra|escombros|arbusto|cristal|hongos|estalagmita|tocon|tronco|barril|caja|mesa|escritorio|cama|litera|camilla|baul|cofre|comoda|pesebre|tina_|banco|ataud|tumba|telarana|esqueleto|huesos|monton_de_oro|sillon|ancla|huevos_alien|planta_alien|restos|cables|tuberia|fogata|agujero|libros_tirados|yunque|bote_|columna_rota|bidon/]];
const tipoMem={};
T.tipo=n=>{if(T.TI&&T.TI[n])return T.TI[n].paso;if(T.PLANOS&&T.PLANOS[n])return'plano';if(T.X[n])return T.X[n].paso;if(T.mias[n])return'libre';return tipoMem[n]||(tipoMem[n]=(TIPO.find(t=>t[1].test(n))||['libre'])[0])};
const FORZ={l:'libre',d:'dificil',t:'tope',m:'muro'};
/* líneas de nivel de una función sobre una malla; cerradas o abiertas en el borde del mapa */
const RES=5;
function curvas(val,W,H,iso,pt,tol,area){
  const sig=new Map(),cl=q=>Math.round(q[0]*1e4)+','+Math.round(q[1]*1e4),une=(a,b)=>{const A=cl(a),B=cl(b);if(A===B)return;for(const[u,v,q]of[[A,B,a],[B,A,b]]){if(!sig.has(u))sig.set(u,{p:q,v:[]});sig.get(u).v.push(v)}};
  for(let j=0;j<H-1;j++)for(let i=0;i<W-1;i++){const v=[val[j*W+i],val[j*W+i+1],val[(j+1)*W+i+1],val[(j+1)*W+i]],c=v.map(q=>q>iso),n=c[0]+c[1]+c[2]+c[3];if(!n||n===4)continue;const P=[[i,j],[i+1,j],[i+1,j+1],[i,j+1]],co=[];for(let e=0;e<4;e++){const f=(e+1)%4;if(c[e]!==c[f]){const t=(iso-v[e])/(v[f]-v[e]);co.push(pt(P[e][0]+(P[f][0]-P[e][0])*t,P[e][1]+(P[f][1]-P[e][1])*t))}}
    if(co.length===4&&!c[0])une(co[0],co[1]),une(co[2],co[3]);else if(co.length===4)une(co[1],co[2]),une(co[3],co[0]);else if(co.length===2)une(co[0],co[1])}
  const us=new Set(),out=[],recorre=ini=>{const l=[sig.get(ini).p];us.add(ini);let a=ini;for(;;){const s=sig.get(a).v.find(q=>!us.has(q));if(!s){if(l.length>3&&sig.get(a).v.includes(ini))l.push(l[0]);break}us.add(s);l.push(sig.get(s).p);a=s}return l};
  for(const[q,o]of sig)if(!us.has(q)&&o.v.length===1)out.push(recorre(q));for(const q of sig.keys())if(!us.has(q))out.push(recorre(q));
  const fin=[];for(const l of out){const ce=l.length>3&&l[0]===l[l.length-1];if(ce){let a=0;for(let i=1;i<l.length;i++)a+=l[i-1][0]*l[i][1]-l[i][0]*l[i-1][1];if(Math.abs(a)/2<area)continue}else{let L=0;for(let i=1;i<l.length;i++)L+=Math.hypot(l[i][0]-l[i-1][0],l[i][1]-l[i-1][1]);if(L<.5)continue}
    const m=l.length>>1;fin.push(ce?[...simple(l.slice(0,m+1),tol).slice(0,-1),...simple(l.slice(m),tol)]:simple(l,tol))}return fin}
const enPoli=(p,x,y)=>{let r=false;for(let i=0,j=p.length-1;i<p.length;j=i++)if(p[i][1]>y!==p[j][1]>y&&x<(p[j][0]-p[i][0])*(y-p[i][1])/(p[j][1]-p[i][1])+p[i][0])r=!r;return r};
const huecos=L=>L.map((p,i)=>({p,h:L.filter((q,j)=>j!==i&&enPoli(q,p[0][0]+1e-4,p[0][1]+1e-4)).length%2===1}));
/* paredes sueltas de la paleta: su nombre dice por dónde van */
const LADO={arriba:[0,-1],derecha:[1,0],abajo:[0,1],izquierda:[-1,0]};
T.muroSuelto=n=>{const m=/^muro_(?:nave_oscura|[a-z]+?)_(.+)$/.exec(n);if(!m)return null;const q=m[1],D=[[0,-1],[1,0],[0,1],[-1,0]],h=k=>D[k].map(v=>v*.5);let r;
  if(r=/^(recto|puerta_cerrada|paso_abierto|ventana|roto)_(horizontal|vertical)$/.exec(q)){const p=r[2]==='horizontal'?[[-.5,0],[.5,0]]:[[0,-.5],[0,.5]];return r[1]==='recto'?[['wall',p]]:r[1]==='puerta_cerrada'?[['door',p]]:r[1]==='ventana'?[['limit',p]]:[]}
  if(r=/^(horizontal|vertical)_largo_(\d)$/.exec(q)){const l=+r[2]/2;return[['wall',r[1]==='horizontal'?[[-l,0],[l,0]]:[[0,-l],[0,l]]]]}
  if(q==='cruz')return[['wall',[h(3),h(1)]],['wall',[h(0),h(2)]]];if(q==='pilar')return[['wall',[[-.16,-.16],[.16,.16]]],['wall',[[.16,-.16],[-.16,.16]]]];
  if(r=/^final_(\w+)$/.exec(q)){const d=LADO[r[1]];return d&&[['wall',[[0,0],[d[0]*.5,d[1]*.5]]]]}
  if(r=/^T_(\w+)$/.exec(q)){const d=LADO[r[1]];return d&&[['wall',d[0]?[h(0),h(2)]:[h(3),h(1)]],['wall',[[0,0],[d[0]*.5,d[1]*.5]]]]}
  if(r=/^(esquina|curva_grande|curva|diagonal)_(arriba|abajo)_(izquierda|derecha)$/.exec(q)){const v=LADO[r[2]][1],w=LADO[r[3]][0];if(r[1]==='esquina')return[['wall',[[0,v*.5],[0,0],[w*.5,0]]]];if(r[1]==='diagonal')return[['wall',[[0,v*.5],[w*.5,0]]]];
    const g=r[1]==='curva_grande',c=g?1:.5,R=g?1.5:.5,n=g?6:3,p=[];for(let i=0;i<=n;i++){const a=i/n*Math.PI/2;p.push([w*c-w*Math.cos(a)*R,v*c-v*Math.sin(a)*R])}return[['wall',p]]}
  return null};
const aSeg=(x,y,a,b)=>{const dx=b[0]-a[0],dy=b[1]-a[1],l=dx*dx+dy*dy,t=l?Math.min(1,Math.max(0,((x-a[0])*dx+(y-a[1])*dy)/l)):0,X=a[0]+dx*t,Y=a[1]+dy*t;return[Math.hypot(x-X,y-Y),X,Y]};
/* une tramos que se tocan en una sola línea seguida */
function encadena(L){const cl=q=>Math.round(q[0]*200)+','+Math.round(q[1]*200),nu=new Map(),ap=(p,i)=>{for(const q of[p[0],p[p.length-1]]){const k=cl(q);if(!nu.has(k))nu.set(k,[]);nu.get(k).push(i)}};L.forEach(ap);const us=new Set(),out=[];
  for(let i=0;i<L.length;i++){if(us.has(i))continue;us.add(i);let p=L[i].slice();for(const fin of[1,0]){for(;;){const q=fin?p[p.length-1]:p[0],c=nu.get(cl(q))||[];if(c.length!==2)break;const j=c.find(z=>!us.has(z));if(j===undefined)break;us.add(j);let r=L[j].slice();if(cl(r[0])!==cl(q))r.reverse();if(fin)p=p.concat(r.slice(1));else p=r.slice(1).reverse().concat(p)}}out.push(p)}
  return out.map(p=>{const o=[p[0]];for(let i=1;i<p.length-1;i++){const a=o[o.length-1],b=p[i],c=p[i+1];if(Math.abs((b[0]-a[0])*(c[1]-b[1])-(b[1]-a[1])*(c[0]-b[0]))>1e-4)o.push(b)}o.push(p[p.length-1]);return o})}
/* quita picos y dientes chicos */
function alisa(p,ce){for(let v=0;v<3;v++){let hubo=false;for(let i=ce?0:1;i<p.length-1&&p.length>4;i++){const a=p[i?i-1:p.length-2],b=p[i],c=p[i+1],u=[a[0]-b[0],a[1]-b[1]],w=[c[0]-b[0],c[1]-b[1]],lu=Math.hypot(...u),lw=Math.hypot(...w);if(!lu||!lw)continue;const co=(u[0]*w[0]+u[1]*w[1])/lu/lw;if(co>.45&&Math.min(lu,lw)<.95||Math.min(lu,lw)<.22&&co>-.75){p.splice(i,1);if(ce&&i===0)p[p.length-1]=p[0];hubo=true;i--;if(i<0)i=ce?-1:0}}if(!hubo)break}return p}
const largo=p=>{let L=0;for(let i=1;i<p.length;i++)L+=Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]);return L};
T.paraMesa=(op={})=>{const SL=op.sueltos||new Set(),E=T.E,mu=[],tra=[],R=v=>Math.round(v*1000)/1000,P2=typeof Pincel!=='undefined';let abiertos=0; // tra: paredes, puertas y ventanas como tramos
  const W=E.w*RES+2,H=E.h*RES+2,lim=(a,b)=>Math.min(b,Math.max(0,a)),pt=(i,j)=>[lim((i-.5)/RES,E.w),lim((j-.5)/RES,E.h)],malla=fn=>{const v=new Float32Array(W*H);for(let j=1;j<H-1;j++)for(let i=1;i<W-1;i++)v[j*W+i]=fn((i-.5)/RES,(j-.5)/RES);return v};
  /* 1. paredes construidas por casillas */
  for(const k in E.muros){const [mat,m,va]=E.muros[k];if(mat==='roca')continue;const [x,y]=k.split(',').map(Number),cx=x+.5,cy=y+.5,b=[0,1,2,3].filter(d=>m>>d&1),l=d=>[cx+DX[d]*.5,cy+DY[d]*.5];
    if(b.length===2&&(b[1]-b[0])!==2&&(va==='c'||va==='d')){const A=l(b[0]),B=l(b[1]);if(va==='d')tra.push({k:'wall',p:[A,B]});else{const o=[cx+(DX[b[0]]+DX[b[1]])*.5,cy+(DY[b[0]]+DY[b[1]])*.5],q=[];let a0=Math.atan2(A[1]-o[1],A[0]-o[0]),d=Math.atan2(B[1]-o[1],B[0]-o[0])-a0;while(d>Math.PI)d-=2*Math.PI;while(d<-Math.PI)d+=2*Math.PI;for(let i=0;i<=3;i++)q.push(i===0?A:i===3?B:[o[0]+Math.cos(a0+d*i/3)*.5,o[1]+Math.sin(a0+d*i/3)*.5]);tra.push({k:'wall',p:q})}continue}
    if((m===5||m===10)&&va&&'pvar'.includes(va)&&hay('muro_'+mat+'_'+HUECO[va]+'_horizontal')){if(va==='p'||va==='v')tra.push({k:va==='p'?'door':'limit',p:[l(b[0]),l(b[1])]});continue}
    if(!b.length)tra.push({k:'wall',p:[[cx-.16,cy-.16],[cx+.16,cy+.16]]},{k:'wall',p:[[cx+.16,cy-.16],[cx-.16,cy+.16]]});for(const d of b)tra.push({k:'wall',p:[[cx,cy],l(d)]})}
  /* 2. piezas: qué es cada una y qué parte del mapa tapa */
  const lc=document.createElement('canvas'),lg=lc.getContext('2d',{willReadFrequently:true}),ob=[],pu=[],ex=[],tl={};
  const abi=o=>T.comoTrazos&&T.tipo(o.n)==='abismo'&&!o.p?T.comoTrazos(o):[];for(const[id,o]of Object.entries(E.obj).flatMap(([id,o])=>{const v=abi(o);return v.length?v.map(q=>[id,q]):[[id,o]]})){const su=!o.t&&T.muroSuelto(o.n),t0=o.t&&FORZ[o.t]||(su?'suelto':T.tipo(o.n)),ab=t0==='abismo',t=ab?'tope':t0,ti=T.esTira(o);if(t==='libre'&&!o.t&&(ti?T.tiraDef(o.n).abre:/escalera|rampa/.test(o.n))){if(ti)ex.push(...T.pedazos(o));else{const[w,h]=T.medida(o.n),a=(o.r||0)*Math.PI/180,c=Math.cos(a)*o.s,s=Math.sin(a)*o.s;ex.push([[-.5,-.5],[.5,-.5],[.5,.5],[-.5,.5]].map(q=>[o.x+q[0]*w*c-q[1]*h*s,o.y+q[0]*w*s+q[1]*h*c]))}}if(t==='libre')continue;if(SL.has(id)&&!ti&&(t==='casco'&&T.X[o.n]?.borde||t==='puente'||t==='suelto'||t==='plano'||t==='puerta')){tl[id]=t==='suelto'||t==='plano'?'muro':t;if(t!=='puente')continue}if(ti&&t!=='casco'){const d=T.tiraDef(o.n);if(t==='puente'){pu.push(...T.pedazos(o,.86));continue}if(t==='muro'||d.linea&&t==='tope'){tra.push({k:t==='muro'?'wall':'limit',p:T.simpleTrazo(T.trazoMapa(o),.05)});continue}}const[w0,h0]=T.med(o),w=w0*o.s,h=h0*o.s,a=(o.r||0)*Math.PI/180,co=Math.cos(a),si=Math.sin(a),gl=(x,y)=>{x*=o.s;y*=o.s;if(o.f)x=-x;return[o.x+x*co-y*si,o.y+x*si+y*co]};
    if(t==='suelto'){for(const[k,p]of su)tra.push({k,p:p.map(q=>gl(...q))});continue}
    if(t==='plano'){for(const[k,p]of T.PLANOS[o.n])tra.push({k,p:p.map(q=>gl(...q))});continue}
    if(t==='casco'&&(ti||T.X[o.n]?.borde)){ // barco: la borda no se cruza salvo por una plancha; adentro se camina sobre cubierta
      const ls=ti?[T.bordaMapa(o)]:T.X[o.n].borde.map(l=>l.map(q=>gl(...q))),pi=ti?T.bordaMapa(o):(T.X[o.n].piso||[]).map(q=>gl(...q));if(pi.length>3){const p=[...pi,pi[0]];p.casco=1;pu.push(p)}
      const c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d',{willReadFrequently:true});g.setTransform(RES,0,0,RES,1,1);g.lineWidth=.34;g.lineJoin='round';g.strokeStyle='#fff';for(const l of ls){g.beginPath();l.forEach((q,i)=>g[i?'lineTo':'moveTo'](q[0],q[1]));g.stroke()}const d=g.getImageData(0,0,W,H).data,ix=[],al=[];for(let j=1;j<H-1;j++)for(let i=1;i<W-1;i++){const a=d[(j*W+i)*4+3];if(a>=20){ix.push(j*W+i);al.push(a/255)}}if(ix.length)ob.push({id,t:'tope',auto:false,ab:true,tr:false,ix,al,sl:false});continue}
    if(t==='puerta'){tra.push({k:'door',p:w>=h?[gl(-w0/2,0),gl(w0/2,0)]:[gl(0,-h0/2),gl(0,h0/2)]});continue}
    if(t==='puente'&&T.X[o.n]?.pol){const q=T.X[o.n].pol.map(q=>gl(q[0]*w0,q[1]*h0));pu.push([...q,q[0]]);continue}
    if(t==='puente'){const q=[[-.5,-.42],[.5,-.42],[.5,.42],[-.5,.42],[-.5,-.42]].map(q=>gl(w0>=h0?q[0]*w0:q[1]*w0,w0>=h0?q[1]*h0:q[0]*h0));q.sl=SL.has(id);pu.push(q);continue}
    if(t==='dificil'&&!o.t&&Math.max(w,h)<.5)continue;
    const Rr=Math.hypot(w,h)/2+.3,i0=Math.max(0,Math.floor((o.x-Rr)*RES)),j0=Math.max(0,Math.floor((o.y-Rr)*RES)),i1=Math.min(W,Math.ceil((o.x+Rr)*RES)+2),j1=Math.min(H,Math.ceil((o.y+Rr)*RES)+2),bw=i1-i0,bh=j1-j0;if(bw<1||bh<1)continue;if(lc.width<bw)lc.width=bw;if(lc.height<bh)lc.height=bh;lg.setTransform(1,0,0,1,0,0);lg.clearRect(0,0,bw,bh);lg.setTransform(RES,0,0,RES,1-i0,1-j0);lg.translate(o.x,o.y);lg.rotate(a);if(o.f)lg.scale(-1,1);lg.fillStyle='#fff';lg.imageSmoothingQuality='high';const p=T.pieza(o.n);
    if(ti){const c=T.linea2(o);lg.lineJoin='round';lg.lineCap='butt';lg.strokeStyle='#fff';const ep=T.tiraDef(o.n).ep||.94,fi=T.puntasUnidas(o),N=c.L.length-1;for(let i=0;i<N;i+=4){const b=Math.min(N,i+5);lg.beginPath();for(let k=Math.max(0,i-1);k<=b;k++)lg.lineTo(c.L[k][0]*o.s,c.L[k][1]*o.s);if(o.red)lg.lineCap='round';lg.lineWidth=Math.max(.3,T.anchoTrazo(o,c.L[Math.min(N,i+2)][2],fi)*o.s*ep);lg.stroke()}}else if(t==='tronco'){lg.beginPath();lg.arc(0,0,Math.max(.3,Math.max(w,h)*.1),0,7);lg.fill()}else if(T.X[o.n]?.pol){lg.beginPath();T.X[o.n].pol.forEach((q,i)=>lg[i?'lineTo':'moveTo'](q[0]*w,q[1]*h));lg.closePath();lg.lineWidth=.22;lg.strokeStyle='#fff';lg.fill();lg.stroke()}else if(!p||!p.r.ok||Math.min(w,h)<.5)lg.fillRect(-Math.max(w*.94,.34)/2,-Math.max(h*.94,.34)/2,Math.max(w*.94,.34),Math.max(h*.94,.34));else lg.drawImage(p.r.bm,p.x,p.y,p.a,p.b,-w/2,-h/2,w,h);
    const d=lg.getImageData(0,0,bw,bh).data,ix=[],al=[];for(let j=0;j<bh;j++)for(let i=0;i<bw;i++){const q=(j*bw+i)*4,I=i+i0,J=j+j0;if(d[q+3]<20||I<1||J<1||I>=W-1||J>=H-1||t==='agua'&&d[q+2]<d[q]*1.08)continue;ix.push(J*W+I);al.push(d[q+3]/255)}
    if(ix.length)ob.push({id,t:t==='tronco'?'tope':t,auto:!o.t&&!ab&&!ti,ab:ab||ti&&t==='tope',tr:t==='tronco',ix,al,sl:SL.has(id)})}
  const junta=(t,v)=>{for(const q of ob)if(q.t===t&&!q.sl){v=v||new Float32Array(W*H);q.ix.forEach((k,i)=>{if(q.al[i]>v[k])v[k]=q.al[i]})}return v};
  // un puente abre el paso sobre un abismo
  let abre=null;if((pu.length||ex.length)&&ob.some(q=>q.ab)){const c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d',{willReadFrequently:true});g.setTransform(RES,0,0,RES,1,1);g.fillStyle='#fff';for(const q of[...pu.filter(q=>!q.casco),...ex]){g.beginPath();q.forEach((z,i)=>g[i?'lineTo':'moveTo'](z[0],z[1]));g.fill()}const d=g.getImageData(0,0,W,H).data;abre=new Uint8Array(W*H);for(let k=0;k<W*H;k++)abre[k]=d[k*4+3]>90?1:0;for(const q of ob)if(q.ab)q.al=q.al.map((a,i)=>abre[q.ix[i]]?0:a)}
  /* 3. la roca natural, suavizada */
  let ro=null;if(P2&&Pincel.campos().hayRoca){ro=new Float32Array(W*H);for(let j=0;j<H;j++)for(let i=0;i<W;i++)ro[j*W+i]=Math.max(-1,Math.min(1,Pincel.piedra(lim((i-.5)/RES,E.w),lim((j-.5)/RES,E.h))));
    for(let v=0;v<2;v++){const q=ro.slice();for(let j=0;j<H;j++)for(let i=0;i<W;i++){let s=0,n=0;for(let b=-1;b<=1;b++)for(let a=-1;a<=1;a++){const I=i+a,J=j+b;if(I<0||J<0||I>=W||J>=H)continue;const k=(a?1:2)*(b?1:2);s+=q[J*W+I]*k;n+=k}ro[j*W+i]=s/n}}
    const cerca=(x,y,d)=>{let m=[9,0,0];for(const s of tra)for(let i=0;i+1<s.p.length;i++){const a=s.p[i],b=s.p[i+1];if(x<Math.min(a[0],b[0])-d||x>Math.max(a[0],b[0])+d||y<Math.min(a[1],b[1])-d||y>Math.max(a[1],b[1])+d)continue;const q=aSeg(x,y,a,b);if(q[0]<m[0])m=q}return m};
    for(const c of curvas(ro,W,H,.16,pt,.03,.5)){const ce=c.length>3&&c[0]===c[c.length-1];
      // donde ya hay una pared construida manda la pared: se corta el borde de la roca y se amarra a ella
      const fi=[];for(let i=0;i<c.length;i++){fi.push(c[i]);if(i+1<c.length){const L=Math.hypot(c[i+1][0]-c[i][0],c[i+1][1]-c[i][1]),n=Math.floor(L/.25);for(let q=1;q<n;q++)fi.push([c[i][0]+(c[i+1][0]-c[i][0])*q/n,c[i][1]+(c[i+1][1]-c[i][1])*q/n])}}
      const ma=fi.map(q=>tra.length?cerca(q[0],q[1],.7)[0]<.62:false);let tro=[];if(!ma.includes(true))tro=[{p:fi,ce}];else{let a=ce?ma.indexOf(true):0,cu=null;const n=fi.length;for(let q=0;q<n;q++){const k=ce?(a+q)%(n-1):q;if(ce&&q===n-1)break;if(ma[k]){if(cu)tro.push(cu);cu=null}else{cu=cu||{p:[]};cu.p.push(fi[k])}}if(cu)tro.push(cu)}
      for(const t of tro){if(t.p.length<2)continue;let p=t.p;if(!t.ce&&ma.includes(true)){for(const f of[0,1]){const q=f?p[p.length-1]:p[0],z=cerca(q[0],q[1],1.1);if(z[0]<1.05){f?p.push([z[1],z[2]]):p.unshift([z[1],z[2]])}}}
        const orl=q=>q[0]<.02||q[1]<.02||q[0]>E.w-.02||q[1]>E.h-.02;if(!t.ce&&largo(p)<(orl(p[0])&&orl(p[p.length-1])?4:1.2))continue;
        const m=p.length>>1;p=alisa(t.ce?[...simple(p.slice(0,m+1),.13).slice(0,-1),...simple(p.slice(m),.13)]:simple(p,.13),t.ce);if(p.length>1)mu.push({k:'wall',p,roca:1})}}}
  /* 4. coser: tramos seguidos en una línea, y puntas sueltas pegadas a la pared más cercana */
  for(const k of['wall','limit'])for(const p of encadena(tra.filter(t=>t.k===k).map(t=>t.p)))mu.push({k,p,li:1});for(const t of tra)if(t.k==='door')mu.push({k:'door',p:t.p,li:1});
  const ln=mu.filter(m=>m.li||m.roca);for(const m of ln){if(m.k==='door')continue;for(const f of[0,1]){const q=f?m.p[m.p.length-1]:m.p[0],otra=f?m.p[0]:m.p[m.p.length-1];if(m.p.length>2&&Math.hypot(q[0]-otra[0],q[1]-otra[1])<.02)continue;let b=null;for(const o of ln)for(let i=0;i+1<o.p.length;i++){if(o===m&&(f?i>m.p.length-4:i<3))continue;const z=aSeg(q[0],q[1],o.p[i],o.p[i+1]);if(!b||z[0]<b[0])b=z}
      if(b&&b[0]>.004&&b[0]<.36){const d=b[0],e=[b[1]+(b[1]-q[0])/d*.03,b[2]+(b[2]-q[1])/d*.03];f?m.p.push(e):m.p.unshift(e)}}}
  /* 5. que se pueda jugar: nada tapa una puerta ni deja un lugar encerrado */
  const pa=new Uint8Array(W*H);{const c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d',{willReadFrequently:true});g.setTransform(RES,0,0,RES,1,1);g.lineWidth=.42;g.strokeStyle='#fff';g.lineCap='round';for(const m of mu)if(m.k!=='door'){g.beginPath();m.p.forEach((q,i)=>g[i?'lineTo':'moveTo'](q[0],q[1]));g.stroke()}const d=g.getImageData(0,0,W,H).data,mm=junta('muro');for(let k=0;k<W*H;k++)pa[k]=d[k*4+3]>90||ro&&ro[k]>.16||mm&&mm[k]>.5?1:0;for(let i=0;i<W;i++)pa[i]=pa[(H-1)*W+i]=1;for(let j=0;j<H;j++)pa[j*W]=pa[j*W+W-1]=1;
    // el vano de cada puerta y paso siempre queda libre
    for(const m of mu)if(m.k==='door'){const[a,b]=[m.p[0],m.p[m.p.length-1]],L=Math.hypot(b[0]-a[0],b[1]-a[1])||1,nx=-(b[1]-a[1])/L,ny=(b[0]-a[0])/L,z=new Set();for(let u=.12;u<=.88;u+=.05)for(let v=-.6;v<=.6;v+=.1){const x=a[0]+(b[0]-a[0])*u+nx*v,y=a[1]+(b[1]-a[1])*u+ny*v,k=Math.round(y*RES+.5)*W+Math.round(x*RES+.5);z.add(k);if(Math.abs(v)<.25&&k>0&&k<W*H)pa[k]=0}for(const q of ob)if(q.t==='tope'&&q.auto&&q.ix.some(k=>z.has(k))){q.t='dificil';abiertos++}}
    const zo=(bl)=>{const id=new Int32Array(W*H).fill(-1),ta=[];const st=[];for(let s=0;s<W*H;s++){if(bl[s]||id[s]>=0)continue;let n=0;const me=ta.length;st.push(s);id[s]=me;while(st.length){const k=st.pop();n++;for(const o of[k-1,k+1,k-W,k+W])if(!bl[o]&&id[o]<0){id[o]=me;st.push(o)}}ta.push(n)}return{id,ta}};
    const A=zo(pa),to=ob.filter(q=>q.t==='tope');if(to.length)for(let v=0;v<30;v++){const bl=pa.slice();for(const q of to)if(q.t==='tope')q.ix.forEach((k,i)=>{if(q.al[i]>.5)bl[k]=1});const B=zo(bl),gr=new Map();B.ta.forEach((n,b)=>{});const pri=new Map();for(let k=0;k<W*H;k++)if(B.id[k]>=0){const a=A.id[k],b=B.id[k];if(a<0)continue;if(!pri.has(b))pri.set(b,a)}for(const[b,a]of pri){if(B.ta[b]<RES*RES*1.5)continue;if(!gr.has(a))gr.set(a,[]);gr.get(a).push(b)}
      let hecho=false;for(const[,l]of gr){if(l.length<2)continue;l.sort((x,y)=>B.ta[y]-B.ta[x]);const me=l[l.length-1];let mejor=null;for(const q of to){if(q.t!=='tope'||!q.auto)continue;let t1=false,t2=false;for(const k of q.ix)for(const o of[k-2,k+2,k-2*W,k+2*W,k-1,k+1,k-W,k+W]){const b=B.id[o];if(b===undefined||b<0)continue;if(b===me)t1=true;else if(l.includes(b))t2=true}if(t1&&t2&&(!mejor||q.ix.length<mejor.ix.length))mejor=q}
        if(mejor){mejor.t='dificil';abiertos++;hecho=true;break}}if(!hecho)break}}
  /* 6. manchas: obstáculos, agua y terreno difícil */
  const zona=(v,k,iso,tol,area)=>{if(!v)return;const L=curvas(v,W,H,iso,pt,tol,area).filter(p=>p.length>3);for(const q of huecos(L))mu.push({k,p:q.p,...(q.h&&k!=='wall'&&k!=='limit'?{h:1}:{})})},hayL=l=>{for(const k in E.liq){const w=E.liq[k];if((k[0]==='v'?w:w[0])===l)return true}return false},limpia=v=>{if(v)for(let k=0;k<v.length;k++){if(ro&&ro[k]>.05)v[k]=Math.min(v[k],Math.max(0,.5-(ro[k]-.05)*2))}return v},orilla=(ch,v)=>{const m=malla((x,y)=>Math.min(1,Math.max(0,.5+Pincel.orilla(x,y,ch)*1.2)));if(v)for(let i=0;i<m.length;i++)m[i]=Math.max(m[i],v[i]);return m};
  zona(junta('muro'),'wall',.5,.12,.1);zona(limpia(junta('tope')),'limit',.5,.1,.06);
  let ag=junta('agua');if(P2&&hayL('agua'))ag=orilla(0,ag);zona(limpia(ag),'water',.5,.12,.25);
  let di=junta('dificil');if(P2&&hayL('lava'))di=orilla(1,di);if(P2&&hayL('acido'))di=orilla(2,di);zona(limpia(di),'rough',.5,.12,.08);
  for(const p of pu){if(p.sl)continue;let n=0;for(let j=1;j<H-1;j+=2)for(let i=1;i<W-1;i+=2)if((ag&&ag[j*W+i]>.5||di&&di[j*W+i]>.5)&&enPoli(p,(i-.5)/RES,(j-.5)/RES))n++;if(n>2)mu.push({k:'water',p,h:1,b:1,...(p.casco?{c:1}:{})})}
  const lu=[];for(const k in E.liq){const w=E.liq[k],l=k[0]==='v'?w:w[0];if(l==='agua')continue;const [i,j]=k.slice(1).split(',').map(Number),x=i*2+(k[0]==='r'?1:0),y=j*2+(k[0]==='r'?1:0),r=l==='lava'?5:3.5;if(x<0||y<0||x>E.w||y>E.h||lu.some(q=>q[3]&&Math.hypot(q[0]-x,q[1]-y)<2.9))continue;lu.push([x,y,r,1])}
  for(const id in E.obj){if(SL.has(id))continue;const o=E.obj[id],l=T.luz(o.n);if(!l||/lava|acido/.test(o.n))continue;const r=l[1]*1.35*Math.sqrt(o.s);if(lu.some(q=>!q[3]&&q[2]>=r*.95&&Math.hypot(q[0]-o.x,q[1]-o.y)<.9))continue;lu.push([o.x,o.y,r])}
  const sal=[];for(const m of mu)for(let i=0;i<(m.k==='wall'?m.p.length-1:1);i+=60)sal.push({k:m.k,p:(m.k==='wall'?m.p.slice(i,i+61):m.p).map(q=>[R(lim(q[0],E.w)),R(lim(q[1],E.h))]),...(m.h?{h:1}:{}),...(m.b?{b:1}:{}),...(m.c?{c:1}:{}),...(m.li&&m.k==='limit'?{v:1}:{})});
  const tipos=tl;for(const q of ob)if(q.sl)tipos[q.id]=q.t;return{muros:sal,abiertos,sueltos:SL.size?listaSueltos(SL,tipos,lu):[],luces:lu.slice(0,60).map(l=>[R(l[0]),R(l[1]),R(l[2])])}};
/* ---------- objetos que llegan sueltos a la mesa ---------- */
const FIJO=/^(muro_|liquido|lago_|edificio_|cultivo_(?!calabaza_suelta|pacas|espanta)|cueva_(?!vagoneta)|mazmorra_muro)|pueblo_(casa|iglesia|taberna|cobertizo|molino|fuente|pozo|fragua)|arbol|pino_|roble_|arbusto|flores_real|helecho|hierba_|camino|cascada|puente|puerta|reja|barrera|escaleras|columna(?!_rota)|muralla|castillo_torre|chimenea|cocina_|barra_|tuberia|cables|panel_solar|antena|reactor|generador|domo|estacion|nodriza|tocon|tronco|telarana|cadenas|ventilador|_techo|luz_|agujero|(^|_)rio_|junco|nenufar/;
T.movil=n=>{if(T.TI&&T.TI[n])return false;if(T.X[n])return T.X[n].mueve;const m=T.mias[n];if(m)return m.tipo!=='suelo';const z=T.altura(n);return z>0&&z<3&&!FIJO.test(n)&&!(T.PLANOS&&T.PLANOS[n])};
const sobreO=(o,x,y)=>{const[w,h]=T.medida(o.n),a=-(o.r||0)*Math.PI/180,dx=x-o.x,dy=y-o.y;return Math.abs(dx*Math.cos(a)-dy*Math.sin(a))<=w*o.s/2&&Math.abs(dx*Math.sin(a)+dy*Math.cos(a))<=h*o.s/2};
/* barcos: lo que va a bordo se mueve con ellos */
T.esBarco=n=>{const x=T.X[n];return !!x&&!x.viejo&&!!(x.borde||x.flota)};
const aLocal=(o,x,y)=>{const a=-(o.r||0)*Math.PI/180,dx=(x-o.x)/o.s,dy=(y-o.y)/o.s,u=dx*Math.cos(a)-dy*Math.sin(a);return[o.f?-u:u,dx*Math.sin(a)+dy*Math.cos(a)]};
const APAREJO=/^barco_(jarcia|baupres|foque|vela|farol|bandera|gallardete|cabeza_dragon|escudos|cana_de_timon|galeon_p|carabela_p)/;
T.aBordo=(b,o)=>{const x=T.X[b.n],q=aLocal(b,o.x,o.y),[w,h]=T.medida(b.n),ex=o.n==='barco_estela'||APAREJO.test(o.n);if(x.piso?enPoli(x.piso,q[0],q[1]):Math.abs(q[0])<=w/2&&Math.abs(q[1])<=h/2)return true;if(!ex)return false;
  if(o.n!=='barco_estela'){const e=1.2/b.s;return Math.abs(q[0])<=w/2+e&&Math.abs(q[1])<=h/2+e}
  const[ew,eh]=T.medida(o.n),a=(o.r||0)*Math.PI/180,c=Math.cos(a)*o.s,g=Math.sin(a)*o.s,e=.8/b.s;for(const[u,v]of[[-.5,-.4],[-.5,0],[-.5,.4],[0,0],[.5,-.4],[.5,0],[.5,.4]]){const p=aLocal(b,o.x+u*ew*c-v*eh*g,o.y+u*ew*g+v*eh*c);if(Math.abs(p[0])<=w/2+e&&Math.abs(p[1])<=h/2+e)return true}return false};
T.tripula=()=>{const E=T.E,B=[],r=new Map(),ar=o=>{const[w,h]=T.medida(o.n);return w*h*o.s*o.s};for(const id in E.obj){const o=E.obj[id];if(!o.p&&T.esBarco(o.n))B.push([id,o,ar(o)])}if(!B.length)return r;B.sort((a,b)=>a[2]-b[2]);for(const id in E.obj){const o=E.obj[id],bo=!o.p&&T.esBarco(o.n),a=bo?ar(o):0;for(const[k,b,A]of B){if(k===id||bo&&A<=a*1.6)continue;if(T.aBordo(b,o)){r.set(id,k);break}}}return r};
T.conCarga=ids=>{const t=T.tripula(),r=new Set();for(let v=0;v<6;v++){let n=0;for(const[o,b]of t)if((ids.has(b)||r.has(b))&&!ids.has(o)&&!r.has(o)){r.add(o);n++}if(!n)break}return r};
T.sueltas=(max=280)=>{const E=T.E,L=[],techo=[],tr=T.tripula(),fijo=[],hayB=Object.values(E.obj).some(o=>!o.p&&T.esBarco(o.n)),dentro=o=>o.x>0&&o.y>0&&o.x<E.w&&o.y<E.h;for(const id in E.obj){const o=E.obj[id],z=o.z??T.altura(o.n);if(!o.p&&dentro(o)&&(T.esBarco(o.n)||tr.has(id)||hayB&&/^(barco_plancha|astro_rampa)$/.test(o.n)))fijo.push(id);else if(z>=3&&!o.p&&!/^muro_|puerta|reja/.test(o.n)&&!T.movil(o.n))techo.push(o);else if(T.movil(o.n)&&dentro(o))L.push([id,o])}
  const q=L.filter(([,o])=>!techo.some(t=>sobreO(t,o.x,o.y))),v=n=>/cofre|baul/.test(n)?3:/piedra_real|roca|escombro/.test(n)?0:1,m=Math.max(0,max-fijo.length);if(q.length>m)q.sort((a,b)=>v(b[1].n)-v(a[1].n)||T.medida(b[1].n)[0]*b[1].s-T.medida(a[1].n)[0]*a[1].s);return new Set([...fijo,...q.slice(0,m).map(a=>a[0])])};
const conMem=new Map();
function contorno(n){if(conMem.has(n))return conMem.get(n);const p=T.pieza(n),[w,h]=T.medida(n),C=26,W=Math.max(6,Math.round(C*Math.min(1,w/h)))+2,H=Math.max(6,Math.round(C*Math.min(1,h/w)))+2;let r=[[-.47,-.47],[.47,-.47],[.47,.47],[-.47,.47]];
  if(p&&p.r.ok){const c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d',{willReadFrequently:true});g.imageSmoothingQuality='high';g.drawImage(p.r.bm,p.x,p.y,p.a,p.b,1,1,W-2,H-2);const d=g.getImageData(0,0,W,H).data,v=new Float32Array(W*H);for(let k=0;k<v.length;k++)v[k]=d[k*4+3]/255;for(let i=0;i<W;i++)v[i]=v[(H-1)*W+i]=0;for(let j=0;j<H;j++)v[j*W]=v[j*W+W-1]=0;
    let me=null,ma=0;for(const q of curvas(v,W,H,.5,(i,j)=>[(i-.5)/(W-2)-.5,(j-.5)/(H-2)-.5],.035,.02)){let a=0;for(let i=0,j=q.length-1;i<q.length;j=i++)a+=q[j][0]*q[i][1]-q[i][0]*q[j][1];if(Math.abs(a)>ma&&q[0]===q[q.length-1]){ma=Math.abs(a);me=q}}if(me&&ma/2>.12)r=me.slice(0,-1).slice(0,40);conMem.set(n,r)}return r}
const margen=n=>{const[w,h]=T.medida(n);return Math.max(.03,Math.min(.14,Math.min(w,h)*.2))};
const nomSuelto=n=>{if(T.X[n])return T.X[n].nombre.slice(0,40);const m=T.mias[n];if(m)return String(m.nombre).slice(0,40);if(/cofre/.test(n))return/tesoro/.test(n)?'Cofre con tesoro':'Cofre';const t=n.replace(/^(objeto|cosa|mazmorra|castillo|pueblo|galaxia|cueva|cultivo)_/,'').replace(/_real(_\d+)?$/,'').replace(/_(horizontal|vertical|al_reves)/g,'').replace(/_/g,' ').replace(/\bbaul\b/,'baúl').replace(/\blena\b/,'leña');return t[0].toUpperCase()+t.slice(1)};
const ABRE=n=>/cofre_cerrado|objeto_baul/.test(n)&&T.P['mazmorra_cofre_tesoro']?'mazmorra_cofre_tesoro':null;
/* un dibujo por pieza (y otro si va al revés); la mesa los guarda y no los vuelve a subir */
T.claveSuelto=(n,f,noche)=>n+(/-\d+\./.test(T.X[n]?.archivo||'')?'-'+/-(\d+)\./.exec(T.X[n].archivo)[1]:'')+(f?'|r':'')+(noche?'|n'+noche:'')+'|2';
T.dibujoSuelto=(n,f,noche)=>{const p=T.pieza(n);if(!p||!p.r.ok)return null;const[w,h]=T.medida(n),m=margen(n),W=w+2*m,H=h+2*m,k=T.esBarco(n)||Object.values(T.X).some(x=>x.velas&&x.velas.n===n)?Math.min(100,2300/Math.max(W,H)):Math.min(130,Math.max(48,430/Math.max(W,H))),c=document.createElement('canvas');c.width=Math.max(2,Math.round(W*k));c.height=Math.max(2,Math.round(H*k));const g=c.getContext('2d');g.imageSmoothingQuality='high';
  T.sello(g,p,c.width/2,c.height/2,0,1,f?1:0,k,T.luz(n)||T.mias[n]?.sinSombra?0:Math.min(.09,m*.5));if(noche){g.globalCompositeOperation='source-atop';g.fillStyle=`rgba(14,20,48,${noche/100*.72})`;g.fillRect(0,0,c.width,c.height)}return c};
function listaSueltos(SL,tipos,lu){const E=T.E,R=v=>Math.round(v*1000)/1000;let k=0;const l=[];for(const id in E.obj){k++;if(SL.has(id)){const o=E.obj[id];l.push([o.z??T.altura(o.n),o.o||0,k,id,o])}}l.sort((a,b)=>a[0]-b[0]||a[1]-b[1]||a[2]-b[2]);const tr=T.tripula(),sal=[],gr=[],lz=lu.slice();
  for(const[z,,,id,o]of l){const[w,h]=T.medida(o.n),m=margen(o.n),W=w+2*m,H=h+2*m,area=w*h*o.s*o.s,peq=Math.max(w,h)*o.s<.75&&z>=1;let e=null;if(peq)for(let i=gr.length-1;i>=0&&!e;i--)if(gr[i][2]>area*1.6&&sobreO(gr[i][1],o.x,o.y))e=gr[i][0];if(!peq||!e)gr.push([id,o,area]);const bq=tr.get(id);if(bq&&SL.has(bq)&&(!e||tr.get(e)!==bq))e=bq;
    const t=tipos[id],q=T.luz(o.n);let lt=0;if(q){const r=q[1]*1.35*Math.sqrt(o.s);if(!lz.some(a=>!a[3]&&a[2]>=r*.95&&Math.hypot(a[0]-o.x,a[1]-o.y)<.9)&&lz.length<60){lt=R(r);lz.push([o.x,o.y,r])}}
    const a=ABRE(o.n);let ab=null;if(a){const[aw,ah]=T.medida(a),am=margen(a),kk=w/aw;ab={n:a,w:R((aw+2*am)*kk/W),h:R((ah+2*am)*kk/H)}}
    const X=T.X[o.n],sg=o.f?-1:1,ca={};if(X&&X.anim)ca.an={...X.anim,W:R(W),n:E.noche||0,fl:o.f?1:0};if(t==='casco'){ca.bo=X.borde.map(l=>simple(l,.03).flatMap(p=>[R(sg*p[0]/W),R(p[1]/H)]));ca.pi=simple(X.piso,.03).map(p=>[R(sg*p[0]/W),R(p[1]/H)])}if(T.esBarco(o.n)){ca.bar=1;const es=X.estela;if(es)ca.es={t:es.t,c:es.c,ag:es.ag,m:es.m.map(q=>[R(sg*q[0]/W),R(q[1]/H),R(q[2]/W)])}}if(bq&&SL.has(bq))ca.bq=bq;if(X&&X.velas&&T.P[X.velas.n]){const v=X.velas,[vw,vh]=T.medida(v.n),vm=margen(v.n);ca.vel={n:v.n,w:R((vw+2*vm)/W),h:R((vh+2*vm)/H),x:R(sg*v.ox/W),y:R(v.oy/H),pa:v.palos.map(p=>o.f?[R(-(p[0]+p[1])/W),R(p[1]/W),1]:[R(p[0]/W),R(p[1]/W),0])}}
    sal.push({...ca,i:id,n:o.n,f:o.f?1:0,nm:nomSuelto(o.n),x:R(o.x),y:R(o.y),r:o.r||0,w:R(W*o.s),h:R(H*o.s),lt,cq:t==='casco'?'barco':t==='puente'?'puente':t==='tope'||t==='muro'?'limit':t==='dificil'?'rough':null,pol:t?contorno(o.n).map(p=>[R((o.f?-1:1)*p[0]*w/W),R(p[1]*h/H)]):[],e,peq,ab})}
  return sal}
if(typeof window!=='undefined')window.T=T;
