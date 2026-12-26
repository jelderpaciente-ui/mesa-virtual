{
const $=i=>document.getElementById(i), el=(t,p={},...h)=>{const e=Object.assign(document.createElement(t),p);e.append(...h);return e};
const cv=$('c'),cs=$('c2'),mesa=$('mesa'),g=cv.getContext('2d'),gs=cs.getContext('2d');
let dpr=1,V={x:0,y:0,z:40},her='sel',rejilla=true,iman=false,sucia=true,zona=null,marca=false;
const O={pieza:null,mat:'piedra',modoM:'sala',suelo:'madera',modoS:'pin',tira:'tira_rieles',modoT:'mano',liq:'agua',modoL:'lago'};
let sel=new Set(),pun=null,db=null,assets=null,downloads=null,sample=null,mapas=[],actual=null;
const lee=(k,d)=>{try{return localStorage.getItem('taller.'+k)??d}catch{return d}},pone=(k,v)=>{try{localStorage.setItem('taller.'+k,v)}catch{}};
const PRE=/^(objeto|cosa|galaxia|castillo|mazmorra|pueblo|cueva|cultivo|edificio_vacio|edificio|liquido|muro|lago)_/;
const TIL={pequeno:'pequeño',pequena:'pequeña',arana:'araña',rinon:'riñón',otono:'otoño',lena:'leña',telarana:'telaraña',bano:'baño',sueno:'sueño',rio:'río',craneo:'cráneo',baul:'baúl',sillon:'sillón',acido:'ácido',arbol:'árbol',pocion:'poción',jarron:'jarrón',carcel:'cárcel',salon:'salón',buho:'búho',futon:'futón',magico:'mágico',medica:'médica',energia:'energía',tuberia:'tubería',vagon:'vagón',marmol:'mármol',cana:'caña',maiz:'maíz',monton:'montón',oceanico:'oceánico',selvatico:'selvático',volcanico:'volcánico',toxico:'tóxico',adoquin:'adoquín',espantapajaros:'espantapájaros',botiquin:'botiquín',satelite:'satélite',cabana:'cabaña',desertico:'desértico'};
const lindo=n=>{if(T.TI[n])return T.TI[n].nombre;if(T.X[n])return T.X[n].nombre;if(n==="macizo")return"Roca maciza";const s=n.replace(PRE,'').replace(/_real/,'').split('_').map(p=>TIL[p]||p).join(' ');return s[0].toUpperCase()+s.slice(1)};

/* ---- avisos y diálogos ---- */
let tav; const avisa=(t,ms=4500)=>{$('avi').textContent=t;$('avi').hidden=false;clearTimeout(tav);tav=setTimeout(()=>$('avi').hidden=true,ms)};
const pregunta=(t,p,{si='Sí',texto}={})=>new Promise(r=>{const d=$('dq');$('dqt').textContent=t;$('dqp').textContent=p;$('dqs').textContent=si;$('dqi').hidden=texto==null;$('dqi').value=texto??'';let ok=false;
  $('dqs').onclick=()=>{ok=true;d.close()};d.onclose=()=>r(ok?(texto==null?true:$('dqi').value.trim()):null);d.showModal();if(texto!=null)$('dqi').select()});
document.querySelectorAll('[data-cierra]').forEach(b=>b.onclick=()=>b.closest('dialog').close());

/* ---- vista ---- */
const pinta=()=>{sucia=2},pintaV=()=>{sucia=Math.max(+sucia,1)}; // 2: todo; 1: solo se movió la vista o cambió algo puntual
let verZ=false,zon=null,tz;const calcZ=()=>{clearTimeout(tz);if(verZ&&T.E)tz=setTimeout(()=>{T.esperaTodo().then(()=>{if(!verZ)return;zon=T.paraMesa().muros;encima()})},220)};
let tC=0;T.alCargar=()=>{if(costo<40)pinta();else if(!tC)tC=setTimeout(()=>{tC=0;pinta()},220)};
const aMapa=(e)=>{const r=mesa.getBoundingClientRect();return[(e.clientX-r.left)*dpr/V.z+V.x,(e.clientY-r.top)*dpr/V.z+V.y]};
const talla=()=>{dpr=Math.min(2,devicePixelRatio||1);const w=mesa.clientWidth,h=mesa.clientHeight;for(const c of[cv,cs]){c.width=Math.max(1,w*dpr);c.height=Math.max(1,h*dpr)}pinta()};
const roMesa=new ResizeObserver(()=>{const v=cv.width<2;talla();if(v)encuadra()});roMesa.observe(mesa);
const encuadra=()=>{const E=T.E;if(!E)return;V.z=Math.max(4,Math.min(cv.width/(E.w+1),cv.height/(E.h+1)));V.x=E.w/2-cv.width/2/V.z;V.y=E.h/2-cv.height/2/V.z;pinta()};
const acerca=(f,px,py)=>{const z=Math.min(320,Math.max(5,V.z*f)),k=V.z/z;V.x+=px/V.z*(1-k);V.y+=py/V.z*(1-k);V.z=z;pintaV()};
let tPend=0;
/* cv guarda lo ya dibujado: al pasear se corre y se pinta solo la orilla nueva; al acercar se estira y se repasa al parar */
const FON='#091b19',cA=document.createElement('canvas'),cB=document.createElement('canvas');let hecho=null,fija=null,tQ=0,costo=0;
const region=(px,py,pw,ph)=>{const h=hecho,m=4;px=Math.floor(px);py=Math.floor(py);const x1=Math.min(h.W,Math.ceil(px+pw)),y1=Math.min(h.H,Math.ceil(py+ph));px=Math.max(0,px);py=Math.max(0,py);pw=x1-px;ph=y1-py;if(pw<=0||ph<=0)return;
  const w=pw+2*m,k=ph+2*m;if(cA.width<w||cA.height<k){cA.width=Math.max(cA.width,w);cA.height=Math.max(cA.height,k)}const a=cA.getContext('2d');a.setTransform(1,0,0,1,0,0);a.save();a.beginPath();a.rect(0,0,w,k);a.clip();a.fillStyle=FON;a.fillRect(0,0,w,k);
  T.dibuja(a,w,k,{x:(h.ox+px-m)/h.z,y:(h.oy+py-m)/h.z,z:h.z},{rejilla:h.rej,region:1,luz:h.luz});a.restore();if(T.huboLuces&&!h.luz)h.mal=1;g.drawImage(cA,m,m,pw,ph,px,py,pw,ph)};
const parcial=()=>{const h=hecho,W=cv.width,H=cv.height,z=V.z,ox=Math.round(V.x*z),oy=Math.round(V.y*z),t=T.tocado;if(!h||h.E!==T.E||h.W!==W||h.H!==H)return false;
  if(z!==h.z||fija){if(t.l.length||costo<14)return false;if(!fija){cB.width=W;cB.height=H;cB.getContext('2d').drawImage(cv,0,0);fija={ox:h.ox,oy:h.oy,z:h.z}}
    const k=z/fija.z;if(k<.3||k>4)return false;g.fillStyle=FON;g.fillRect(0,0,W,H);g.imageSmoothingQuality='low';g.drawImage(cB,fija.ox*k-ox,fija.oy*k-oy,W*k,H*k);clearTimeout(tQ);tQ=setTimeout(pinta,130);return true}
  if(h.rej!==(rejilla&&z>9))return false;const dx=ox-h.ox,dy=oy-h.oy;if(Math.abs(dx)>W*.6||Math.abs(dy)>H*.6)return false;
  const R=[];for(const q of t.l){const r=[Math.max(0,q[0]*z-ox-2),Math.max(0,q[1]*z-oy-2),Math.min(W,q[2]*z-ox+2),Math.min(H,q[3]*z-oy+2)];if(r[2]<=r[0]||r[3]<=r[1])continue;for(let i=0;i<R.length;i++){const p=R[i];if(p[0]<r[2]&&p[2]>r[0]&&p[1]<r[3]&&p[3]>r[1]){r[0]=Math.min(r[0],p[0]);r[1]=Math.min(r[1],p[1]);r[2]=Math.max(r[2],p[2]);r[3]=Math.max(r[3],p[3]);R.splice(i,1);i=-1}}R.push(r)}
  if(R.reduce((a,r)=>a+(r[2]-r[0])*(r[3]-r[1]),0)>W*H*.6)return false;h.ox=ox;h.oy=oy;
  if(dx||dy){g.drawImage(cv,-dx,-dy);if(dx)region(dx>0?W-dx:0,0,Math.abs(dx),H);if(dy)region(0,dy>0?H-dy:0,W,Math.abs(dy))}
  for(const r of R)region(r[0],r[1],r[2]-r[0],r[3]-r[1]);if(h.mal)return false;if(h.luz&&(dx||dy||R.length)||t.trazo){clearTimeout(tQ);tQ=setTimeout(pinta,350)}return true};
const cuadro=()=>{requestAnimationFrame(cuadro);if(!sucia||!T.E)return;const todo=sucia>1;sucia=0;g.setTransform(1,0,0,1,0,0);
  if(todo||!parcial()){const t0=performance.now(),z=V.z,ox=Math.round(V.x*z),oy=Math.round(V.y*z),rej=rejilla&&z>9;clearTimeout(tQ);fija=null;g.fillStyle=FON;g.fillRect(0,0,cv.width,cv.height);
    T.dibuja(g,cv.width,cv.height,{x:ox/z,y:oy/z,z},{rejilla:rej});hecho={E:T.E,W:cv.width,H:cv.height,ox,oy,z,rej,luz:T.huboLuces};costo=costo*.5+(performance.now()-t0)*.5}
  T.tocado={l:[]};encima()};
const caja=(x,y,w,h,c,rell)=>{const X=(x-V.x)*V.z,Y=(y-V.y)*V.z;gs.strokeStyle=c;gs.lineWidth=2*dpr;if(rell){gs.fillStyle=rell;gs.fillRect(X,Y,w*V.z,h*V.z)}gs.strokeRect(X,Y,w*V.z,h*V.z)};
const cont=(o)=>{const[w,h]=T.med(o);return[w*o.s,h*o.s]};
const COZ={wall:['#ff8a3d'],door:['#4dd0ff'],limit:['#ff4fd8','rgba(255,79,216,.16)'],water:['#6fc0ff','rgba(58,150,255,.34)'],rough:['#e8aa5a','rgba(214,142,50,.36)']};
function pintaZonas(){gs.lineJoin=gs.lineCap='round';const tr=p=>p.forEach((q,i)=>gs[i?'lineTo':'moveTo']((q[0]-V.x)*V.z,(q[1]-V.y)*V.z));for(const k of['water','rough','limit','wall','door']){const L=zon.filter(m=>m.k===k),c=COZ[k];if(c[1]){gs.beginPath();for(const m of L)if(!m.b&&(k!=='limit'||m.p.length>3)){tr(m.p);gs.closePath()}gs.fillStyle=c[1];gs.fill('evenodd')}
    for(const m of L){gs.beginPath();tr(m.p);gs.strokeStyle=m.b?'#eafff2':c[0];gs.lineWidth=(k==='wall'||k==='door'?3.5:2)*dpr;gs.setLineDash(m.b?[5*dpr,5*dpr]:[]);gs.stroke()}}gs.setLineDash([])}
function encima(){
  gs.setTransform(1,0,0,1,0,0);gs.clearRect(0,0,cs.width,cs.height);const E=T.E,F='#ff8038',Z='rgba(255,128,56,.22)';if(verZ&&zon)pintaZonas();
  if(zona){gs.setLineDash([8*dpr,6*dpr]);caja(zona.x,zona.y,zona.w,zona.h,'#ffd2b0');gs.setLineDash([])}
  for(const id of sel){const o=E.obj[id];if(!o){sel.delete(id);continue}const[w,h]=cont(o);if(o.p){gs.beginPath();T.trazoMapa(o).forEach((p,i)=>{if(i%3===0||sel.size)gs[i?'lineTo':'moveTo']((p[0]-V.x)*V.z,(p[1]-V.y)*V.z)});gs.lineJoin=gs.lineCap='round';gs.lineWidth=Math.max(6*dpr,T.linea2(o).W*o.s*V.z);gs.strokeStyle='rgba(255,128,56,.30)';gs.stroke()}gs.save();gs.translate((o.x-V.x)*V.z,(o.y-V.y)*V.z);gs.rotate(o.r*Math.PI/180);gs.strokeStyle=F;gs.lineWidth=2*dpr;gs.strokeRect(-w*V.z/2,-h*V.z/2,w*V.z,h*V.z);
    if(sel.size===1){gs.fillStyle='#fff';for(const[a,b]of[[-1,-1],[1,-1],[1,1],[-1,1]]){gs.beginPath();gs.arc(a*w*V.z/2,b*h*V.z/2,6*dpr,0,7);gs.fill();gs.stroke()}
      gs.beginPath();gs.moveTo(0,-h*V.z/2);gs.lineTo(0,-h*V.z/2-26*dpr);gs.stroke();gs.beginPath();gs.arc(0,-h*V.z/2-26*dpr,7*dpr,0,7);gs.fillStyle=F;gs.fill()}gs.restore()}
  if(ar&&ar.caja){const c=ar.caja;caja(c.x,c.y,c.w,c.h,F,Z)}
  if(ar&&ar.trazo&&!ar.mano){const n=ar.tn,r=T.armaTrazo(n,ar.trazo,ar.top);if(r){const jun=[...T.trazosDe(n).filter(e=>!r.quita.includes(e[0])).map(e=>e[1]),r.o];T.pintaTiras(gs,[jun],V,V.z,[cs.width,cs.height]);if(T.linea2(r.o).ce){const q=T.trazoMapa(r.o)[0];gs.beginPath();gs.arc((q[0]-V.x)*V.z,(q[1]-V.y)*V.z,9*dpr,0,7);gs.strokeStyle='#fff';gs.lineWidth=3*dpr;gs.stroke()}}}
  if(pun&&!ar?.mano){const[x,y]=pun;const nt=her==='tra'?O.tira:her==='mur'&&O.modoM==='mano'?'tira_muro_'+O.mat:null;if(nt&&!ar){const e=T.engancha(nt,x,y),q=e?e.p:[x,y],d=T.tiraDef(nt),R=Math.max(5*dpr,(d?d.an*(nt===O.tira?anT():1):1)*V.z/2);gs.beginPath();gs.arc((q[0]-V.x)*V.z,(q[1]-V.y)*V.z,R,0,7);gs.strokeStyle=e?'#fff':F;gs.lineWidth=(e?3:2)*dpr;gs.stroke();if(e){gs.fillStyle=Z;gs.fill()}}
    if(her==='pie'&&O.pieza){const p=T.pieza(O.pieza);if(p&&p.r.ok){const q=posPieza(x,y);gs.globalAlpha=.75;T.sello(gs,p,(q[0]-V.x)*V.z,(q[1]-V.y)*V.z,q[2]??+$('pr').value,$('ps').value/100,0,V.z,0);gs.globalAlpha=1}}
    if(her==='mur'&&O.modoM!=='mano'){const c=O.modoM==='sala'||O.modoM==='lin'?F:'#fff';if(!ar?.caja)caja(Math.floor(x),Math.floor(y),1,1,c,Z)}
    if(her==='sue'&&O.modoS==='pin'){const b=$('sg').value/2;caja(Math.round((x-b/2)*2)/2,Math.round((y-b/2)*2)/2,b,b,F)}
    if(her==='liq'){if(O.modoL==='rio')caja(Math.floor(x/2)*2,Math.floor(y/2)*2,2,2,F,Z);else{const b=O.modoL==='quita'?1:+$('lg').value;caja(Math.round(x/2)*2-b,Math.round(y/2)*2-b,b*2,b*2,F,Z)}}
    if(her==='bor'){const b=+$('bg').value;caja(x-b/2,y-b/2,b,b,'#fff')}}
  barra();
}
function barra(){const b=$('bar');if(her!=='sel'||!sel.size||ar){b.hidden=true;return}let y=-1e9,y0=1e9,x=0,n=0;for(const id of sel){const o=T.E.obj[id],[w,h]=cont(o),R=(Math.abs(Math.cos(o.r*Math.PI/180))*h+Math.abs(Math.sin(o.r*Math.PI/180))*w)/2;y=Math.max(y,o.y+R);y0=Math.min(y0,o.y-R);x+=o.x;n++}
  b.hidden=false;const W=cv.width/dpr,H=cv.height/dpr,bw=b.offsetWidth/2+6;let py=(y-V.y)*V.z/dpr+14;if(py>H-54)py=Math.max(8,(y0-V.y)*V.z/dpr-90);b.style.left=Math.min(W-bw,Math.max(bw,(x/n-V.x)*V.z/dpr))+'px';b.style.top=Math.min(H-54,py)+'px'}

/* ---- ratón y dedos ---- */
let ar=null;const dedos=new Map();let pinza=null,espacio=false;
const posPieza=(x,y)=>{const u=T.arrimaVia({n:O.pieza,x,y,r:+$('pr').value,s:$('ps').value/100},null,true);if(u)return[u.x,u.y,u.r];if(!iman)return[x,y];const[w,h]=T.medida(O.pieza),s=$('ps').value/100,q=(v,l)=>Math.round(l*s)%2?Math.floor(v)+.5:Math.round(v);return[q(x,w),q(y,h)]};
const toca=(x,y)=>{const E=T.E,L=Object.entries(E.obj).map(([id,o],i)=>[o.z??T.altura(o.n),o.o||0,i,id,o]).sort((a,b)=>b[0]-a[0]||b[1]-a[1]||b[2]-a[2]);let grande=null;
  for(const[,,,id,o]of L){if(o.p){if(T.sobreTrazo(o,x,y,4*dpr/V.z).toca)return id;continue}const[w,h]=cont(o),a=-o.r*Math.PI/180,dx=x-o.x,dy=y-o.y,u=dx*Math.cos(a)-dy*Math.sin(a),v=dx*Math.sin(a)+dy*Math.cos(a),m=5*dpr/V.z;if(Math.abs(u)<w/2+m&&Math.abs(v)<h/2+m){if(w*h<30)return id;grande=grande||id}}return grande};
const asa=(x,y)=>{if(sel.size!==1)return null;const o=T.E.obj[[...sel][0]];if(!o)return null;const[w,h]=cont(o),a=o.r*Math.PI/180,R=11*dpr/V.z,pt=(u,v)=>[o.x+u*Math.cos(a)-v*Math.sin(a),o.y+u*Math.sin(a)+v*Math.cos(a)];
  let p=pt(0,-h/2-26*dpr/V.z);if(Math.hypot(p[0]-x,p[1]-y)<R)return'r';for(const[s,t]of[[-1,-1],[1,-1],[1,1],[-1,1]]){p=pt(s*w/2,t*h/2);if(Math.hypot(p[0]-x,p[1]-y)<R)return's'}return null};
const cambia=(id,q)=>T.pon('obj',id,{...T.E.obj[id],...q});
const pincelS=(a,b)=>{const n=$('sg').value/2,L=Math.max(1,Math.ceil(Math.hypot(b[0]-a[0],b[1]-a[1])*3));for(let i=0;i<=L;i++){const x=a[0]+(b[0]-a[0])*i/L,y=a[1]+(b[1]-a[1])*i/L;T.sueloRect(Math.round((x-n/2)*2)/2,Math.round((y-n/2)*2)/2,n,n,O.suelo,n>1)}};
const pincelL=(a,b)=>{const L=Math.max(1,Math.ceil(Math.hypot(b[0]-a[0],b[1]-a[1])*2));for(let i=0;i<=L;i++){const x=a[0]+(b[0]-a[0])*i/L,y=a[1]+(b[1]-a[1])*i/L;if(O.modoL==='quita'){T.quitaLiq(x,y);continue}const n=+$('lg').value;for(let j=0;j<n;j++)for(let k=0;k<n;k++)T.pon('liq','v'+Math.round(x/2-(n-1)/2+j)+','+Math.round(y/2-(n-1)/2+k),O.liq)}};
const goma=(x,y)=>{const b=+$('bg').value,c=['objetos','paredes','liquidos','suelo'].filter(k=>$('b-'+k).checked);if(c.includes('objetos')){for(const id in T.E.obj){const o=T.E.obj[id];if(o.p){T.cortaTira(id,(u,v)=>Math.abs(u-x)<b/2&&Math.abs(v-y)<b/2);continue}if(Math.abs(o.x-x)<b/2+.15&&Math.abs(o.y-y)<b/2+.15)T.pon('obj',id,null)}}const r=c.filter(k=>k!=='objetos');if(r.length)T.borra(x-b/2,y-b/2,b-.01,b-.01,r)};
mesa.addEventListener('contextmenu',e=>e.preventDefault());
// un barco se lleva lo que tiene encima
const llevan=s=>new Map([...T.conCarga(s)].map(i=>[i,{...T.E.obj[i]}])),llevaR=(m,o,r)=>{const a=(r-o.r)*Math.PI/180,c=Math.cos(a),n=Math.sin(a);for(const[k,q]of m){const x=q.x-o.x,y=q.y-o.y;cambia(k,{x:Math.round((o.x+x*c-y*n)*100)/100,y:Math.round((o.y+x*n+y*c)*100)/100,r:Math.round(((q.r||0)+r-o.r+720)%360*10)/10})}};
cv.addEventListener('pointerdown',e=>{if(!T.E)return;cv.focus({preventScroll:true});try{cv.setPointerCapture(e.pointerId)}catch{}dedos.set(e.pointerId,e);const p=pun=aMapa(e);
  if(dedos.size===2){if(ar&&!ar.mano){T.cierra();if(ar.cambio)T.deshaz()}ar=null;const[a,b]=[...dedos.values()];pinza={d:Math.hypot(a.clientX-b.clientX,a.clientY-b.clientY),x:(a.clientX+b.clientX)/2,y:(a.clientY+b.clientY)/2};return}
  if(e.button===1||e.button===2||espacio){ar={mano:true,x:e.clientX,y:e.clientY};cv.style.cursor='grabbing';return}
  if(e.button)return;T.abre();ar={ini:p,ult:p};
  if(marca){ar.zona=true}
  else if(her==='sel'){const h=asa(...p);if(h){const o=T.E.obj[[...sel][0]];ar.asa=h;ar.o={...o};ar.d=Math.hypot(p[0]-o.x,p[1]-o.y);if(h==='r')ar.carga=llevan(sel)}
    else{const id=toca(...p);if(id){if(e.shiftKey){sel.has(id)?sel.delete(id):sel.add(id)}else if(!sel.has(id))sel=new Set([id]);ar.mueve=new Map([...sel].map(i=>[i,{...T.E.obj[i]}]));ar.carga=llevan(sel)}else{if(!e.shiftKey)sel.clear();ar.lazo=true}}muestraUno()}
  else if(her==='pie'){if(!O.pieza){avisa('Elige una pieza en el panel.')}else{const q=posPieza(...p);T.pone(O.pieza,q[0],q[1],{r:q[2]??($('pa').checked?Math.random()*360:+$('pr').value),s:$('ps').value/100});ar.cambio=true}}
  else if(her==='tra'||her==='mur'&&O.modoM==='mano'){const p0=iman?[Math.round(p[0]*2)/2,Math.round(p[1]*2)/2]:p;ar.tn=her==='tra'?O.tira:'tira_muro_'+O.mat;ar.trazo=[p0];ar.top={an:her==='tra'?anT():1,recta:her==='tra'&&O.modoT==='recta'};if(!T.tiraDef(ar.tn)){ar.trazo=null;avisa('Elige qué quieres trazar.')}else T.tiraCarga(ar.tn)}
  else if(her==='mur'){if(O.modoM==='lin'){ar.cel=[Math.floor(p[0]),Math.floor(p[1])]}else if(O.modoM!=='sala'){let m=T.hueco(p[0],p[1],O.modoM==='x'?'':O.modoM);if(m&&m.startsWith('no hay'))m=T.huecoTira(p[0],p[1],O.modoM==='x'?'':O.modoM);if(m)avisa(m.startsWith('no hay')?'Toca encima de una pared.':m.includes('recta')?'Las puertas y ventanas van en tramos rectos, no en esquinas.':'Este material no trae esa abertura.')}}
  else if(her==='sue'&&O.modoS==='pin')pincelS(p,p);
  else if(her==='liq'){if(O.modoL==='rio'){ar.cel=[Math.floor(p[0]/2),Math.floor(p[1]/2)];T.pon('liq','r'+ar.cel,T.E.liq['r'+ar.cel]||[O.liq,0])}else pincelL(p,p)}
  else if(her==='bor')goma(...p);
  pintaV()});
cv.addEventListener('pointermove',e=>{if(!T.E)return;if(dedos.has(e.pointerId))dedos.set(e.pointerId,e);
  if(pinza&&dedos.size===2){const[a,b]=[...dedos.values()],d=Math.hypot(a.clientX-b.clientX,a.clientY-b.clientY),x=(a.clientX+b.clientX)/2,y=(a.clientY+b.clientY)/2,r=mesa.getBoundingClientRect();V.x-=(x-pinza.x)*dpr/V.z;V.y-=(y-pinza.y)*dpr/V.z;acerca(d/pinza.d,(x-r.left)*dpr,(y-r.top)*dpr);pinza={d,x,y};return}
  const p=pun=aMapa(e);if(!ar){encima();return}
  if(ar.mano){V.x-=(e.clientX-ar.x)*dpr/V.z;V.y-=(e.clientY-ar.y)*dpr/V.z;ar.x=e.clientX;ar.y=e.clientY;pintaV();return}
  const[a,b]=ar.ini,cj=(q=1)=>{const x0=Math.floor(Math.min(a,p[0])*q)/q,y0=Math.floor(Math.min(b,p[1])*q)/q;return{x:x0,y:y0,w:Math.floor(Math.max(a,p[0])*q)/q+1/q-x0,h:Math.floor(Math.max(b,p[1])*q)/q+1/q-y0}};
  if(ar.zona)ar.caja=cj();
  else if(her==='sel'){
    if(ar.asa==='r'){let r=Math.atan2(p[1]-ar.o.y,p[0]-ar.o.x)*180/Math.PI+90;if(e.shiftKey||iman)r=Math.round(r/15)*15;cambia([...sel][0],{r:Math.round((r+360)%360*10)/10});llevaR(ar.carga,ar.o,T.E.obj[[...sel][0]].r)}
    else if(ar.asa==='s'){const s=ar.o.s*Math.hypot(p[0]-ar.o.x,p[1]-ar.o.y)/Math.max(.05,ar.d);cambia([...sel][0],{s:Math.round(Math.min(6,Math.max(.1,s))*100)/100})}
    else if(ar.mueve){if(ar.ya||Math.hypot(p[0]-a,p[1]-b)*V.z>4*dpr){ar.ya=true;for(const[id,o]of ar.mueve){let x=o.x+p[0]-a,y=o.y+p[1]-b;if(iman){x=Math.round(x*2)/2;y=Math.round(y*2)/2}cambia(id,{x:Math.round(x*100)/100,y:Math.round(y*100)/100,r:o.r})}if(ar.carga.size){const[id,o]=[...ar.mueve][0],q=T.E.obj[id];for(const[k,c]of ar.carga)cambia(k,{x:Math.round((c.x+q.x-o.x)*100)/100,y:Math.round((c.y+q.y-o.y)*100)/100})}if(ar.mueve.size===1&&!e.altKey){const id=[...ar.mueve.keys()][0],u=T.arrimaVia(T.E.obj[id],new Set([id]));if(u)cambia(id,{x:u.x,y:u.y,r:u.r})}}}
    else if(ar.lazo)ar.caja={x:Math.min(a,p[0]),y:Math.min(b,p[1]),w:Math.abs(p[0]-a),h:Math.abs(p[1]-b)};muestraUno()}
  else if(ar.trazo){let q=p;if(ar.top.recta){if(iman)q=[Math.round(p[0]*2)/2,Math.round(p[1]*2)/2];if(e.shiftKey){const i=ar.trazo[0],l=Math.hypot(p[0]-i[0],p[1]-i[1]),g=Math.round(Math.atan2(p[1]-i[1],p[0]-i[0])/(Math.PI/4))*Math.PI/4;q=[i[0]+Math.cos(g)*l,i[1]+Math.sin(g)*l]}ar.trazo=[ar.trazo[0],q]}else{const u=ar.trazo[ar.trazo.length-1];if(Math.hypot(p[0]-u[0],p[1]-u[1])>Math.max(.08,3*dpr/V.z))ar.trazo.push(p)}ar.ult=p;encima();return}
  else if(her==='mur'){if(O.modoM==='sala')ar.caja=cj();else if(ar.cel){const n=[Math.floor(p[0]),Math.floor(p[1])];const c=T.paso(ar.cel,n);for(let i=1;i<c.length;i++)T.une(...c[i-1],...c[i],O.mat,$('me').value);ar.cel=n}}
  else if(her==='sue'){if(O.modoS==='rec')ar.caja=cj(2);else if(O.modoS==='pin')pincelS(ar.ult,p)}
  else if(her==='liq'){if(ar.cel){const n=[Math.floor(p[0]/2),Math.floor(p[1]/2)],c=T.paso(ar.cel,n);for(let i=1;i<c.length;i++)T.uneRio(...c[i-1],...c[i],O.liq);ar.cel=n}else pincelL(ar.ult,p)}
  else if(her==='bor')goma(...p);
  ar.ult=p;pintaV()});
const suelta=e=>{dedos.delete(e.pointerId);if(pinza){if(dedos.size===0)pinza=null;return}if(!ar)return;const c=ar.caja;
  if(ar.zona){if(c){zona=c;$('zon').textContent='Quitar marca'}marca=false}
  else if(her==='sel'&&ar.lazo&&c)for(const id in T.E.obj){const o=T.E.obj[id];if(o.x>c.x&&o.x<c.x+c.w&&o.y>c.y&&o.y<c.y+c.h)sel.add(id)}
  else if(ar.trazo&&e.type!=='pointercancel'){if(ar.trazo.length>1){if(!T.ponTrazo(ar.tn,ar.trazo,ar.top))avisa('Ese trazo quedó larguísimo. Hazlo en dos partes.')}else avisa('Arrastra para dibujar la línea.',2500)}
  else if(her==='mur'&&O.modoM==='sala'&&c){if(c.w>1&&c.h>1)T.sala(c.x,c.y,c.w,c.h,O.mat,$('me').value,$('msu').value||null);else T.linea([[c.x,c.y],[c.x+c.w-1,c.y+c.h-1]],O.mat,$('me').value)}
  else if(her==='sue'&&O.modoS==='rec')T.sueloRect(...(c?[c.x,c.y,c.w,c.h]:[Math.floor(ar.ini[0]),Math.floor(ar.ini[1]),1,1]),O.suelo);
  else if(her==='liq'&&ar.cel){if(!T.GL()){T.boca(Math.floor(ar.ini[0]/2),Math.floor(ar.ini[1]/2));T.boca(...ar.cel)}}
  if(!ar.mano)T.cierra();ar=null;cv.style.cursor='';muestraUno();pintaV();ayuda()};
cv.addEventListener('pointerup',suelta);cv.addEventListener('pointercancel',suelta);cv.addEventListener('pointerleave',()=>{if(!ar){pun=null;encima()}});
cv.addEventListener('wheel',e=>{e.preventDefault();const r=mesa.getBoundingClientRect();acerca(Math.exp(-e.deltaY*(e.ctrlKey?.01:.0015)),(e.clientX-r.left)*dpr,(e.clientY-r.top)*dpr)},{passive:false});

/* ---- acciones sobre lo elegido ---- */
const conSel=f=>{if(!sel.size)return;T.abre();for(const id of[...sel])if(T.E.obj[id])f(id,T.E.obj[id]);T.cierra();muestraUno();pintaV()};
const ACC={gira:()=>conSel((i,o)=>{const a={...o},ca=llevan(new Set([i]));cambia(i,{r:(Math.round(o.r/45)*45+45)%360});llevaR(ca,a,T.E.obj[i].r)}),mas:()=>conSel((i,o)=>cambia(i,{s:Math.min(6,Math.round(o.s*115)/100)})),menos:()=>conSel((i,o)=>cambia(i,{s:Math.max(.1,Math.round(o.s*87)/100)})),espejo:()=>conSel((i,o)=>cambia(i,{f:o.f?0:1})),
 sube:()=>conSel((i,o)=>cambia(i,{z:Math.min(5,(o.z??T.altura(o.n))+1)})),baja:()=>conSel((i,o)=>cambia(i,{z:Math.max(0,(o.z??T.altura(o.n))-1)})),quita:()=>conSel(i=>T.pon('obj',i,null)),
 copia:()=>{const n=new Set();conSel((i,o)=>{const k=T.idNuevo();T.pon('obj',k,{...o,x:o.x+.5,y:o.y+.5});n.add(k)});sel=n;pinta()}};
$('bar').onclick=e=>{const b=e.target.dataset.b;if(b)ACC[b]()};
const anT=()=>$('ta').value/100;
const NOMT={libre:'se pasa libre',dificil:'terreno difícil',tope:'no se puede pasar',muro:'pared',agua:'agua',puente:'puente',puerta:'puerta',tronco:'solo estorba el tronco',abismo:'abismo, solo se cruza por un puente',casco:'se camina en cubierta; la borda se cruza con una plancha o un puente',plano:'paredes y puertas'};
function muestraUno(){const o=sel.size===1?T.E.obj[[...sel][0]]:null;$('uno').hidden=!o;if(o){$('ut').options[0].textContent='Automático: '+NOMT[T.tipo(o.n)];$('ut').value=o.t||'';$('unon').textContent=T.mias[o.n]?T.mias[o.n].nombre:lindo(o.n);if(document.activeElement!==$('ur'))$('ur').value=o.r;if(document.activeElement!==$('us'))$('us').value=o.s*100;const d=T.tiraDef(o.n);$('ual').hidden=!(d&&d.modo!=='fijo');if(o.p&&document.activeElement!==$('ua'))$('ua').value=o.p[0]*100}}
for(const[i,f]of[['ur',v=>({r:+v})],['us',v=>({s:v/100})],['ua',(v,o)=>({p:[v/100,...o.p.slice(1)]})]]){$(i).oninput=e=>{if(!$(i).tx){T.abre();$(i).tx=1}const k=[...sel][0];if(k){const o={...T.E.obj[k]},ca=i==='ur'?llevan(sel):null;cambia(k,f(e.target.value,T.E.obj[k]));if(ca)llevaR(ca,o,+e.target.value)}pinta()};$(i).onchange=()=>{$(i).tx=0;T.cierra()}}

$('ut').onchange=()=>conSel((i,o)=>{const q={...o};delete q.t;if($('ut').value)q.t=$('ut').value;T.pon('obj',i,q)});

/* ---- panel ---- */
const AY={sel:'Toca una pieza para moverla',pie:'Clic para colocar. R gira, Esc suelta la pieza',mur:'Arrastra para hacer un cuarto',tra:'Dibuja la línea. Empieza en una punta para seguirla',sue:'Arrastra para pintar',liq:'Arrastra para hacer un lago o un río',bor:'Arrastra para borrar',cla:'Escribe qué quieres y Claude lo construye'};
const ayuda=()=>{$('ayu').textContent=verZ&&her==='sel'?'Naranja: pared. Celeste: puerta. Rosa: no se pasa. Azul: agua. Café: difícil. Blanco: puente.':marca?'Arrastra un cuadro donde quieras que construya':her==='mur'?({sala:'Arrastra para hacer un cuarto',lin:'Arrastra para trazar la pared',mano:'Dibuja la pared a mano. Junta las puntas para cerrarla',x:'Toca una puerta o ventana para taparla'}[O.modoM]||'Toca una pared recta'):AY[her]};
const usa=h=>{her=h;if(h!=='sel')sel.clear();if(h!=='cla')marca=false;document.querySelectorAll('#her button').forEach(b=>b.classList.toggle('on',b.dataset.h===h));for(const s of document.querySelectorAll('#pan section'))s.hidden=s.id!=='s-'+h;if(h==='pie'&&!$('lis').firstChild)lista();if(h==='tra')listaTiras();muestraUno();ayuda();pinta()};
$('her').onclick=e=>{const b=e.target.closest('button');if(b)usa(b.dataset.h)};
const grupo=(id,f)=>{$(id).onclick=e=>{const b=e.target.closest('button');if(!b)return;for(const q of $(id).children)q.classList.toggle('on',q===b);f(b.dataset.v)}};
grupo('mm',v=>{O.modoM=v;for(const q of $('mh').children)q.classList.remove('on');ayuda()});grupo('mh',v=>{O.modoM=v;for(const q of $('mm').children)q.classList.remove('on');ayuda()});
grupo('sm',v=>{if(v==='tod'){T.E.base=O.suelo;T.limpiaSuelo();T.sucio.add('meta');guarda();pinta();avisa('Cambié el suelo de fondo de todo el mapa.',2500);O.modoS='pin';[...$('sm').children].forEach((q,i)=>q.classList.toggle('on',!i))}else O.modoS=v});
grupo('ll',v=>O.liq=v);grupo('tm',v=>O.modoT=v);
/* cada muestra es un trazo de verdad, dibujado chiquito */
let tHecha=0;function listaTiras(){if(tHecha++)return;for(const[g,t]of T.tiraGrupos){const r=el('div',{className:'rej'});for(const n in T.TI){const d=T.TI[n];if(d.g!==g||d.viejo)continue;const i=el('i',{className:'pro'}),b=el('button',{title:d.nombre},i,d.nombre);b.dataset.n=n;b.classList.toggle('on',n===O.tira);r.append(b);Promise.all(T.tiraCarga(n)).then(()=>{const c=T.muestraTira(n);if(c)i.style.backgroundImage=`url("${c.toDataURL()}")`})}$('til').append(el('h3',{textContent:t}),r)}}
$('til').onclick=e=>{const b=e.target.closest('button');if(!b)return;O.tira=b.dataset.n;const d=T.tiraDef(O.tira);$('tal').hidden=d.modo==='fijo';for(const q of $('til').querySelectorAll('button'))q.classList.toggle('on',q===b);if(NOMT[d.paso])$('tq').textContent='Al jugar: '+(d.abre?'se pasa libre, y abre el paso en un desnivel o abismo':NOMT[d.paso])+'.'};grupo('lm',v=>O.modoL=v);
let D;const mini=i=>{const c=D.mc,e=el('i');e.style.backgroundPosition=`${-(i%c)*D.mt}px ${-Math.floor(i/c)*D.mt}px`;return e};
const foto=n=>{if(T.X[n]){const e=el('i',{className:'pro'});e.style.backgroundImage=`url("${T.urlX(n)}")`;if(T.X[n].suelo)e.style.backgroundSize='200%';return e}const m=T.mias[n];if(m){const e=el('i',{className:'pro'});e.style.backgroundImage=`url("${T.blob(m.blob)}")`;return e}return mini(T.S[n]?T.S[n][1]:T.P[n][7])};
const CATS=[['objeto','Muebles y vajilla'],['cosa','Libros, armas y tesoros'],['bosque','Bosque y camino'],['pueblo','Pueblo'],['edificio','Edificios vacíos'],['castillo','Castillo'],['mazmorra','Mazmorra'],['cueva','Cueva'],['cultivo','Cultivos'],['galaxia','Galaxia lejana'],['liquido','Líquidos sueltos'],['muro','Paredes sueltas'],['mia','Mis piezas']];
const catDe=n=>T.X[n]?T.X[n].cat:T.mias[n]?'mia':/_real/.test(n)?'bosque':n.startsWith('lago_')?'liquido':n.split('_')[0];
function lista(){const q=T.sinT($('bus').value||''),c=$('cat').value,L=$('lis');L.replaceChildren();const ns=[...Object.keys(T.mias).filter(n=>T.mias[n].tipo!=='suelo'),...Object.keys(T.P).filter(n=>!T.X[n]?.viejo)].filter(n=>q?q.split('_').every(t=>T.sinT(T.mias[n]?.nombre||(T.X[n]?T.X[n].nombre+' '+n:n)).includes(t)):c==='nueva'?!!T.X[n]:catDe(n)===c);if(c==='nueva'&&!q)ns.sort((a,b)=>T.X[b].n-T.X[a].n);
  $('subir').hidden=!(c==='mia'&&!q&&assets);
  if(!ns.length)L.append(el('p',{textContent:q?'No hay piezas con ese nombre.':assets?'Sube un PNG sin fondo y aparecerá aquí.':'Aquí no se pueden subir piezas.',style:'grid-column:1/-1'}));
  const f=document.createDocumentFragment();for(const n of ns.slice(0,600)){const b=el('button',{title:T.mias[n]?T.mias[n].nombre:lindo(n)},foto(n),T.mias[n]?T.mias[n].nombre:lindo(n));b.dataset.n=n;b.classList.toggle('on',n===O.pieza);f.append(b)}L.append(f)}
$('lis').onclick=e=>{const b=e.target.closest('button');if(!b)return;O.pieza=b.dataset.n;T.pieza(O.pieza);for(const q of $('lis').children)q.classList?.toggle('on',q===b);if($('ps').value!=='100'&&!O.fijo)$('ps').value=100;pinta()};
$('cat').onchange=()=>{$('bus').value='';lista()};let tb;$('bus').oninput=()=>{clearTimeout(tb);tb=setTimeout(lista,160)};
const suelos=()=>[...Object.keys(T.mias).filter(n=>T.mias[n].tipo==='suelo'),...Object.keys(T.S)];
function listaSuelos(){const nom=n=>T.mias[n]?T.mias[n].nombre:lindo(n);$('sul').replaceChildren(...suelos().map(n=>{const b=el('button',{},foto(n),nom(n));b.dataset.n=n;b.classList.toggle('on',n===O.suelo);return b}),(()=>{const b=el('button',{},el('i',{style:'background:#0b0c0c'}),'Vacío');b.dataset.n='nada';return b})());
  const op=()=>suelos().map(n=>el('option',{value:n,textContent:nom(n)}));const a=$('msu').value,b=$('nb').value;$('msu').replaceChildren(el('option',{value:'',textContent:'No poner'}),...op());$('nb').replaceChildren(...op(),el('option',{value:'nada',textContent:'Vacío (negro)'}));$('msu').value=a||'madera';$('nb').value=b||'cueva'}
$('sul').onclick=e=>{const b=e.target.closest('button');if(!b)return;O.suelo=b.dataset.n;for(const q of $('sul').children)q.classList.toggle('on',q===b)};
$('mat').onclick=e=>{const b=e.target.closest('button');if(!b)return;O.mat=b.dataset.n;for(const q of $('mat').children)q.classList.toggle('on',q===b);aberturas()};
const aberturas=()=>{for(const b of $('mh').children){const v=b.dataset.v;if(v!=='x')b.title=T.hay('muro_'+O.mat+'_'+T.HUECO[v]+'_horizontal')?'':lindo(O.mat)+' no trae esta abertura'}};

/* ---- barra de arriba y teclado ---- */
const dos=f=>{if(f()){calcZ();muestraUno();pintaV()}};$('des').onclick=()=>dos(T.deshaz);$('reh').onclick=()=>dos(T.rehaz);
$('rej').onclick=()=>{rejilla=!rejilla;$('rej').classList.toggle('on',rejilla);pinta()};$('ver').onclick=()=>{verZ=!verZ;zon=null;$('ver').classList.toggle('on',verZ);ayuda();encima();calcZ()};$('ima').onclick=()=>{iman=!iman;$('ima').classList.toggle('on',iman)};$('cab').onclick=encuadra;
$('noche').oninput=e=>{T.E.noche=+e.target.value;T.sucio.add('meta');pinta();guarda()};
addEventListener('keydown',e=>{if(/INPUT|TEXTAREA|SELECT/.test(e.target.tagName)&&e.target.type!=='range'&&e.target.type!=='checkbox'||document.querySelector('dialog[open]'))return;const k=e.key.toLowerCase();
  if(e.ctrlKey||e.metaKey){if(k==='z'){e.preventDefault();dos(e.shiftKey?T.rehaz:T.deshaz)}else if(k==='y'){e.preventDefault();dos(T.rehaz)}else if(k==='d'){e.preventDefault();ACC.copia()}else if(k==='a'&&her==='sel'){e.preventDefault();sel=new Set(Object.keys(T.E.obj));pinta()}return}
  if(k===' '){espacio=true;cv.style.cursor='grab';e.preventDefault();return}
  const M={v:'sel',p:'pie',t:'tra',w:'mur',s:'sue',a:'liq',e:'bor',c:'cla'};if(M[k]&&!e.altKey){usa(M[k]);return}
  if(k==='escape'){if(marca){marca=false;ayuda()}else if(her!=='sel')usa('sel');else{sel.clear();pinta()}}
  if(k==='g')$('rej').click();if(k==='z')$('ver').click();if(k==='i')$('ima').click();if(k==='0')encuadra();
  if(her==='pie'){if(k==='r')$('pr').value=(+$('pr').value+(e.shiftKey?15:45))%360;if(k==='+'||k==='=')$('ps').value=+$('ps').value+10;if(k==='-')$('ps').value=+$('ps').value-10;encima();return}
  if(k==='r')ACC.gira();if(k==='f')ACC.espejo();if(k==='+'||k==='=')ACC.mas();if(k==='-')ACC.menos();if(k==='delete'||k==='backspace')ACC.quita();
  const F={arrowleft:[-1,0],arrowright:[1,0],arrowup:[0,-1],arrowdown:[0,1]}[k];if(F&&sel.size&&e.target===cv){e.preventDefault();const d=e.shiftKey?1:.1,ca=llevan(sel),mu=(i,o)=>cambia(i,{x:Math.round((o.x+F[0]*d)*100)/100,y:Math.round((o.y+F[1]*d)*100)/100});T.abre();for(const[i,o]of ca)mu(i,o);conSel((i,o)=>cambia(i,{x:Math.round((o.x+F[0]*d)*100)/100,y:Math.round((o.y+F[1]*d)*100)/100}))}});
addEventListener('keyup',e=>{if(e.key===' '){espacio=false;cv.style.cursor=''}});

/* ---- guardar ---- */
const CAP=['suelo','muros','liq','obj'];let base={},listo=false,subs=[],tg,escribe={},cola=[];
const estado=t=>{$('est').textContent=t};
T.alCambiar=()=>{const[a,b]=T.puede();$('des').disabled=!a;$('reh').disabled=!b;calcZ();guarda()};
function guarda(){if(!T.sucio.size)return;if(!db){estado('Sin guardar');return}if(!listo)return;estado('Guardando…');clearTimeout(tg);tg=setTimeout(vuelca,700)}
const meta=()=>{const{nombre,w,h,base,noche}=T.E;return{nombre,w,h,base,noche,mod:Date.now()}};
async function vuelca(){clearTimeout(tg);if(!db||!actual||!listo)return;const id=actual;let mal=null;
  for(const c of[...T.sucio]){if(escribe[c])continue;T.sucio.delete(c);escribe[c]=true;
    try{if(c==='meta')await db.doc('mapas/'+id).set(meta());else{const d=T.empaca(c);base[c]={...T.E[c]};await db.doc('mapas/'+id+'/capas/'+c).set(d)}}
    catch(x){mal=x;if(actual===id)T.sucio.add(c)}finally{escribe[c]=false}if(actual!==id)return}
  if(mal){estado('No se pudo guardar');if(mal.code==='unavailable'||mal.code==='resource_exhausted')tg=setTimeout(vuelca,4000);else avisa(mal.code==='invalid_argument'?'No se guardó: puede que este mapa tenga demasiadas piezas o que no tengas permiso de cambiarlo.':'No se pudo guardar el mapa.')}
  else if(T.sucio.size)guarda();else estado('Guardado')}
document.addEventListener('visibilitychange',()=>{if(document.hidden)vuelca()});
const tabId=Math.random().toString(36).slice(2);
function abre(id){const m=mapas.find(q=>q.id===id);if(!m)return;setTimeout(()=>{if(enMesa)$('pon').textContent=puestos.includes(id)?'Actualizar en la mesa':'Poner en la mesa'},0);for(const s of subs)s();subs=[];listo=false;actual=id;sel.clear();zona=null;$('zon').textContent='Marcar dónde';T.E=T.nuevo({nombre:m.nombre,w:m.w,h:m.h,base:m.base,noche:m.noche});T.sucio.clear();T.olvida();T.limpiaSuelo();base={suelo:{},muros:{},liq:{},obj:{}};escribe={};cola=[];pone('mapa',id);tituloMapa();encuadra();estado('Abriendo…');T.alCambiar();
  const fal=new Set(CAP),lento=setTimeout(()=>{if(!listo)estado('Todavía no carga el mapa')},10000);subs.push(()=>clearTimeout(lento));
  for(const c of CAP)subs.push(db.doc(`mapas/${id}/capas/${c}`).onSnapshot(s=>{if(actual!==id||s.metadata.hasPendingWrites)return;const r=T.abreCapa(c,s.exists?s.data():null);if(!s.exists&&s.metadata.fromCache)return;if(T.fundir(c,base[c],r))pinta();base[c]=r;
      if(!s.metadata.fromCache&&fal.delete(c)&&!fal.size){listo=true;clearTimeout(lento);estado('Guardado');calcZ();atiende();if(T.sucio.size)guarda()}},e=>{estado('No se pudo abrir')}));
  subs.push(db.collection(`mapas/${id}/pedidos`).onSnapshot(s=>{if(actual!==id||s.metadata.fromCache)return;cola=s.docs.filter(d=>d.exists).map(d=>({id:d.id,...d.data()}));atiende()},()=>{}))}
let ocup=false;const hechosP=new Set();
async function atiende(){if(ocup||!listo||!cola.length)return;ocup=true;const id=actual;
  for(const p of cola.splice(0)){if(hechosP.has(id+p.id))continue;const ref=db.doc(`mapas/${id}/pedidos/${p.id}`);try{const l=await ref.acquire({holder:tabId,ttlMs:20000});if(!l.acquired||actual!==id)continue;hechosP.add(id+p.id);T.abre();const r=T.aplica(p.acciones);T.cierra();$('noche').value=T.E.noche;pinta();guarda();anota('Claude, desde el chat',p.nota||'Cambié el mapa.',r);avisa(p.nota?'Claude: '+p.nota:'Claude cambió el mapa.',7000);await vuelca();await ref.delete()}catch(x){console.warn('pedido',x)}}
  ocup=false;if(cola.length)atiende()}
const tituloMapa=()=>{$('nom').textContent=T.E?T.E.nombre+' ▾':'Taller de mapas';$('noche').value=T.E?T.E.noche:0};
async function crea(m,copia){const id='m'+Date.now().toString(36);const E=T.nuevo(m);const d={nombre:E.nombre,w:E.w,h:E.h,base:E.base,noche:E.noche||0,mod:Date.now()};
  if(!db){T.E=E;actual=id;listo=true;T.olvida();T.limpiaSuelo();tituloMapa();encuadra();return}
  await vuelca();if(copia)for(const c of CAP)await db.doc(`mapas/${id}/capas/${c}`).set(copia[c]);await db.doc('mapas/'+id).set(d);if(!mapas.some(q=>q.id===id))mapas.push({id,...d});abre(id)}
function listaMapas(){const L=$('lm2');L.replaceChildren(...mapas.map(m=>{const a=el('button',{className:m.id===actual?'on':''},m.nombre+' ',el('small',{textContent:m.w+'×'+m.h}));a.onclick=async()=>{await vuelca();abre(m.id);$('dm').close()};
    const r=el('button',{textContent:'Nombre'});r.onclick=async()=>{const n=await pregunta('Cambiar el nombre','',{si:'Guardar',texto:m.nombre});if(n){if(m.id===actual){T.E.nombre=n;T.sucio.add('meta');guarda();tituloMapa()}else await db?.doc('mapas/'+m.id).update({nombre:n.slice(0,60)})}};
    const c=el('button',{textContent:'Copiar'});c.onclick=async()=>{c.disabled=true;try{await vuelca();const o={};for(const k of CAP){const s=await db.doc(`mapas/${m.id}/capas/${k}`).get();o[k]=s.exists?structuredClone(s.data()):k==='suelo'?{pal:[],f:[]}:{d:{}}}await crea({nombre:m.nombre+' (copia)',w:m.w,h:m.h,base:m.base,noche:m.noche},o);$('dm').close()}catch{avisa('No se pudo copiar el mapa.')}c.disabled=false};
    const b=el('button',{textContent:'Borrar'});b.onclick=async()=>{if(!await pregunta('Borrar «'+m.nombre+'»','Se borra para siempre.',{si:'Borrar'}))return;try{if(m.id===actual){for(const s of subs)s();subs=[];actual=null;listo=false;T.sucio.clear()}for(const k of CAP)await db.doc(`mapas/${m.id}/capas/${k}`).delete();await db.doc('mapas/'+m.id).delete()}catch{avisa('No se pudo borrar.')}};
    const g=el('button',{textContent:'Archivo',title:'Guarda una copia del mapa para abrirla en otro taller'});g.onclick=()=>exporta(m);
    return el('div',{className:'mp'},a,...(db?[r,c,g,b]:[]))}));if(!mapas.length)L.append(el('p',{textContent:db?'Aún no tienes mapas guardados.':'Aquí no se pueden guardar mapas.'}))}
$('nom').onclick=()=>{listaMapas();$('dm').showModal()};
$('cre').onclick=async()=>{const n=v=>Math.min(100,Math.max(6,Math.round(+v)||20));$('cre').disabled=true;try{await crea({nombre:$('nn').value.trim()||'Mapa nuevo',w:n($('nw').value),h:n($('nh').value),base:$('nb').value});$('nn').value='';$('dm').close()}catch(x){avisa('No se pudo crear el mapa.')}$('cre').disabled=false};

/* ---- pasar mapas de un taller a otro ---- */
async function exporta(m){try{await vuelca();const o={taller:1,meta:{nombre:m.nombre,w:m.w,h:m.h,base:m.base,noche:m.noche},capas:{},piezas:{}};for(const k of CAP){const s=await db.doc(`mapas/${m.id}/capas/${k}`).get();if(s.exists)o.capas[k]=s.data()}
    const us=new Set([m.base,...(o.capas.suelo?.pal||[]),...Object.values(o.capas.obj?.d||{}).map(a=>a[0])]);for(const n of us){const q=T.mias[n];if(!q)continue;try{const b=await(await fetch(T.blob(q.blob))).blob();o.piezas[n]={nombre:q.nombre,w:q.w,h:q.h,tipo:q.tipo||'pieza',data:await new Promise(a=>{const f=new FileReader();f.onload=()=>a(f.result);f.readAsDataURL(b)})}}catch{}}
    if(!downloads)throw{code:'x'};await downloads.save({filename:(m.nombre.replace(/[^\p{L}\p{N} _-]/gu,'').trim()||'Mapa')+' - taller.json',data:JSON.stringify(o)})}catch(x){if(x.code!=='declined')avisa('No se pudo guardar el archivo.')}}
$('abr').onclick=()=>$('arj').click();
$('arj').onchange=async e=>{const f=e.target.files[0];e.target.value='';if(!f||!db)return;try{const o=JSON.parse(await f.text());if(o.taller!==1||!o.meta)throw 0;const n=(v,d)=>Math.min(100,Math.max(6,Math.round(+v)||d));
    for(const id in o.piezas||{}){const q=o.piezas[id];if(T.mias[id]||!/^[\w-]{1,40}$/.test(id)||!/^data:image\/(png|webp|jpeg);base64,/.test(q.data)||!assets)continue;const b=Uint8Array.from(atob(q.data.split(',')[1]),c=>c.charCodeAt(0)),a=await assets.upload(new Blob([b],{type:q.data.slice(5,q.data.indexOf(';'))}));await db.doc('piezas/'+id).set({nombre:String(q.nombre).slice(0,60),blob:a.id,tipo:q.tipo==='suelo'?'suelo':'pieza',w:+q.w||1,h:+q.h||1})}
    const c={};for(const k of CAP){const q=o.capas?.[k];c[k]=q&&typeof q==='object'?q:k==='suelo'?{pal:[],f:[]}:{d:{}}}await crea({nombre:String(o.meta.nombre||'Mapa').slice(0,60),w:n(o.meta.w,30),h:n(o.meta.h,22),base:String(o.meta.base||'cueva'),noche:+o.meta.noche||0},c);$('dm').close()}catch{avisa('Ese archivo no es un mapa del taller.')}};

/* ---- con la Mesa Virtual ---- */
const enMesa=window.TALLER_LOCAL&&new URLSearchParams(location.search).get('mesa')==='1'&&parent!==window;let puestos=[];
if(enMesa){$('volver').hidden=$('pon').hidden=false;
  const di=(t,m={},tr=[])=>parent.postMessage({taller:t,...m},location.origin==='null'?'*':location.origin,tr);
  addEventListener('message',e=>{if(e.source!==parent||(location.origin!=='null'&&e.origin!==location.origin)||!e.data?.mesa)return;const d=e.data;if(d.mesa==='estado'){puestos=d.puestos||[];$('pon').textContent=puestos.includes(actual)?'Actualizar en la mesa':'Poner en la mesa'}
    if(d.mesa==='abre'&&mapas.some(m=>m.id===d.id)&&d.id!==actual)vuelca().then(()=>abre(d.id));if(d.mesa==='listo'){$('dp').close();$('ps2').disabled=false}if(d.mesa==='error'){$('ps2').disabled=false;$('pm').textContent=d.texto||'No se pudo poner en la mesa.'}});
  $('volver').onclick=async()=>{await vuelca();di('cerrar')};
  $('pon').onclick=()=>{if(!T.E||!actual)return;const ya=puestos.includes(actual);$('pnu').parentElement.hidden=!ya;$('pnu').checked=false;$('pos').checked=T.E.noche>0;$('pm').textContent=ya?'Ya está en la mesa. Se cambia la imagen, los muros y las luces, y se queda donde lo tienes.':'';$('dp').showModal();T.esperaTodo().then(()=>{const c={},z=T.paraMesa(),ns=T.sueltas().size;$('pmo').parentElement.lastChild.textContent=ns?`Objetos sueltos (${ns}): los mueves en la mesa`:'Objetos sueltos: no hay';for(const m of z.muros)if(!m.h)c[m.k]=(c[m.k]||0)+1;$('pq').textContent=`Paredes: ${c.wall||0}. Puertas: ${c.door||0}. Obstáculos y ventanas: ${c.limit||0}. Agua: ${c.water||0}. Terreno difícil: ${c.rough||0}.${z.abiertos?` ${z.abiertos===1?'Un mueble tapaba':z.abiertos+' muebles tapaban'} el paso, así que ahí se cruza como terreno difícil.`:''}`})};
  $('ps2').onclick=async()=>{$('ps2').disabled=true;$('pm').textContent='Preparando el mapa…';const E=T.E,n=E.noche;try{await vuelca();await T.esperaTodo();const sl=$('pmo').checked?T.sueltas():new Set();const p=Math.max(30,Math.min(100,Math.floor(3000/Math.max(E.w,E.h)))),os=$('pos').checked;let c;try{if(os)E.noche=0;c=await T.imagen(p,false,sl)}finally{E.noche=n;pinta()}const b=await new Promise(r=>c.toBlob(r,'image/jpeg',.88));c.width=1;if(!b)throw 0;
      if(sl.size&&T.P['mazmorra_cofre_tesoro'])await T.pieza('mazmorra_cofre_tesoro').r.p;const x=T.paraMesa({sueltos:sl}),imgs={},ta=os?0:Math.round(n||0),qu=m=>m.k==='wall'||m.k==='door'?$('pmu').checked:m.k==='water'?$('pag').checked:m.v?$('pmu').checked:$('pdi').checked;x.muros=x.muros.filter(qu);if($('pna').checked)for(const m of x.muros)if(m.k==='wall'||m.k==='door')m.lm=1;if(!$('pdi').checked)for(const o of x.sueltos)o.cq=null;const pide=async(q,f)=>{const k=T.claveSuelto(q,f,ta);if(!(k in imgs)){imgs[k]=null;const c=T.dibujoSuelto(q,f,ta);if(c){imgs[k]=await new Promise(r=>c.toBlob(r,'image/webp',.9));c.width=1}}return k};for(const o of x.sueltos){o.im=await pide(o.n,o.f);if(o.ab)o.ab.im=await pide(o.ab.n,0);if(o.vel){await T.pieza(o.vel.n).r.p;o.vel.im=await pide(o.vel.n,o.f)}}di('mapa',{sueltos:x.sueltos,imgs,id:actual,nombre:E.nombre,w:E.w,h:E.h,px:p,img:b,muros:x.muros,luces:x.luces,oscuro:os,nuevo:$('pnu').checked})}catch(e){console.warn(e);$('ps2').disabled=false;$('pm').textContent='No se pudo preparar el mapa.'}};
  addEventListener('keydown',e=>{if(e.key==='Escape'&&e.shiftKey)$('volver').click()});T.saluda=()=>di('hola')}

/* ---- descargar ---- */
$('exp').onclick=()=>{if(!T.E)return;const E=T.E;$('eq').replaceChildren(...[[70,'Normal'],[100,'Buena'],[150,'Máxima']].map(([p,t])=>el('option',{value:p,textContent:`${t}: ${E.w*p}×${E.h*p}, ${p} px por casilla`,disabled:Math.max(E.w,E.h)*p>16000||E.w*E.h*p*p>13e7})));const o=[...$('eq').options].filter(q=>!q.disabled);if(o.length)$('eq').value=(o.find(q=>q.value==='100')||o[o.length-1]).value;$('em').textContent=downloads?enMesa?'Para jugar no hace falta: usa «Poner en la mesa».':'Para Roll20, Foundry o tu mesa virtual, usa los píxeles por casilla que dice la calidad.':'Aquí no se puede descargar. Abre el taller en claude.ai con tu cuenta.';$('eo').disabled=!downloads||!o.length;$('de').showModal()};
T.imagen=async(p,rej,sin)=>{await T.esperaTodo();const E=T.E,c=document.createElement('canvas');c.width=E.w*p;c.height=E.h*p;const x=c.getContext('2d');const v={x:0,y:0,z:p};T.dibuja(x,c.width,c.height,v,{rejilla:rej,sin});return c};
$('eo').onclick=async()=>{const p=+$('eq').value,f=$('ef').value;$('eo').disabled=true;$('em').textContent='Preparando la imagen…';try{const c=await T.imagen(p,$('er').checked);const b=await new Promise(r=>c.toBlob(r,f==='jpg'?'image/jpeg':'image/png',.92));c.width=1;if(!b)throw{code:'grande'};await downloads.save({filename:(T.E.nombre.replace(/[^\p{L}\p{N} _-]/gu,'').trim()||'Mapa')+'.'+f,data:b});$('em').textContent='Listo.'}catch(x){$('em').textContent=x.code==='declined'?'Cancelaste la descarga.':x.code==='too_large'||x.code==='grande'?'Salió demasiado grande. Prueba con menos calidad o en JPG.':'No se pudo descargar aquí.'}$('eo').disabled=false};

/* ---- piezas propias ---- */
let tipoS='pieza';$('sp').onclick=()=>{tipoS='pieza';$('arch').click()};$('ss').onclick=()=>{tipoS='suelo';$('arch').click()};
$('arch').onchange=async e=>{const f=e.target.files[0];e.target.value='';if(!f||!assets||!db)return;const n=await pregunta(tipoS==='suelo'?'Suelo nuevo':'Pieza nueva','¿Cómo se llama?',{si:'Subir',texto:f.name.replace(/\.\w+$/,'').replace(/[_-]+/g,' ').slice(0,40)});if(n===null)return;avisa('Subiendo…',20000);
  try{const u=URL.createObjectURL(f),i=new Image();await new Promise((a,b)=>{i.onload=a;i.onerror=b;i.src=u});let W=i.naturalWidth,H=i.naturalHeight,b=f;const k=Math.min(1,1500/Math.max(W,H));if(k<1){const c=document.createElement('canvas');c.width=W*k;c.height=H*k;c.getContext('2d').drawImage(i,0,0,c.width,c.height);b=await new Promise(r=>c.toBlob(r,'image/webp',.9))}URL.revokeObjectURL(u);
    const a=await assets.upload(b),id='mia'+Date.now().toString(36),l=tipoS==='suelo'?4:2,m=Math.max(W,H);await db.doc('piezas/'+id).set({nombre:n||'Pieza',blob:a.id,tipo:tipoS,w:Math.round(l*W/m*100)/100,h:Math.round(l*H/m*100)/100});avisa(tipoS==='suelo'?'Listo, está en la lista de Suelo.':'Listo, ya puedes colocarla. Ajusta el tamaño con la barra.')}
  catch(x){avisa('No se pudo subir: '+(x.message||'prueba con otra imagen'))}};

/* ---- Claude dentro del taller ---- */
const anota=(q,t,r)=>{const d=el('div',{},el('b',{textContent:q}),el('br'),t);if(r&&r.mal.length)d.append(el('p',{textContent:`Hechas: ${r.ok}. No se pudieron: ${r.mal.length}.`,style:'margin:4px 0 0',title:r.mal.slice(0,8).join(' · ')}));$('clog').prepend(d)};
const GUIA=()=>`Eres el constructor de un editor de mapas de D&D visto desde arriba. Responde SOLO con un objeto JSON: {"nota":"una frase en español sencillo diciendo qué hiciste","acciones":[...]}.
Coordenadas en casillas (1 casilla = 1.5 m), x a la derecha, y hacia abajo, origen arriba a la izquierda. El centro de la casilla 3,4 es x=3.5,y=4.5.
ACCIONES:
{"a":"suelo","n":"madera","x":2,"y":2,"w":8,"h":6,"forma":"rect"|"circulo"} pinta suelo
{"a":"sala","m":"piedra","x":2,"y":2,"w":9,"h":7,"suelo":"losas","esquinas":"recta"|"curva"|"corte","puertas":[[6,8]],"pasos":[],"ventanas":[[2,5]]} cuarto; las paredes ocupan las casillas del borde (columnas x y x+w-1, filas y e y+h-1). Puertas, pasos y ventanas son casillas de ese borde que NO sean esquina ni cruce con otra pared.
{"a":"muro","m":"piedra","puntos":[[2,2],[9,2]],"cerrar":false,"esquinas":"recta"} pared por casillas; si termina en otra pared se une en T
{"a":"hueco","x":5,"y":2,"tipo":"puerta"|"paso"|"ventana"|"roto"|"muro"}
{"a":"lago","l":"agua"|"lava"|"acido","x":4,"y":4,"w":8,"h":6} mínimo 4x4; {"a":"rio","l":"agua","puntos":[[0,9],[8,9],[8,20]]} mide 2 casillas de ancho
{"a":"poner","n":"objeto_mesa_redonda","x":5.5,"y":4.5,"r":0,"s":1} r=grados en sentido horario, s=tamaño (1 = real)
{"a":"trazo","n":"rieles","puntos":[[2,3],[9,3],[14,8]],"ancho":1,"cerrar":false} vía, alfombra larga, escalera, puente, camino, baranda o abismo que sigue los puntos y redondea las curvas; ancho 1 = normal. Nombres: ${Object.keys(T.TI).filter(k=>!T.TI[k].viejo).map(k=>k.slice(5)).join(', ')}
{"a":"esparcir","n":["pino_real_1","roble_real_1"],"x":0,"y":0,"w":10,"h":8,"cantidad":12} al azar sin tapar paredes ni agua
{"a":"borrar","x":0,"y":0,"w":5,"h":5,"capas":["objetos","paredes","liquidos","suelo"]}  {"a":"cambiar","id":"...","x":..,"y":..,"r":..,"s":..}  {"a":"quitar","id":"..."}
{"a":"noche","v":0-100}  {"a":"base","n":"hierba"} suelo de fondo
CUEVAS NATURALES: pinta suelo "macizo" (roca maciza, tapa el paso y se levanta sola) sobre toda la montaña con varios círculos que se encimen, y luego talla adentro las cámaras y túneles con círculos y rectángulos de "cueva" o "cueva_oscura". Las paredes de roca salen solas en el borde; no uses "muro" roca ahí. Si todo el mapa es una cueva, usa base "macizo" y solo talla. Las orillas de lagos, ríos, caminos y cuevas salen irregulares solas.
REGLAS: los cuartos vecinos comparten la misma columna o fila de pared. Todo cuarto debe tener por dónde entrar. Muebles contra la pared a unas 0.6 casillas de su centro, sin tapar puertas, y sillas pegadas a su mesa mirando hacia ella (una silla con r=0 mira hacia abajo). La comida, platos y libros van encima de las mesas, en las mismas coordenadas. Usa medidas reales entre paréntesis para que nada se encime. Llena los cuartos con vida, pero deja sitio para caminar. Respeta lo que ya existe si no te piden cambiarlo. Los edificios vacíos ya traen paredes: no les pongas otras. Usa solo nombres de la lista.
MATERIALES DE PARED: ${T.materiales().join(', ')} (roca y seto no traen puertas ni ventanas; empalizada no trae ventanas)
SUELOS: ${Object.keys(T.S).join(', ')}, nada
PIEZAS (ancho x alto en casillas): ${Object.keys(T.P).filter(n=>!/^(muro|liquido)_|^mazmorra_muro/.test(n)&&!T.X[n]?.viejo).map(n=>n+'('+T.P[n][5].toFixed(1)+'x'+T.P[n][6].toFixed(1)+')').join(', ')}`;
T.guia=GUIA;
const resumen=()=>{const E=T.E,o=Object.entries(E.obj),z=zona;const c=z?o.filter(([,q])=>q.x>z.x-3&&q.x<z.x+z.w+3&&q.y>z.y-3&&q.y<z.y+z.h+3):o;return`MAPA "${E.nombre}" ${E.w}x${E.h}, suelo de fondo ${E.base}, noche ${E.noche}.\nPlano (# pared, D puerta, A paso, V ventana, R rota, ~ líquido, coma suelo pintado, punto fondo):\n${T.plano()}\nPIEZAS YA PUESTAS (${o.length}${c.length>300?', aquí las primeras 300':''}): ${c.slice(0,300).map(([id,q])=>`${id}=${q.n}@${q.x},${q.y}`).join('; ')||'ninguna'}\n${z?`CONSTRUYE DENTRO DE x=${z.x}, y=${z.y}, w=${z.w}, h=${z.h}.`:'Elige un lugar libre que tenga sentido.'}`};
if(window.TALLER_LOCAL){$('clo').hidden=false;$('cno').hidden=true;
  $('cco').onclick=async()=>{const t=GUIA()+'\n\n'+resumen()+'\n\nLO QUE QUIERO: '+($('cq').value.trim()||'(escríbelo aquí)');try{await navigator.clipboard.writeText(t);avisa('Copiado. Pégaselo a Claude y trae su respuesta.')}catch{$('cpe').value=t;$('cpe').select();avisa('Cópialo del cuadro de abajo.')}};
  $('ccn').onclick=()=>{const t=$('cpe').value;try{const j=JSON.parse(t.slice(t.indexOf('{'),t.lastIndexOf('}')+1));if(!Array.isArray(j.acciones))throw 0;T.abre();const q=T.aplica(j.acciones);T.cierra();$('noche').value=T.E.noche;guarda();anota('Claude',String(j.nota||'Listo.'),q);$('cpe').value='';pinta()}catch{avisa('Eso no parece la respuesta de Claude. Copia todo el bloque que empieza con {')}}}
let ctl=null;
$('zon').onclick=()=>{if(zona){zona=null;$('zon').textContent='Marcar dónde'}else{marca=!marca;if(marca&&innerWidth>820)cv.focus()}ayuda();pinta()};
$('cen').onclick=async()=>{if(ctl){ctl.abort();return}const t=$('ped').value.trim();if(!t){$('ped').focus();return}if(!T.E||(db&&!listo)){avisa('Espera a que cargue el mapa.');return}const id=actual;ctl=new AbortController();$('cen').textContent='Parar';const l=el('div',{textContent:'Pensando el mapa…'});$('clog').prepend(l);
  try{const r=await sample.json(GUIA()+'\n\n'+resumen()+'\n\nLO QUE PIDE LA PERSONA: '+t,{signal:ctl.signal,cache:false,modelTier:$('mej').checked?'complex':'default',onText:({text})=>{l.textContent='Construyendo: '+(text.match(/"a"\s*:/g)||[]).length+' cosas…'}});
    if(actual!==id)throw{code:'cancelled'};l.remove();T.abre();const q=T.aplica(r.acciones);T.cierra();$('noche').value=T.E.noche;guarda();anota(t.length>90?t.slice(0,90)+'…':t,String(r.nota||'Listo.'),q);$('ped').value='';zona=null;$('zon').textContent='Marcar dónde';pinta()}
  catch(x){l.remove();const m={cancelled:'',not_granted:'No diste permiso para usar Claude aquí. Pídemelo en el chat.',rate_limited:'Llegaste al límite por ahora. Prueba más tarde.',invalid_json:'La respuesta salió cortada. Pide algo más pequeño o marca una zona.',refused:'Claude no quiso hacer eso. Prueba a pedirlo de otra forma.'}[x.code]??'No se pudo construir. Prueba otra vez.';if(m)avisa(m,6000)}
  ctl=null;$('cen').textContent='Construir'};

/* ---- arranque ---- */
(async()=>{D=await(await fetch('piezas.json')).json();T.P=D.piezas;T.PLANOS=D.planos;T.S={macizo:[5,D.suelos.roca_de_cueva[1]],...D.suelos};
  const xl=await fetch('extra/lista.json',{cache:'no-cache'}).then(r=>r.ok?r.json():null).catch(()=>null);if(T.ponExtras(xl)){for(const c of xl.categorias||[])if(!CATS.some(q=>q[0]===c[0]))CATS.splice(-1,0,[String(c[0]),String(c[1])]);if(Object.values(T.X).some(x=>!x.suelo))CATS.splice(-1,0,['nueva','Recién agregadas'])}
  T.ponTiras(await fetch('tiras/lista.json',{cache:'no-cache'}).then(r=>r.ok?r.json():null).catch(()=>null)||{tiras:[]});
  Pincel.arranca();
  $('cat').append(...CATS.map(([v,t])=>el('option',{value:v,textContent:t})));$('mat').append(...T.materiales().map(m=>{const b=el('button',{},mini(T.P['muro_'+m+'_esquina_abajo_derecha'][7]),lindo(m));b.dataset.n=m;b.classList.toggle('on',m===O.mat);return b}));listaSuelos();ayuda();aberturas();talla();
  T.E=T.nuevo({nombre:'Taller de mapas',base:'cueva'});encuadra();cuadro();T.alCambiar();
  const C=window.TALLER_CLAUDE||window.claude,us=n=>C?C.use(n).catch(()=>null):Promise.resolve(null);
  us('downloads').then(d=>downloads=d);us('assets').then(a=>{assets=a;if(her==='pie')lista()});us('sample').then(s=>{sample=s;$('csi').hidden=!s;$('cno').hidden=!!s||!!window.TALLER_LOCAL});
  estado('Abriendo…');db=await us('db');if(!db){estado('Aquí no se guarda');tituloMapa();return}
  db.collection('piezas').onSnapshot(s=>{T.mias={};for(const d of s.docs){const m=d.data();if(m&&typeof m.blob==='string'&&/^[\w-]+$/.test(m.blob)&&m.w>0&&m.h>0)T.mias[d.id]={nombre:String(m.nombre||'Pieza'),blob:m.blob,w:+m.w,h:+m.h,tipo:m.tipo}}listaSuelos();if(her==='pie')lista();pinta()},()=>{});
  let ini=false;const t=setTimeout(()=>{if(!ini)estado('Todavía no cargan tus mapas')},10000);
  db.collection('mapas').onSnapshot(s=>{mapas=s.docs.filter(d=>d.exists&&d.data()).map(d=>{const m=d.data(),n=v=>Math.min(100,Math.max(6,Math.round(+v)||20));return{id:d.id,nombre:String(m.nombre||'Mapa'),w:n(m.w),h:n(m.h),base:String(m.base||'cueva'),noche:+m.noche||0,mod:+m.mod||0}}).sort((a,b)=>b.mod-a.mod);
    if($('dm').open)listaMapas();const a=mapas.find(m=>m.id===actual);
    if(a){if(!T.sucio.has('meta')&&!s.metadata.hasPendingWrites){const c=T.E.base!==a.base;Object.assign(T.E,{nombre:a.nombre,noche:a.noche,base:a.base});if(c)T.limpiaSuelo();tituloMapa();pinta()}}
    else if(!s.metadata.fromCache||mapas.length){if(mapas.length){ini=true;clearTimeout(t);setTimeout(()=>T.saluda?.(),0);abre((mapas.find(m=>m.id===lee('mapa'))||mapas[0]).id)}else if(!s.metadata.fromCache){ini=true;clearTimeout(t);T.saluda?.();estado('');tituloMapa();listaMapas();if(!$('dm').open)$('dm').showModal()}}},()=>{clearTimeout(t);estado('No se pueden leer tus mapas')});
})().catch(e=>{console.error(e);avisa('No cargó el taller. Recarga la página.',20000)});
window.TALLER={V,pinta,pintaV,encuadra,usa,O};
}
