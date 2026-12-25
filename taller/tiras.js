/* Trazos: vías, alfombras, escaleras, puentes, caminos, cercas y paredes que siguen lo que dibujas.
   Un trazo es una pieza más de E.obj: {n:'tira_rieles',x,y,r,s, p:[ancho, x1,y1, x2,y2, ...]}
   con los puntos en casillas respecto a su centro. Los tipos salen de tiras/lista.json. */
(()=>{
T.TI={};T.tiraGrupos=[];let IM={};
const G2=Math.PI/180,PM='tira_muro_';
T.ponTiras=l=>{if(!l||!Array.isArray(l.tiras))return 0;IM=l.imagenes||{};T.tiraGrupos=l.grupos||[];for(const d of l.tiras)T.TI['tira_'+d.id]=d;
  for(const m of T.materiales())if(T.P['muro_'+m+'_horizontal_largo_4'])T.TI[PM+m]={id:'muro_'+m,nombre:'Pared de '+m.replace(/_/g,' '),g:'muro',paso:'muro',an:1,modo:'fijo',R:.45,z:3,so:.1,capas:[{t:'dobla',i:'#'+m}]};
  return l.tiras.length};
const def=n=>T.TI[n]||null;T.tiraDef=def;T.esTira=o=>!!(o&&o.p&&def(o.n));

/* ---------- imágenes: tramo que se repite sin costura ---------- */
const tex={},COSE={adobe:.9,yeso:.6,troncos:.7,seto:.8,roca:.9,empalizada:0,piedra:.1,castillo:.1,ladrillo:.1,marmol:.1,nave:.05,nave_oscura:.05};
const lienzo=(w,h)=>{const c=document.createElement('canvas');c.width=Math.max(1,Math.round(w));c.height=Math.max(1,Math.round(h));return c};
function textura(i,co=0){ // -> {L,W,c:[lienzo, a la mitad, ...],vis}
  let t=tex[i];if(t)return t.ok?t:null;let r,x=0,y=0,a,b,L,W,re=0;
  if(i[0]==='#'){const m=i.slice(1),p=T.pieza('muro_'+m+'_horizontal_largo_4');if(!p)return null;r=p.r;const e=/seto|empalizada/.test(i)?1.2:1.5;x=p.x;a=p.a;b=p.b/e;y=p.y+(p.b-b)/2;L=p.w*e;W=1;co=COSE[m]??.1;re=3}
  else if(i[0]==='*'){const p=T.pieza(i.slice(1));if(!p)return null;r=p.r;x=p.x;y=p.y;a=p.a;b=p.b;L=p.w;W=p.h;re=3}
  else{const m=IM[i];if(!m)return null;r=T.pideImg('tira:'+i,'tiras/'+i+'.webp');[a,b,L,W]=m}
  if(!r.ok)return null;
  const k=a/L;x+=re;a-=2*re;L=a/k;const n=Math.round(co*k);let c=lienzo(a-n,b),g=c.getContext('2d');
  if(!n)g.drawImage(r.bm,x,y,a,b,0,0,c.width,c.height);
  else{ // el final se funde con el principio
    g.drawImage(r.bm,x+n,y,a-2*n,b,0,0,a-2*n,c.height);for(const q of[0,1]){const d=lienzo(n,b),h=d.getContext('2d');h.drawImage(r.bm,q?x:x+a-n,y,n,b,0,0,n,c.height);h.globalCompositeOperation='destination-in';const gr=h.createLinearGradient(0,0,n,0);for(let u=0;u<=8;u++){const v=u/8,w=v*v*(3-2*v);gr.addColorStop(v,`rgba(0,0,0,${q?w:1-w})`)}h.fillStyle=gr;h.fillRect(0,0,n,c.height);g.globalCompositeOperation='lighter';g.drawImage(d,a-2*n,0)}L=(a-n)/k}
  t=tex[i]={ok:true,L,W,c:[c]};
  while(t.c.length<5){const u=t.c[t.c.length-1],d=lienzo(u.width/2,u.height/2),h=d.getContext('2d');h.imageSmoothingQuality='high';h.drawImage(u,0,0,d.width,d.height);t.c.push(d)}
  {const u=t.c[2],d=u.getContext('2d',{willReadFrequently:true}).getImageData(0,0,u.width,u.height).data;let n0=u.height,n1=0;for(let j=0;j<u.height;j++){let q=0;for(let w=0;w<u.width;w++)q+=d[(j*u.width+w)*4+3];if(q/u.width>110){n0=Math.min(n0,j);n1=Math.max(n1,j+1)}}t.vis=n1>n0?(n1-n0)/u.height:1}
  return t}
T.tiraCarga=n=>{const d=def(n);if(!d)return[];const l=[];for(const c of d.capas){if(c.suelo){const q=T.imgSuelo(c.suelo);if(q)l.push(q.p)}for(const i of[c.i,c.p])if(i){const r=i[0]==='#'?T.pieza('muro_'+i.slice(1)+'_horizontal_largo_4')?.r:i[0]==='*'?T.pieza(i.slice(1))?.r:T.pideImg('tira:'+i,'tiras/'+i+'.webp');if(r)l.push(r.p)}}return l};

/* ---------- la línea ---------- */
const vuelta=a=>{while(a>Math.PI)a-=2*Math.PI;while(a<=-Math.PI)a+=2*Math.PI;return a};
const dist=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]);
const largo=p=>{let L=0;for(let i=1;i<p.length;i++)L+=dist(p[i],p[i-1]);return L};
function aLoLargo(p,ds){const o=[p[0]];let r=ds;for(let i=1;i<p.length;i++){let a=p[i-1],l=dist(a,p[i]);while(l>=r){const t=r/l;a=[a[0]+(p[i][0]-a[0])*t,a[1]+(p[i][1]-a[1])*t];o.push(a);l=dist(a,p[i]);r=ds}r-=l}const u=p[p.length-1];if(dist(o[o.length-1],u)>ds*.35)o.push(u);else o[o.length-1]=u;return o}
const simple=(p,e)=>{if(p.length<3)return p;let m=0,k=0;const[a,b]=p[0],[c,d]=p[p.length-1],L=Math.hypot(c-a,d-b);for(let i=1;i<p.length-1;i++){const q=L<1e-6?Math.hypot(p[i][0]-a,p[i][1]-b):Math.abs((c-a)*(b-p[i][1])-(a-p[i][0])*(d-b))/L;if(q>m){m=q;k=i}}return m>e?[...simple(p.slice(0,k+1),e).slice(0,-1),...simple(p.slice(k),e)]:[p[0],p[p.length-1]]};
/* quita el temblor de la mano sin mover las puntas */
T.alisaTrazo=(p,sg)=>{if(largo(p)<.3)return[p[0],p[p.length-1]];const ds=.1,q=aLoLargo(p,ds),n=q.length,R=Math.min(Math.ceil(sg*2.5/ds),n-1);if(n<4)return q;const w=[];for(let i=0;i<=R;i++)w.push(Math.exp(-((i*ds/sg)**2)/2));
  const en=i=>i<0?[2*q[0][0]-q[-i][0],2*q[0][1]-q[-i][1]]:i>=n?[2*q[n-1][0]-q[2*n-2-i][0],2*q[n-1][1]-q[2*n-2-i][1]]:q[i],o=q.map((_,i)=>{let x=0,y=0,s=0;for(let k=-R;k<=R;k++){const e=en(i+k),v=w[Math.abs(k)];x+=e[0]*v;y+=e[1]*v;s+=v}return[x/s,y/s]});o[0]=q[0];o[n-1]=q[n-1];return simple(o,.035)};
/* abre las curvas más cerradas de lo que aguanta el ancho, solo donde hace falta */
const abreCurvas=(p,rad,ce,fa,fb)=>{ // fa, fb: puntas cuyo rumbo no se toca
  const ds=.1,q=aLoLargo(p,ds),n=q.length-(ce?1:0);if(n<8)return p;const ix=i=>ce?(i+n*4)%n:Math.min(n-1,Math.max(0,i));let hubo=false;
  for(let v=0;v<90;v++){const w=new Float32Array(n);let mal=false;for(let i=0;i<n;i++){if(!ce&&(i<3||i>n-4))continue;const a=q[ix(i-3)],b=q[i],c=q[ix(i+3)];let g=Math.atan2(c[1]-b[1],c[0]-b[0])-Math.atan2(b[1]-a[1],b[0]-a[0]);while(g>Math.PI)g-=2*Math.PI;while(g<-Math.PI)g+=2*Math.PI;if(Math.abs(g)/(3*ds)>1/rad){mal=true;for(let k=-9;k<=9;k++){const j=ce?ix(i+k):i+k;if(j>=0&&j<n)w[j]=Math.max(w[j],1-Math.abs(k)/10)}}}
    if(!mal)break;hubo=true;for(let i=0;i<Math.min(n,12);i++){const u=Math.max(0,(i-2)/10);if(fa)w[i]*=u;if(fb)w[n-1-i]*=u}const o=q.map(e=>e.slice());for(let i=0;i<n;i++)if(w[i]&&(ce||i>0&&i<n-1)){let x=0,y=0,m=0;const R=ce?4:Math.min(4,i,n-1-i);for(let k=-R;k<=R;k++){const e=o[ix(i+k)];x+=e[0];y+=e[1];m++}q[i][0]+=(x/m-q[i][0])*w[i];q[i][1]+=(y/m-q[i][1])*w[i]}if(ce)q[n]=q[0].slice()}
  return hubo?simple(q,.03):p};
const memo=new WeakMap();
/* puntos guardados -> línea suave y densa, en casillas propias del trazo: [x,y,recorrido,rumbo,curva] */
T.linea2=o=>{let c=memo.get(o.p);if(c)return c;const d=def(o.n),f=o.p[0]||1,W=(d?d.an:1)*f,R=(d?d.R:1)*(d&&d.modo==='fijo'?1:Math.max(.6,f)),P=[];for(let i=1;i+1<o.p.length;i+=2)P.push([o.p[i],o.p[i+1]]);
  if(P.length<2)P.push([P[0][0]+.3,P[0][1]]);const ce=P.length>3&&dist(P[0],P[P.length-1])<.02,q=[],n=P.length;
  const esq=(a,v,b)=>{const l1=dist(a,v),l2=dist(v,b);if(!l1||!l2){q.push(v);return}const k=Math.min(R,l1/2,l2/2),A=[v[0]+(a[0]-v[0])*k/l1,v[1]+(a[1]-v[1])*k/l1],B=[v[0]+(b[0]-v[0])*k/l2,v[1]+(b[1]-v[1])*k/l2],m=Math.max(4,Math.min(24,Math.ceil(k*9)));for(let i=0;i<=m;i++){const t=i/m,u=1-t;q.push([A[0]*u*u+2*v[0]*u*t+B[0]*t*t,A[1]*u*u+2*v[1]*u*t+B[1]*t*t])}};
  if(ce){for(let i=0;i<n-1;i++)esq(P[(i+n-2)%(n-1)],P[i],P[i+1]);q.push(q[0].slice())}else{q.push(P[0]);for(let i=1;i<n-1;i++)esq(P[i-1],P[i],P[i+1]);q.push(P[n-1])}
  let u=aLoLargo(q,.05);const m=u.length;for(let v=0;v<3;v++){const o=u.map(e=>e.slice()),R0=d&&d.modo==='fijo'?2:4;for(let i=0;i<m;i++){const R=ce?R0:Math.min(R0,i,m-1-i);let x=0,y=0;for(let k=-R;k<=R;k++){const e=o[ce?(i+k+m-1)%(m-1):i+k];x+=e[0];y+=e[1]}u[i]=[x/(2*R+1),y/(2*R+1)]}if(ce)u[m-1]=u[0].slice()}
  const L=[];let s=0;for(let i=0;i<m;i++){if(i)s+=dist(u[i],u[i-1]);const a=u[ce?(i+m-3)%(m-1):Math.max(0,i-2)],b=u[ce?(i+2)%(m-1):Math.min(m-1,i+2)];L.push([u[i][0],u[i][1],s,Math.atan2(b[1]-a[1],b[0]-a[0]),0])}
  const v=i=>ce?(i+m-1)%(m-1):Math.min(m-1,Math.max(0,i));for(let i=0;i<m;i++){const a=L[v(i-4)],b=L[v(i+4)];let g=b[3]-a[3];while(g>Math.PI)g-=2*Math.PI;while(g<-Math.PI)g+=2*Math.PI;L[i][4]=g/.4}
  let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(const e of L){x0=Math.min(x0,e[0]);y0=Math.min(y0,e[1]);x1=Math.max(x1,e[0]);y1=Math.max(y1,e[1])}
  c={L,total:s,W,ce,f,caja:[2*Math.max(-x0,x1)+W,2*Math.max(-y0,y1)+W]};memo.set(o.p,c);return c};
/* fi: puntas que no se afilan porque terminan dentro de otro igual (1 principio, 2 final) */
T.anchoTrazo=(o,s,fi=o.red?3:0)=>{const c=T.linea2(o),d=def(o.n),k=d&&d.capas.find(q=>q.punta==='aguda'||q.punta==='nave');if(!k||c.ce)return c.W;if(k.punta==='nave'){const T0=c.total,a=Math.min(T0*.34,c.W*1.1),b=Math.min(T0*.46,c.W*1.4);return s<a?c.W*(.70+.30*Math.sin(s/a*Math.PI/2)):s>T0-b?c.W*Math.pow(Math.max(0,1-Math.pow((s-T0+b)/b,2.15)),.72):c.W}const rd=Math.min(c.total/2,c.W*1.25),l=Math.min(fi&1?1e9:s,fi&2?1e9:c.total-s);return l<rd?c.W*Math.pow(Math.max(0,l/rd),.62):c.W};
/* línea de la borda de un barco trazado, en casillas propias: de popa a proa por un lado y de vuelta por el otro */
const bordaDe=o=>{const c=T.linea2(o),a=[],b=[];c.L.forEach((q,i)=>{const cola=c.total-q[2];if(i%4&&cola>.6&&i&&i<c.L.length-1)return;const h=T.anchoTrazo(o,q[2])/2;a.push([q[0]+Math.sin(q[3])*h,q[1]-Math.cos(q[3])*h]);b.unshift([q[0]-Math.sin(q[3])*h,q[1]+Math.cos(q[3])*h])});const p=[];for(const q of[...a,...b])if(!p.length||dist(q,p[p.length-1])>.03)p.push(q);if(dist(p[0],p[p.length-1])<.03)p.pop();return p};
T.bordaMapa=o=>{const p=bordaDe(o).map(alMapa(o));return[...p,p[0]]};
T.med=o=>T.esTira(o)?T.linea2(o).caja:T.medida(o.n);
/* la línea en casillas del mapa */
const alMapa=o=>{const a=(o.r||0)*G2,c=Math.cos(a)*o.s,s=Math.sin(a)*o.s,f=o.f?-1:1;return p=>[o.x+p[0]*f*c-p[1]*s,o.y+p[0]*f*s+p[1]*c]};
const enM=new WeakMap();T.trazoMapa=o=>{let l=enM.get(o);if(!l)enM.set(o,l=T.linea2(o).L.map(alMapa(o)));return l};
/* piezas sueltas que valen como trazos: los rieles y abismos de la paleta se funden con lo dibujado.
   [tipo (0 = se queda como pieza, solo se engancha), línea, línea...] en casillas de la pieza */
const RI={"mina_riel_recto_corto":["rieles",[-1,0,1,0]],"mina_riel_curva_45":["rieles",[-1.037,-0.236,-0.568,-0.19,-0.118,-0.054,0.297,0.168,0.661,0.466]],"mina_riel_curva_abierta":["rieles",[-1.894,-0.571,-1.476,-0.553,-1.061,-0.498,-0.652,-0.407,-0.252,-0.281,0.135,-0.121,0.506,0.072,0.859,0.297,1.191,0.552,1.5,0.835]],"mina_riel_desvio":["rieles",[-2.197,-0.718,2.203,-0.718],[-1.997,-0.718,-1.591,-0.699,-1.189,-0.643,-0.793,-0.55,-0.408,-0.421,-0.036,-0.257,0.319,-0.059,0.655,0.171,0.967,0.43,1.255,0.718,1.514,1.03]],"mina_riel_desvio_doble":["rieles",[-3,-1.206,3,-1.206],[-2.4,-1.206,-1.983,-1.17,-1.579,-1.061,-1.2,-0.884,-0.857,-0.645,-0.561,-0.349,-0.322,-0.006,-0.145,0.373,-0.036,0.777,0.0,1.194,0,1.894],[2.4,-1.206,1.983,-1.17,1.579,-1.061,1.2,-0.884,0.857,-0.645,0.561,-0.349,0.322,-0.006,0.145,0.373,0.036,0.777,-0.0,1.194,0,1.894]],"mina_riel_cruce":["rieles",[-1.5,0,1.5,0],[0,1.5,0,-1.5]],"mina_riel_tope":[0,[-1.05,-0.003,0.65,-0.003]],"mina_riel_enterrado":[0,[-2,0.026,2,0.026]],"mina_riel_enterrado_curva":[0,[-1.918,-0.559,-1.5,-0.541,-1.085,-0.486,-0.676,-0.395,-0.276,-0.269,0.111,-0.109,0.482,0.084,0.835,0.309,1.167,0.564,1.476,0.847]],"mina_riel_roto":[0,[-1.962,0.015,2.038,0.015]],"mina_tornamesa":[0,[-1.423,-0.003,1.417,-0.003]],"mina_puente_riel":["via_elevada",[-2,-0.003,2,-0.003]],"mina_puente_riel_curva":["via_elevada",[-2.012,-0.527,-1.594,-0.509,-1.179,-0.454,-0.77,-0.363,-0.37,-0.237,0.017,-0.077,0.388,0.116,0.741,0.341,1.073,0.596,1.382,0.879]],"cueva_rieles_rectos":["rieles",[-2,0,2,0]],"cueva_rieles_curva":["rieles",[-2.0,-0.4,-1.583,-0.364,-1.179,-0.255,-0.8,-0.078,-0.457,0.161,-0.161,0.457,0.078,0.8,0.255,1.179,0.364,1.583,0.4,2.0]]},HO={mina_abismo_grande:[5.2,[-.55,.05,.55,-.05]],mina_abismo_mediano:[3.2,[-.12,0,.12,.05]],mina_abismo_chico:[1.6,[-.05,0,.05,0]],mina_abismo_largo:[2.6,[-3.5,.05,-1,.12,1.2,-.1,3.5,.0],1]};
for(const n in RI)RI[n]=RI[n].map((l,i)=>i?[1,...l]:l);for(const n in HO)HO[n]=[[HO[n][0]/2.3,...HO[n][1]],HO[n][2]];
const virt=new WeakMap();T.comoTrazos=o=>{let l=virt.get(o);if(l)return l;const b={x:o.x,y:o.y,r:o.r||0,s:o.s||1,...(o.f?{f:o.f}:{}),...(o.z!=null?{z:o.z}:{}),...(o.o?{o:o.o}:{}),...(o.t?{t:o.t}:{}),pz:1};const q=RI[o.n],h=HO[o.n];l=q&&q[0]&&def('tira_'+q[0])?q.slice(1).map(p=>({...b,n:'tira_'+q[0],p})):h&&def('tira_grieta')?[{...b,n:'tira_grieta',p:h[0],...(h[1]?{}:{red:1})}]:[];virt.set(o,l);return l};
/* todos los trazos de un tipo, con los de las piezas */
T.trazosDe=n=>{const l=[];for(const id in T.E.obj){const o=T.E.obj[id];if(o.p){if(o.n===n)l.push([id,o])}else if(RI[o.n]||HO[o.n])for(const v of T.comoTrazos(o))if(v.n===n)l.push([id,v])}return l};
const cajaM=new WeakMap(),cajaDe=o=>{let c=cajaM.get(o);if(!c){c=[1e9,1e9,-1e9,-1e9];for(const p of T.trazoMapa(o)){c[0]=Math.min(c[0],p[0]);c[1]=Math.min(c[1],p[1]);c[2]=Math.max(c[2],p[0]);c[3]=Math.max(c[3],p[1])}cajaM.set(o,c)}return c};
/* punto más cercano de otro trazo: distancia y rumbo */
const cercaDe=(o,x,y,R)=>{const c=cajaDe(o);if(x<c[0]-R||y<c[1]-R||x>c[2]+R||y>c[3]+R)return null;const l=T.trazoMapa(o);let d=R*R,k=-1;for(let i=0;i<l.length;i+=2){const q=(l[i][0]-x)**2+(l[i][1]-y)**2;if(q<d){d=q;k=i}}if(k<0)return null;const a=l[Math.max(0,k-2)],b=l[Math.min(l.length-1,k+2)];return{d:Math.sqrt(d),a:Math.atan2(b[1]-a[1],b[0]-a[0]),i:k}};
const dentroDe=(o,l)=>{const m=T.trazoMapa(o);if(T.linea2(o).ce)return 0;let f=o.red?3:0;for(const q of l){if(q===o)continue;const R=T.linea2(q).W*q.s*.42;if(cercaDe(q,...m[0],R))f|=1;if(cercaDe(q,...m[m.length-1],R))f|=2}return f};
T.puntasUnidas=o=>dentroDe(o,T.trazosDe(o.n).map(e=>e[1]));
T.sobreTrazo=(o,x,y,m=0)=>{const c=T.linea2(o),R=Math.max(.16,c.W*o.s/2)+m;let d=1e9,k=0;c.L.map(alMapa(o)).forEach((p,i)=>{const q=Math.hypot(p[0]-x,p[1]-y);if(q<d){d=q;k=i}});return{toca:d<=R,d,i:k}};
/* crea el objeto a partir de puntos del mapa */
T.haceTira=(n,pts,q={})=>{let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(const p of pts){x0=Math.min(x0,p[0]);y0=Math.min(y0,p[1]);x1=Math.max(x1,p[0]);y1=Math.max(y1,p[1])}const r=v=>Math.round(v*100)/100,x=r((x0+x1)/2),y=r((y0+y1)/2),s=q.s||1,f=q.f?-1:1,p=[r(q.an||1)];for(const e of pts)p.push(r((e[0]-x)/s*f),r((e[1]-y)/s));const o={n,x,y,r:0,s,p};if(q.f)o.f=1;if(q.z!=null)o.z=q.z;if(q.o)o.o=q.o;if(q.t)o.t=q.t;return o};
const de=o=>({an:o.p[0],s:o.s,f:o.f,z:o.z,o:o.o,t:o.t});T.tiraDatos=de;

/* ---------- mallas ----------
   Cada trazo es una sola malla que se dobla con la línea: no hay rebanadas, así que no hay rayas.
   Vértice: x,y (casillas propias), u,v (imagen), e (distancia a la punta), o (distancia al centro) */
const en=(c,s)=>{const L=c.L,n=L.length-1;if(c.ce)s=((s%c.total)+c.total)%c.total;if(s<=0)return L[0];if(s>=c.total)return L[n];let a=Math.min(n-1,Math.max(0,Math.floor(s*20)));while(a>0&&L[a][2]>s)a--;while(a<n-1&&L[a+1][2]<=s)a++;const A=L[a],B=L[a+1],t=(s-A[2])/((B[2]-A[2])||1);let g=B[3]-A[3];while(g>Math.PI)g-=2*Math.PI;while(g<-Math.PI)g+=2*Math.PI;return[A[0]+(B[0]-A[0])*t,A[1]+(B[1]-A[1])*t,s,A[3]+g*t,A[4]+(B[4]-A[4])*t]};
const azar=(i,k)=>{let h=Math.imul(i+1,374761393)+Math.imul(k+7,668265263);h=Math.imul(h^(h>>>13),1274126177);return((h^(h>>>16))>>>0)/4294967296};
const CO=4; // columnas a lo ancho
function banda(c,s0,s1,fu,anch){ // tira entre s0 y s1; fu(s)=u; anch(s)=ancho
  const S=[s0];for(const p of c.L)if(p[2]>s0+.004&&p[2]<s1-.004)S.push(p[2]);S.push(s1);const V=[],F=[];S.forEach(s=>{const p=en(c,s),x=Math.sin(p[3]),y=Math.cos(p[3]),w=anch(s),k=p[4],l=c.ce?99:Math.min(s,c.total-s),f=[];
    for(let q=0;q<=CO;q++){const v=q/CO;let o=(v-.5)*w;if(k*o>.94)o=.94/k;f.push(p[0]-x*o,p[1]+y*o,fu(s),v,l,(v-.5)*w)}F.push(f)});
  for(let i=0;i+1<F.length;i++)for(let q=0;q<CO;q++){const A=F[i],B=F[i+1],a=q*6,b=a+6,P=(f,k)=>{for(let z=0;z<6;z++)V.push(f[k+z])};P(A,a);P(B,a);P(A,b);P(A,b);P(B,a);P(B,b)}return V}
const cuadro=(V,x,y,a,w,h,u0,u1)=>{const c=Math.cos(a),s=Math.sin(a),p=(i,j)=>V.push(x+(i-.5)*w*c-(j-.5)*h*s,y+(i-.5)*w*s+(j-.5)*h*c,u0+(u1-u0)*i,j,9,0);p(0,0);p(1,0);p(0,1);p(0,1);p(1,0);p(1,1)};
const mallas=new WeakMap();
function malla(o,d){ // -> [{t:imagen,v:Float32Array,m:modo}] o null si falta una imagen
  let M=mallas.get(o.p);if(M)return M;const c=T.linea2(o),T0=c.total,fp=d.modo==='prop'?c.f:1,fw=d.modo==='fijo'?1:c.f;M={sombra:null,capas:[]};
  for(const k of d.capas){if(!k.i||k.t==='orla'||k.t==='bordo')continue;const t=textura(k.i,k.co),pu=k.p?textura(k.p):null;if(!t||k.p&&!pu)return null;
    if(k.t==='dobla'){const W=t.W*fw;let P=t.L*fp,cl=pu?pu.L*fp:0;if(pu)cl*=Math.min(1,T0*.48/cl);const cu=T0-2*cl;if(k.ent||c.ce){const n=Math.max(1,Math.round(cu/P));if(cu/n/P>.55)P=cu/n}
      const nv=!c.ce&&k.punta==='nave',rd=!c.ce&&k.punta==='aguda'?Math.min(T0/2,W*1.25):0,an=s=>{if(nv)return T.anchoTrazo(o,s);if(!rd)return W;const l=Math.min(s,T0-s);return l<rd?W*Math.pow(Math.max(0,l/rd),.62):W};
      M.capas.push({t,v:new Float32Array(banda(c,cl,T0-cl,s=>(s-cl)/P,an)),r:!c.ce&&k.punta==='redonda'?W/2-.12*fw:0});
      if(pu){M.capas.push({t:pu,fijo:1,v:new Float32Array(banda(c,0,cl,s=>s/cl,an))});M.capas.push({t:pu,fijo:1,v:new Float32Array(banda(c,T0-cl,T0,s=>(T0-s)/cl,an))})}}
    else{const w=t.L/k.n,h=t.W*(k.y||k.orilla!=null?1:fw),paso=k.cada*fp,L=[],V=[];
      if(k.puntas){if(!c.ce)L.push(k.orilla,T0-k.orilla)}
      else if(k.orilla!=null){const a=c.ce?0:Math.min(k.orilla,T0/2),l=T0-2*a,n=Math.max(1,Math.round(l/paso));for(let i=0;i<=n-(c.ce?1:0);i++)L.push(a+l*i/n)}
      else if(k.cubre){let s=0;const l=[];while(s<T0){const u=paso/(1+Math.abs(en(c,s+paso/2)[4])*c.W/2);l.push(s+u/2);s+=u}for(const v of l)L.push(v*T0/s)}
      else{const n=Math.max(1,Math.round(T0/paso));for(let i=0;i<n;i++)L.push((i+.5)*T0/n)}
      const id=Math.round(Math.abs(o.p[1]*31+o.p[2]*17)*10)|0,sp=k.y||k.orilla!=null?1:fp;
      L.forEach((s,i)=>{const e=en(c,s);for(const y0 of k.y||[0]){const v=Math.min(k.n-1,azar(i,id+(y0>0?5:0))*k.n|0),a=e[3]+(k.giro?(azar(i,id+99)-.5)*2*k.giro*G2:0),y=y0*fw+(k.corre?(azar(i,id+55)-.5)*2*k.corre*fp:0);cuadro(V,e[0]-Math.sin(e[3])*y,e[1]+Math.cos(e[3])*y,a,w*sp,h,v/k.n,(v+1)/k.n)}});
      M.capas.push({t,fijo:1,v:new Float32Array(V),so:k.so||0})}}
  if(d.so&&M.capas[0]){const k=d.capas[0],t=M.capas[0].t;let W=c.W;if(k.i[0]==='#')W=t.vis;else if(k.t==='dobla'&&!k.punta)W=Math.min(W,t.W*t.vis*fw);const b=d.so*1.5;M.sombra={W:W/2,b,so:d.so,v:new Float32Array(banda(c,0,T0,()=>0,()=>W+2*b))}}
  mallas.set(o.p,M);return M}

/* ---------- con la tarjeta gráfica (malla.js): mallas en casillas propias, no dependen del acercamiento ---------- */
const mem=new WeakMap(),EX=.42;
function sitios(o,c,d,k){ // dónde va cada pieza suelta: {x,y,a,s,y0,i}
  const fp=d.modo==='prop'?c.f:1,fw=d.modo==='fijo'?1:c.f,W=c.W,T0=c.total,l=[],paso=k.cada*fp,sal=[];
  if(k.puntas){if(!c.ce)l.push(k.orilla,T0-k.orilla)}
  else if(k.orilla!=null){const a=c.ce?0:Math.min(k.orilla,T0/2),L=T0-2*a,n=Math.max(1,Math.round(L/paso));for(let i=0;i<=n-(c.ce?1:0);i++)l.push(a+L*i/n)}
  else if(k.cubre){let s=0;const q=[];while(s<T0){const u=paso/(1+Math.abs(en(c,s+paso/2)[4])*W/2);q.push(s+u/2);s+=u}for(const e of q)l.push(e*T0/s)}
  else{const n=Math.max(1,Math.round(T0/paso));for(let i=0;i<n;i++)l.push((i+.5)*T0/n)}
  const id=Math.round(Math.abs(o.p[1]*31+o.p[2]*17)*10)|0;
  l.forEach((s,i)=>{const e=en(c,s);for(const y of k.y||[0]){const y0=y*fw+(k.corre?(azar(i,id+55)-.5)*2*k.corre*fp:0);sal.push({x:e[0]-Math.sin(e[3])*y0,y:e[1]+Math.cos(e[3])*y0,a:e[3]+(k.giro?(azar(i,id+99)-.5)*2*k.giro*G2:0),s,y0,i:Math.min(k.n-1,azar(i,id+(y>0?5:0))*k.n|0)})}});return sal}
function finas(o,fi=0){let mm=mem.get(o.p);if(!mm)mem.set(o.p,mm=[]);let m=mm[fi];if(m)return m;const d=def(o.n),c=T.linea2(o),T0=c.total,cinta=T.malla.cinta;m={capas:[],lista:true};
  const mu=s=>{const e=en(c,s);return{x:e[0],y:e[1],s,a:e[3],k:e[4],h:c.W/2}},corr=(a,b)=>{const l=[mu(a)];for(let i=1;i<c.L.length;i++){const e=c.L[i];if(e[2]<=a+.004||e[2]>=b-.004)continue;if(i%2&&Math.abs(e[4])<.35)continue;l.push({x:e[0],y:e[1],s:e[2],a:e[3],k:e[4],h:c.W/2})}l.push(mu(b));if(c.ce&&b>=T0-1e-6){const z=l[l.length-1],q=c.L[0];z.a=q[3];z.x=q[0];z.y=q[1];z.k=q[4]}return l};
  const aguda=!c.ce&&d.capas.some(k=>k.punta==='aguda'||k.punta==='nave'),pico=l=>{if(aguda)for(const q of l)q.h=T.anchoTrazo(o,q.s,fi)/2;return l},larga=pico(corr(0,T0));
  if(aguda&&d.capas[0].t==='funde'){ // la punta unida a otro termina redonda, la libre en pico
    for(const f of[0,1]){const q=f?larga[larga.length-1]:larga[0],un=fi>>f&1,W=c.W/2,g=f?1:-1,l=[];for(let i=1;i<=(un?7:1);i++){const e=un?W*i/7:EX;l.push({...q,k:0,x:q.x+g*Math.cos(q.a)*e,y:q.y+g*Math.sin(q.a)*e,s:q.s+g*e,h:un?W*Math.sqrt(Math.max(0,1-(i/7)**2)):0})}f?larga.push(...l):larga.unshift(...l.reverse())}}
  else if(!c.ce){const a=larga[0],b=larga[larga.length-1],e=(d.capas[0].t==='funde'?c.W/2:EX)+EX;larga.unshift({...a,k:0,x:a.x-Math.cos(a.a)*e,y:a.y-Math.sin(a.a)*e,s:-e});larga.push({...b,k:0,x:b.x+Math.cos(b.a)*e,y:b.y+Math.sin(b.a)*e,s:T0+e})}
  m.ancha=cinta(larga,EX);m.sombra=W=>cinta(larga.map(q=>({...q,h:q.h*Math.min(1,W/c.W)})),EX);
  for(const k of d.capas){const ff=d.modo==='prop'?c.f:1,fw=d.modo==='fijo'?1:c.f,sal=[];m.capas.push(sal);if(k.t==='funde')continue;const t=textura(k.i,k.co),pu=k.p?textura(k.p):null;if(!t||k.p&&!pu){m.lista=false;continue}const ti={clave:k.i,img:t.c[0]};
    if(k.t==='dobla'){let cl=pu&&!c.ce?pu.L*ff:0;const kp=cl?Math.min(1,T0*.48/cl):1;cl*=kp;const cu=T0-2*cl;let P=t.L*ff;if(k.ent||c.ce){const n=Math.max(1,Math.round(cu/P));if(cu/n/P>.55)P=cu/n}
      const an=(l,W)=>{for(const q of l)q.h*=W*fw/c.W;return l},hw=c.W/2;const me=an(pico(corr(cl,T0-cl)),t.W);if(d.g==='via'&&!c.ce)for(const f of[0,1]){const q=f?me[me.length-1]:me[0],g=f?.035:-.035;q.x+=Math.cos(q.a)*g;q.y+=Math.sin(q.a)*g} // un pelito de más, para que no quede luz entre dos puntas
      sal.push({...ti,rep:1,v:cinta(me,0,s=>(s-cl)/P,hw)});if(k.alto)sal[sal.length-1]={...ti,rep:2,v:cinta(pico(corr(0,T0)),0,s=>s/t.L,hw,k.alto)};if(cl){const z={clave:k.p,img:pu.c[0],rep:0};sal.push({...z,v:cinta(an(corr(0,cl),pu.W),0,s=>s/cl,hw)},{...z,v:cinta(an(corr(T0-cl,T0),pu.W),0,s=>(T0-s)/cl,hw)})}}
    else if(k.t==='cada'){const w=t.L/k.n,su=k.y||k.orilla!=null,sp=su?1:ff,h=t.W*(su?1:fw)/2,ww=w*sp/2,v=[];for(const q of sitios(o,c,d,k)){const co=Math.cos(q.a),si=Math.sin(q.a),P=(u,e,U,V)=>[q.x+u*co-e*si,q.y+u*si+e*co,q.s+u,q.y0+e,c.W/2,U,V],u0=q.i/k.n,u1=(q.i+1)/k.n,A=P(-ww,-h,u0,0),B=P(ww,-h,u1,0),C=P(-ww,h,u0,1),D=P(ww,h,u1,1);v.push(...A,...B,...C,...C,...B,...D)}sal.push({...ti,rep:0,v:new Float32Array(v),so:k.so||0,sit:d.cruza?sitios(o,c,d,k):null})}
    else if(k.t==='bordo'){ // tira que sigue la borda del barco, con esquinas en la popa
      const p=bordaDe(o),n=p.length,an=i=>{const a=p[(i+n)%n],b=p[(i+1)%n];return Math.atan2(b[1]-a[1],b[0]-a[0])-Math.PI/2},l=[];for(let i=0;i<=n;i++){const a0=an(i-1),a1=a0+vuelta(an(i)-a0),q=p[i%n],m=Math.abs(a1-a0)>.45?6:0;if(i===n){l.push([...q,a0]);break}if(i===0){l.push([...q,a1]);continue}if(m)for(let z=0;z<=m;z++)l.push([...q,a0+(a1-a0)*z/m]);else l.push([...q,(a0+a1)/2])}
      {const a0=an(n-1),a1=a0+vuelta(an(0)-a0);for(let z=1;z<=6;z++)l.push([...p[0],a0+(a1-a0)*z/6])}
      let s=0;const S=[0];for(let i=1;i<l.length;i++){s+=Math.max(dist(l[i-1],l[i]),.02);S.push(s)}const N=Math.max(1,Math.round(s/t.L)),H=t.W/2,v=[],P=(q,u,e,V)=>[q[0]+Math.cos(q[2])*e,q[1]+Math.sin(q[2])*e,0,0,10,u,V];for(let i=1;i<l.length;i++){const u0=S[i-1]/s*N,u1=S[i]/s*N,A=P(l[i-1],u0,H,0),B=P(l[i],u1,H,0),C=P(l[i-1],u0,-H,1),E=P(l[i],u1,-H,1);v.push(...A,...B,...C,...C,...B,...E)}sal.push({...ti,rep:1,v:new Float32Array(v)})}
    else if(k.t==='orla'){ // matas alrededor de todo el contorno, puntas incluidas
      const W=c.W/2,a=[],b=[];for(const q of pico(corr(0,T0))){const lim=q.k?.94/Math.abs(q.k):99,w=q.h;a.push([q.x,q.y,q.a-Math.PI/2,q.k<0?Math.min(w,lim):w]);b.unshift([q.x,q.y,q.a+Math.PI/2,q.k>0?Math.min(w,lim):w])}const vu=q=>{const l=[];if(q[3]<.2)return l;for(let i=1;i<14;i++)l.push([q[0],q[1],q[2]+Math.PI*i/14,q[3]]);return l};
      for(const l of c.ce?[a,b]:[[...a,...vu(a[a.length-1]),...b,...vu(b[b.length-1]),a[0]]]){let s=0;const S=[0],F=q=>[q[0]+Math.cos(q[2])*q[3],q[1]+Math.sin(q[2])*q[3]];for(let i=1;i<l.length;i++){s+=dist(F(l[i-1]),F(l[i]));S.push(s)}const n=Math.max(1,Math.round(s/t.L)),v=[],H=t.W/2,D0=.05-H,D1=.05+H,P=(q,u,e,V)=>[q[0]+Math.cos(q[2])*(q[3]-e),q[1]+Math.sin(q[2])*(q[3]-e),0,10-e,10,u,V];for(let i=1;i<l.length;i++){const u0=S[i-1]/s*n,u1=S[i]/s*n,A=P(l[i-1],u0,D0,0),B=P(l[i],u1,D0,0),C=P(l[i-1],u0,D1,1),E=P(l[i],u1,D1,1);v.push(...A,...B,...C,...C,...B,...E)}sal.push({...ti,rep:1,v:new Float32Array(v)})}}}
  if(m.lista)mm[fi]=m;return m}
/* vías que se cruzan o se separan: un solo juego de durmientes y el corte por donde pasa la rueda de la otra */
function cruces(V){const os=V.map(q=>q.o),rel=(i,x,y,a,R)=>{const l=[];for(let j=0;j<os.length;j++){if(j===i)continue;const c=cercaDe(os[j],x,y,R*os[j].s);if(c){const m=T.trazoMapa(os[j]),e=m[c.i];if((c.i<3||c.i>m.length-4)&&Math.abs((x-e[0])*Math.cos(c.a)+(y-e[1])*Math.sin(c.a))>.16)continue} // más allá de su punta no cuenta
      if(c)l.push({j,d:c.d/os[j].s,s:Math.abs(Math.sin(a-c.a))})}return l};
  return V.map((q,i)=>{const f=alMapa(q.o),gi=(q.o.r||0)*G2,rum=a=>q.o.f?gi+Math.PI-a:gi+a;let hay=false;const L=q.c.L,fl=new Uint8Array(L.length);for(let k=0;k<L.length;k+=3){const p=f(L[k]),x=rel(i,p[0],p[1],rum(L[k][3]),1).some(e=>e.s>.34);if(x){hay=true;for(let z=Math.max(0,k-3);z<Math.min(L.length,k+4);z++)fl[z]=1}}
    let an=q.m.ancha;if(hay){an=an.slice();for(let k=0;k<an.length;k+=7){const z=Math.round(an[k+2]*20);an[k+5]=z>=0&&z<L.length&&fl[z]?1:0}}
    return{ancha:an,quita:e=>{const o=[];e.sit.forEach((t,n)=>{const p=f([t.x,t.y]);let corta=false;for(const c of rel(i,p[0],p[1],rum(t.a),1.35)){if(c.s>.55){if(c.d<.8&&c.j<i)return}else if(c.d<.5){if(c.j<i)return}else corta=true}const v=e.v.slice(n*42,n*42+42);if(!corta)for(let k=4;k<42;k+=7)v[k]=99;o.push(v)});return T.malla.junta(o)}}})}
function conGL(g,grupos,v,z,H,M,mat){let pend=0;const sc=Math.hypot(M.a,M.b),Z=z*sc,pasos=[],cj=[1e9,1e9,-1e9,-1e9];
  for(const l of grupos){const d=def(l[0].n),V=[],cg=[1e9,1e9,-1e9,-1e9],p0=pasos.length;for(const o of l){const B=mat(o),c=T.linea2(o),w=c.caja[0]/2+.6,h=c.caja[1]/2+.6,X=Math.abs(B.a)*w+Math.abs(B.c)*h,Y=Math.abs(B.b)*w+Math.abs(B.d)*h;if(B.e+X<0||B.f+Y<0||B.e-X>H[0]||B.f-Y>H[1])continue;for(const q of[cj,cg]){q[0]=Math.min(q[0],B.e-X);q[1]=Math.min(q[1],B.f-Y);q[2]=Math.max(q[2],B.e+X);q[3]=Math.max(q[3],B.f+Y)}V.push({B,c,o})}if(!V.length)continue;const agu=d.capas.some(k=>k.punta==='aguda');for(const q of V){q.m=finas(q.o,agu?dentroDe(q.o,l):0);if(!q.m.lista)pend++}const cr=d.cruza&&V.length>1?cruces(V):null;
    if(d.so){let W=1e9;const k=d.capas[0];if(k.t==='dobla'){const t=textura(k.i,k.co);if(t)W=t.vis*t.W}pasos.push({t:'sombra',l:V.flatMap(q=>{const f=d.modo==='fijo'?1:q.c.f,vv=q.m.so||(q.m.so=q.m.sombra(Math.min(q.c.W,W*f))),S=d.so*Z*q.o.s,b={B:q.B,v:vv,total:q.c.total,punta:q.c.ce?0:2};return[{...b,suave:.05+d.so*.5,al:.40,dx:S*.3,dy:S*.3},{...b,suave:.07+d.so*.9,al:.34,dx:S,dy:S}]})})}
    const fun=d.capas.find(k=>k.t==='funde');if(fun||d.une||cr)pasos.push({t:'mascara',suave:fun?.22*Z:0,huella:fun&&fun.huella||0,l:V.map((q,i)=>({B:q.B,v:cr?cr[i].ancha:q.m.ancha,total:q.c.total,punta:q.c.ce||agu?0:fun?1:2}))});
    d.capas.forEach((k,i)=>{if(k.t==='funde'){const r=T.imgSuelo(k.suelo);if(!r||!r.ok){pend++;return}const D=(M.a*M.d-M.b*M.c)*z;pasos.push({t:'funde',clave:'s:'+k.suelo,img:r.bm,cas:k.cas,z:Z,tono:k.tono,borde:k.borde,hoyo:k.hoyo||0,org:[M.e-(v.x*M.a+v.y*M.c)*z,M.f-(v.x*M.b+v.y*M.d)*z],inv:[M.d/D,-M.b/D,-M.c/D,M.a/D]});return}
      const L=[],S=[];for(let j=0;j<V.length;j++){const q=V[j];for(const e of q.m.capas[i]||[]){const b={B:q.B,v:cr&&e.sit?cr[j].quita(e):e.v,total:q.c.total,punta:q.c.ce?0:2,clave:e.clave,img:e.img,rep:e.rep};if(e.so)S.push({...b,negro:1,al:.42,dx:e.so*Z*q.o.s,dy:e.so*Z*q.o.s});L.push(b)}}const une=k.t==='orla'?2:d.une?1:cr?(k.t==='cada'?1:4):0;if(S.length)pasos.push({t:'tex',z:Z,une,l:S});if(L.length)pasos.push({t:'tex',z:Z,une,l:L})});if(d.une&&d.g!=='ter'&&V.length>1)pasos.push({t:'tex',z:Z,une:3,l:V.flatMap(q=>(q.m.capas[d.capas.findIndex(k=>k.t==='dobla')]||[]).map(e=>({B:q.B,v:e.v,total:q.c.total,punta:q.c.ce?0:2,clave:e.clave,img:e.img,rep:e.rep,al:d.g==='alf'?.35:.6})))});for(let i=p0;i<pasos.length;i++)pasos[i].caja=cg}
  if(cj[2]<=cj[0])return pend;return T.malla.pinta(g,[Math.max(0,cj[0]),Math.max(0,cj[1]),Math.min(H[0],cj[2]),Math.min(H[1],cj[3])],pasos,Z*.75)?pend:-1}
/* sin tarjeta gráfica: los caminos que se funden, con su suelo repetido y la orilla lisa */
function capaFunde(g,l,L,k,v,z,mat){const r=T.imgSuelo(k.suelo);if(!r||!r.ok)return false;const c=lienzo(g.canvas.width,g.canvas.height),x=c.getContext('2d');x.lineCap=x.lineJoin='round';l.forEach((o,i)=>{const b=mat(o);x.setTransform(b.a,b.b,b.c,b.d,b.e,b.f);x.beginPath();L[i].L.forEach((p,q)=>x[q?'lineTo':'moveTo'](p[0],p[1]));x.lineWidth=L[i].W;x.stroke()});const hoyo=()=>{if(!k.hoyo)return;x.globalCompositeOperation='source-atop';l.forEach((o,i)=>{const b=mat(o);x.setTransform(b.a,b.b,b.c,b.d,b.e,b.f);x.beginPath();L[i].L.forEach((p,q)=>x[q?'lineTo':'moveTo'](p[0],p[1]));x.lineWidth=L[i].W*.66;x.strokeStyle='#040303';x.stroke()});x.setTransform(1,0,0,1,0,0)};
  x.setTransform(1,0,0,1,0,0);x.globalCompositeOperation='source-in';const p=x.createPattern(r.bm,'repeat'),e=k.cas*z/r.w;p.setTransform(new DOMMatrix([e,0,0,e,v[0],v[1]]));x.fillStyle=p;x.fillRect(0,0,c.width,c.height);if(k.tono){x.globalCompositeOperation='source-atop';x.fillStyle='rgba(255,235,200,.2)';x.fillRect(0,0,c.width,c.height)}hoyo();g.drawImage(c,0,0);return true}

/* ---------- sin tarjeta gráfica: la misma malla, punto por punto ---------- */
const pix=(t,q)=>{t.px=t.px||[];if(!t.px[q]){const c=t.c[q];t.px[q]={w:c.width,h:c.height,d:c.getContext('2d',{willReadFrequently:true}).getImageData(0,0,c.width,c.height).data}}return t.px[q]};
function sinGL(g,L,x0,y0,w,h){const c=lienzo(w,h),x=c.getContext('2d'),im=x.createImageData(w,h),D=im.data,F=new Float32Array(w*h*4),paso=(a,b)=>{const t=Math.min(1,Math.max(0,(b-a[0])/(a[1]-a[0])));return t*t*(3-2*t)};
  for(const q of L){const B=q.B,v=q.v,N=v.length/6,tx=q.t;let im=null;if(tx){const k=tx.c[0].height/tx.W/B.z;im=pix(tx,Math.min(4,Math.max(0,Math.round(Math.log2(Math.max(1,k))))))}
    for(let i=0;i<N;i+=3){const X=[],Y=[];for(let k=0;k<3;k++){const o=(i+k)*6;X.push(B.a*v[o]+B.c*v[o+1]+B.e+q.dx-x0);Y.push(B.b*v[o]+B.d*v[o+1]+B.f+q.dx-y0)}let ar=(X[1]-X[0])*(Y[2]-Y[0])-(X[2]-X[0])*(Y[1]-Y[0]);if(!ar)continue;
      const a0=Math.max(0,Math.ceil(Math.min(...X)-.5)),a1=Math.min(w-1,Math.floor(Math.max(...X)-.5)),b0=Math.max(0,Math.ceil(Math.min(...Y)-.5)),b1=Math.min(h-1,Math.floor(Math.max(...Y)-.5)),o=i*6;
      const sg=ar>0?1:-1,inc=k=>{const m=(k+1)%3,n=(k+2)%3,dx=(X[n]-X[m])*sg,dy=(Y[n]-Y[m])*sg;return dy<0||dy===0&&dx>0},I=[inc(0),inc(1),inc(2)];
      for(let y=b0;y<=b1;y++)for(let xx=a0;xx<=a1;xx++){const px=xx+.5,py=y+.5,w0=((X[1]-px)*(Y[2]-py)-(X[2]-px)*(Y[1]-py))/ar,w1=((X[2]-px)*(Y[0]-py)-(X[0]-px)*(Y[2]-py))/ar,w2=1-w0-w1;if(w0<0||w1<0||w2<0||w0===0&&!I[0]||w1===0&&!I[1]||w2===0&&!I[2])continue;
        const f=k=>v[o+k]*w0+v[o+6+k]*w1+v[o+12+k]*w2,e=f(4),of=f(5);let r,gg,b,a;
        if(q.m===2){a=.44*paso([-q.b,q.b*.7],Math.min(q.r-Math.abs(of),e+q.b*.2));r=.02*a;gg=.03*a;b=.04*a}
        else{let u=f(2);u=q.fijo?Math.min(.9999,Math.max(0,u)):u-Math.floor(u);const fx=u*im.w-.5,fy=Math.min(im.h-1,Math.max(0,f(3)*im.h-.5)),i0=Math.floor(fx),j0=Math.floor(fy),p=fx-i0,s=fy-j0;r=gg=b=a=0;
          for(let n=0;n<4;n++){const ii=q.fijo?Math.min(im.w-1,Math.max(0,i0+(n&1))):(i0+(n&1)+im.w)%im.w,jj=Math.min(im.h-1,j0+(n>>1)),k=(jj*im.w+ii)*4,m=(n&1?p:1-p)*(n>>1?s:1-s)*im.d[k+3]/255;a+=m;r+=im.d[k]/255*m;gg+=im.d[k+1]/255*m;b+=im.d[k+2]/255*m}
          if(q.m===1){a*=.42;r=.02*a;gg=.03*a;b=.04*a}else if(q.r>0&&e<q.r){const wv=.05*Math.sin(of*9+e*5)+.035*Math.sin(of*21-e*13),k=paso([-.1,.1],q.r-Math.hypot(Math.max(q.r-e,0),of)+wv);r*=k;gg*=k;b*=k;a*=k}}
        if(a<.002)continue;const k=(y*w+xx)*4,m=1-a;F[k]=r+F[k]*m;F[k+1]=gg+F[k+1]*m;F[k+2]=b+F[k+2]*m;F[k+3]=a+F[k+3]*m}}}
  for(let k=0;k<F.length;k+=4){const a=F[k+3];if(a>0){D[k]=F[k]/a*255;D[k+1]=F[k+1]/a*255;D[k+2]=F[k+2]/a*255;D[k+3]=a*255}}x.putImageData(im,0,0);g.drawImage(c,x0,y0)}

/* grupos: [[trazos del mismo tipo], ...]; cada grupo va capa por capa, para que cruces y uniones queden limpios */
const guard=[];let zAnt=0,zT=0,zR=0;
T.pintaTiras=(g,gr,v,z,H)=>{let pend=0;const M=g.getTransform?g.getTransform():{a:1,b:0,c:0,d:1,e:0,f:0};H=H||[g.canvas.width,g.canvas.height];gr=gr.filter(l=>def(l[0].n));
  const mat=o=>{const a=(o.r||0)*G2,c=Math.cos(a)*o.s*z,s=Math.sin(a)*o.s*z,f=o.f?-1:1,x=(o.x-v.x)*z,y=(o.y-v.y)*z,q=(u,w)=>[M.a*u+M.c*w,M.b*u+M.d*w],P=q(c*f,s*f),Q=q(-s,c),E=q(x,y);return{a:P[0],b:P[1],c:Q[0],d:Q[1],e:E[0]+M.e,f:E[1]+M.f,z:z*o.s*Math.hypot(M.a,M.b)}};
  if(!sinT&&T.malla&&T.malla.viva()){
    /* en la pantalla se guarda lo dibujado, con un margen: pasear, acercar o mover otra pieza no lo vuelve a calcular */
    if(g.canvas.id!=='c'||M.b||M.c||M.a!==1||!gr.length){const n=conGL(g,gr,v,z,H,M,mat);if(n>=0)return n}
    else{const li=gr.flat(),ig=e=>e.li.length===li.length&&e.li.every((o,i)=>o===li[i]),pega=e=>{const k=z/e.z;g.imageSmoothingQuality='low';g.drawImage(e.c,0,0,e.w,e.h,Math.round((e.x-v.x)*z+M.e),Math.round((e.y-v.y)*z+M.f),e.w*k,e.h*k)},cubre=e=>e.todo||e.x<=v.x+1e-6&&e.y<=v.y+1e-6&&e.x+e.w/e.z>=v.x+H[0]/z-1e-6&&e.y+e.h/e.z>=v.y+H[1]/z-1e-6;
      let e=guard.find(ig);const ya=performance.now();if(z!==zAnt){zAnt=z;zT=ya}
      if(e){guard.splice(guard.indexOf(e),1);guard.push(e);if(cubre(e)){if(e.z===z||ya-zT<140&&z/e.z<2.5&&z/e.z>.4){pega(e);if(e.z!==z){clearTimeout(zR);zR=setTimeout(()=>T.alCargar(),170)}return 0}}}
      const mx=Math.min(H[0]*.15,300),my=Math.min(H[1]*.15,300),c=e?e.c:guard.length>5?guard.shift().c:document.createElement('canvas'),w=Math.ceil(H[0]+2*mx),h=Math.ceil(H[1]+2*my);if(c.width!==w||c.height!==h){c.width=w;c.height=h}else c.getContext('2d').clearRect(0,0,w,h);
      const a={x:v.x-Math.round(mx)/z,y:v.y-Math.round(my)/z},v0=v;v=a;const n=conGL(c.getContext('2d'),gr,a,z,[w,h],{a:1,b:0,c:0,d:1,e:0,f:0},o=>{const m=mat(o);m.e-=M.e;m.f-=M.f;return m});v=v0;
      if(n>=0){const q={li,c,x:a.x,y:a.y,w,h,z};if(e)guard.splice(guard.indexOf(e),1);if(!n)guard.push(q);pega(q);return n}}}
  if(gr.length>1){for(const l of gr)pend+=T.pintaTiras(g,[l],v,z,H);return pend}
  if(gr.length){const d=def(gr[0][0].n),k=d.capas.find(q=>q.t==='funde');if(k){g.save();g.setTransform(1,0,0,1,0,0);const q=capaFunde(g,gr[0],gr[0].map(T.linea2),k,[M.e-v.x*z*M.a,M.f-v.y*z*M.d],z*Math.hypot(M.a,M.b),mat);g.restore();return q?0:1}}
  const L=[];let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;
  for(const os of gr){const d=def(os[0].n);if(!d)continue;const A=[];for(const o of os){const a=(o.r||0)*G2,c=Math.cos(a)*o.s*z,s=Math.sin(a)*o.s*z,f=o.f?-1:1,x=(o.x-v.x)*z,y=(o.y-v.y)*z,q=(u,w)=>[M.a*u+M.c*w,M.b*u+M.d*w],P=q(c*f,s*f),Q=q(-s,c),E=q(x,y),B={a:P[0],b:P[1],c:Q[0],d:Q[1],e:E[0]+M.e,f:E[1]+M.f,z:z*o.s*Math.hypot(M.a,M.b)};
      const cj=T.linea2(o).caja,mw=cj[0]/2+.5,mh=cj[1]/2+.5,hx=Math.abs(B.a)*mw+Math.abs(B.c)*mh,hy=Math.abs(B.b)*mw+Math.abs(B.d)*mh;if(B.e+hx<0||B.f+hy<0||B.e-hx>H[0]||B.f-hy>H[1])continue;
      const m=malla(o,d);if(!m){pend++;continue}x0=Math.min(x0,B.e-hx);y0=Math.min(y0,B.f-hy);x1=Math.max(x1,B.e+hx);y1=Math.max(y1,B.f+hy);A.push([B,m])}
    for(const[B,m]of A)if(m.sombra)L.push({B,v:m.sombra.v,m:2,r:m.sombra.W,b:m.sombra.b,dx:m.sombra.so*.8*B.z});
    if(A.length)A[0][1].capas.forEach((_,i)=>{for(const[B,m]of A){const k=m.capas[i];if(k&&k.so)L.push({B,v:k.v,t:k.t,fijo:k.fijo,m:1,dx:k.so*B.z})}for(const[B,m]of A){const k=m.capas[i];if(k)L.push({B,v:k.v,t:k.t,fijo:k.fijo,m:0,r:k.r,dx:0})}})}
  x0=Math.max(0,Math.floor(x0));y0=Math.max(0,Math.floor(y0));x1=Math.min(H[0],Math.ceil(x1));y1=Math.min(H[1],Math.ceil(y1));if(!L.length||x1<=x0||y1<=y0)return pend;
  g.save();g.setTransform(1,0,0,1,0,0);sinGL(g,L,x0,y0,x1-x0,y1-y0);g.restore();return pend};
let sinT=false;T.sinTarjeta=()=>{sinT=true};
/* muestra para el panel */
T.muestraTira=(n,lado=128)=>{const d=def(n),c=document.createElement('canvas');c.width=c.height=lado;const an=d.modo==='fijo'?.8:d.an,z=lado/Math.max(1.9,an*2.35),m=lado/z,l=m/2+.6;const p=[];for(let i=0;i<=16;i++){const t=i/16*2-1;p.push([m/2+t*l*.86,m/2-t*l*.62-Math.sin(t*2.6)*m*.09])}const o=T.haceTira(n,p.map(q=>[q[0],q[1]]));const f=T.pintaTiras(c.getContext('2d'),[[o]],{x:0,y:0},z);return f?null:c};

/* ---------- armar, unir, cortar ---------- */
const puntas=o=>{const l=T.trazoMapa(o);return[l[0],l[l.length-1]]};
const crudo=o=>{const f=alMapa(o),P=[];for(let i=1;i+1<o.p.length;i+=2)P.push(f([o.p[i],o.p[i+1]]));return P};
/* si empiezas en la punta de otro igual, lo sigues; si empiezas a media línea, sales de ella */
const esVia=n=>{const d=def(n);return !!d&&d.g==='via'};
/* extremos de una vía o pieza de riel: [{x,y,a (hacia afuera)}] */
const extremos=o=>{const l=T.trazoMapa(o),n=l.length-1,d=(p,q)=>Math.atan2(p[1]-q[1],p[0]-q[0]);return T.linea2(o).ce?[]:[{x:l[0][0],y:l[0][1],a:d(l[0],l[Math.min(n,3)])},{x:l[n][0],y:l[n][1],a:d(l[n],l[Math.max(0,n-3)])}]};
T.puertos=o=>{if(o.p)return esVia(o.n)?extremos(o):[];const q=RI[o.n];if(!q)return[];const vs=q.slice(1).map(p=>({n:'tira_rieles',x:o.x,y:o.y,r:o.r||0,s:o.s||1,f:o.f,p})),out=[];vs.forEach((v,i)=>{for(const e of extremos(v)){if(vs.some((u,j)=>{if(j===i)return false;const c=cercaDe(u,e.x,e.y,.4*(o.s||1));if(!c)return false;const n=T.trazoMapa(u).length;return c.i>4&&c.i<n-5||j<i}))continue;out.push(e)}});return out};
const puertosLibres=no=>{const l=[];for(const id in T.E.obj){if(no&&no.has(id))continue;const o=T.E.obj[id];for(const e of T.puertos(o))l.push(e)}return l.filter((e,i)=>!l.some((q,j)=>j!==i&&Math.hypot(q.x-e.x,q.y-e.y)<.12))};
/* acomoda una pieza de riel (o una vía entera) para que su punta caiga justo en otra: gira y se arrima */
T.arrimaVia=(o,no,libre)=>{const mis=T.puertos(o);if(!mis.length)return null;let m=null;for(const q of puertosLibres(no))for(const e of mis){const g=vuelta(q.a+Math.PI-e.a),c=Math.cos(g),s=Math.sin(g),dx=e.x-o.x,dy=e.y-o.y,x=q.x-(dx*c-dy*s),y=q.y-(dx*s+dy*c),lejos=libre?Math.hypot(x-o.x,y-o.y):Math.hypot(q.x-e.x,q.y-e.y);if(lejos>(libre?.95:.55)||!libre&&Math.abs(g)>.9)continue;const v=lejos+Math.abs(g)*(libre?.25:.12);if(!m||v<m.v)m={v,x:Math.round(x*100)/100,y:Math.round(y*100)/100,r:Math.round((((o.r||0)+g/G2)%360+360)%360*100)/100}}return m};
T.engancha=(n,x,y,no)=>{let m=null;for(const[id,o]of T.trazosDe(n)){if(id===no)continue;const c=T.linea2(o),R=Math.max(.45,Math.min(.8,c.W*o.s*.45));if(!c.ce&&!o.pz)puntas(o).forEach((p,i)=>{const d=Math.hypot(p[0]-x,p[1]-y);if(d<R&&(!m||!m.punta||d<m.d))m={id,punta:i+1,p,d}});if(!m){const q=T.sobreTrazo(o,x,y);if(q.d<R*.9){const l=T.trazoMapa(o)[q.i];m={id,punta:0,p:l,d:q.d,o,i:q.i}}}}
  if(esVia(n)&&!(m&&m.punta)){for(const id in T.E.obj){const o=T.E.obj[id];if(o.p&&o.n===n||id===no)continue;for(const e of T.puertos(o)){const d=Math.hypot(e.x-x,e.y-y);if(d<.75&&(!m||!m.fijo||d<m.d))m={id,punta:0,fijo:1,p:[e.x,e.y],a:e.a,d}}}}return m};
/* una vía sale de otra con su curva, como un desvío; de la punta de una pieza, sigue derecho y luego dobla */
const empalma=(p,a)=>{const L=largo(p),q=aLoLargo(p,.1),en1=s=>{const i=Math.min(q.length-1,Math.max(0,Math.round(s/.1)));return q[i]},rum=(u,v)=>Math.atan2(v[1]-u[1],v[0]-u[0]);if(L<.6)return p;let S,t;const dir=rum(p[0],en1(Math.min(1.3,L)));let k;
  if(a.fijo){S=a.p;t=a.a;const g=Math.abs(vuelta(dir-t));if(g>1.9)return p;k=Math.min(L*.6,.5+1.7*Math.tan(Math.min(1.3,g)/2)*1.2)}
  else{const l=T.trazoMapa(a.o),n=l.length-1,A=l[Math.max(0,a.i-2)],B=l[Math.min(n,a.i+2)];let ta=rum(A,B),sg=1;if(Math.abs(vuelta(dir-ta))>Math.PI/2){ta+=Math.PI;sg=-1}const g=Math.abs(vuelta(dir-ta)),pa=.05*a.o.s;k=Math.min(L*.6,Math.max(.7,2.3*Math.tan(g/2)));const hay=(sg>0?a.i:n-a.i)*pa;if(T.linea2(a.o).ce){const j=((a.i-sg*Math.round(k/pa))%n+n)%n;S=l[j];t=rum(l[(j-sg*2+n)%n],l[(j+sg*2+n)%n])}else{const at=Math.min(k,hay),j=a.i-sg*Math.round(at/pa);S=l[j];const u=l[Math.max(0,Math.min(n,j-sg*2))],w=l[Math.max(0,Math.min(n,j+sg*2))];t=rum(u,w)}}
  const Q=en1(k),tq=rum(en1(Math.max(0,k-.2)),en1(Math.min(L,k+.3))),h=Math.hypot(Q[0]-S[0],Q[1]-S[1])*.39,c1=[S[0]+Math.cos(t)*h,S[1]+Math.sin(t)*h],c2=[Q[0]-Math.cos(tq)*h,Q[1]-Math.sin(tq)*h],o=[];for(let i=0;i<=14;i++){const u=i/14,v=1-u;o.push([0,1].map(z=>v*v*v*S[z]+3*v*v*u*c1[z]+3*v*u*u*c2[z]+u*u*u*Q[z]))}
  return[...o,...simple(q.slice(Math.min(q.length-1,Math.round(k/.1)+1)),.03)]};
T.armaTrazo=(n,pts,op={})=>{ // -> {o, quita:[ids]}
  const d=def(n),W=d.an*(d.modo==='fijo'?1:op.an||1),quita=[];let p=pts.map(q=>[+q[0],+q[1]]).filter((q,i,a)=>!i||dist(q,a[i-1])>.02);if(!p.length)return null;if(p.length<2)p.push([p[0][0]+.5,p[0][1]]);let q={an:d.modo==='fijo'?1:op.an||1};
  const a=op.suelto?null:T.engancha(n,...p[0]);if(a)p[0]=a.p.slice();const b=op.suelto||largo(p)<.6?null:T.engancha(n,...p[p.length-1]);const mismo=a&&b&&a.id===b.id;if(b&&!(mismo&&a.punta===b.punta))p[p.length-1]=b.p.slice();
  let ce=!!op.cerrar;if(!ce&&!a&&!b&&largo(p)>3.2*Math.max(.6,W)&&dist(p[0],p[p.length-1])<Math.max(.5,W*.4))ce=true;
  if(!op.recta)p=ce?(()=>{const l=[...p,p[0]],k=Math.max(2,l.length>>1),v=T.alisaTrazo([...l.slice(-k,-1),...l,...l.slice(1,k)],.14+W*.22);const c=T.alisaTrazo(l,.14+W*.22);return c})():T.alisaTrazo(p,.14+W*.22);
  if(ce){if(dist(p[0],p[p.length-1])>.02)p.push(p[0].slice());else p[p.length-1]=p[0].slice()}
  if(esVia(n)&&!ce){if(a&&b&&a.fijo&&b.fijo&&largo(p)<5&&Math.cos(a.a-b.a)<.2){const h=dist(a.p,b.p)*.42,c=[a.p,[a.p[0]+Math.cos(a.a)*h,a.p[1]+Math.sin(a.a)*h],[b.p[0]+Math.cos(b.a)*h,b.p[1]+Math.sin(b.a)*h],b.p];p=[];for(let i=0;i<=20;i++){const u=i/20,v=1-u;p.push([0,1].map(z=>v*v*v*c[0][z]+3*v*v*u*c[1][z]+3*v*u*u*c[2][z]+u*u*u*c[3][z]))}op={...op,recta:1}}
    else{if(a&&!a.punta)p=empalma(p,a);if(b&&!b.punta)p=empalma(p.slice().reverse(),b).reverse()}}
  if(a&&a.punta){const o=T.E.obj[a.id],l=crudo(o);if(a.punta===1)l.reverse();q={...de(o)};if(a.punta===1&&o.f)delete q.f;p=[...l.slice(0,-1),...(l.length>1&&dist(l[l.length-1],p[1]||p[0])<.05?[]:[l[l.length-1]]),...p.slice(1)];quita.push(a.id);if(mismo&&b.punta&&b.punta!==a.punta)p[p.length-1]=p[0].slice()}
  if(b&&b.punta&&!mismo){const o=T.E.obj[b.id],l=crudo(o);if(b.punta===2)l.reverse();if(!quita.length)q={...de(o)};p=[...p.slice(0,-1),...l];quita.push(b.id)}
  if(!op.recta){const c2=p.length>3&&dist(p[0],p[p.length-1])<.02;p=abreCurvas(p,Math.max(.3,W*.62,d.Rm||0),c2,esVia(n)&&a&&!a.punta,esVia(n)&&b&&!b.punta);if(c2)p[p.length-1]=p[0].slice()}
  if(p.length>1400)return null;return{o:T.haceTira(n,p,q),quita}};
T.ponTrazo=(n,pts,op)=>{const r=T.armaTrazo(n,pts,op);if(!r)return null;for(const id of r.quita)T.pon('obj',id,null);const id=T.idNuevo();T.pon('obj',id,r.o);return id};
/* quita lo que queda dentro de dentro(x,y) y deja el resto en pedazos */
T.cortaTira=(id,dentro)=>{const o=T.E.obj[id],c=T.linea2(o),l=T.trazoMapa(o),f=l.map(p=>dentro(p[0],p[1]));if(!f.includes(true))return false;let g=[],cu=null;l.forEach((p,i)=>{if(f[i]){cu=null}else{if(!cu)g.push(cu=[]);cu.push(p)}});if(c.ce&&g.length>1&&!f[0]&&!f[l.length-1]){const u=g.pop();g[0]=[...u.slice(0,-1),...g[0]]}
  T.pon('obj',id,null);const n=[];for(const p of g)if(p.length>1&&largo(p)>.3){const k=T.idNuevo();T.pon('obj',k,T.haceTira(o.n,simple(p,.02),de(o)));n.push(k)}return n};
/* puertas, pasos y ventanas en una pared a mano */
T.huecoTira=(x,y,t)=>{const E=T.E;
  if(!t){for(const id in E.obj){const o=E.obj[id];if(!/^muro_.+_(puerta_cerrada|ventana|paso_abierto|roto)_horizontal$/.test(o.n))continue;if(Math.hypot(o.x-x,o.y-y)>.8)continue;const mat=PM+o.n.slice(5).replace(/_(puerta_cerrada|ventana|paso_abierto|roto)_horizontal$/,''),c=[];for(const k in E.obj){const q=E.obj[k];if(q.n===mat&&q.p&&!T.linea2(q).ce)puntas(q).forEach((p,i)=>{const d=Math.hypot(p[0]-o.x,p[1]-o.y);if(d<1.1)c.push({k,i,d,p})})}
      if(!c.length)continue;c.sort((a,b)=>a.d-b.d);T.pon('obj',id,null);const[a,b]=c;if(b&&a.k!==b.k){const A=crudo(E.obj[a.k]),B=crudo(E.obj[b.k]),q=de(E.obj[a.k]);if(!a.i)A.reverse();if(b.i)B.reverse();T.pon('obj',a.k,null);T.pon('obj',b.k,null);T.pon('obj',T.idNuevo(),T.haceTira(mat,simple([...A,...B],.02),q))}else if(b){const A=crudo(E.obj[a.k]),q=de(E.obj[a.k]);A.push(A[0].slice());T.pon('obj',a.k,null);T.pon('obj',T.idNuevo(),T.haceTira(mat,A,q))}return''}return'no hay pared ahí'}
  let m=null;for(const id in E.obj){const o=E.obj[id];if(!o.p||!o.n.startsWith(PM))continue;const q=T.sobreTrazo(o,x,y,.3);if(q.toca&&(!m||q.d<m.q.d))m={id,o,q}}
  if(!m)return'no hay pared ahí';const mat=m.o.n.slice(PM.length),n='muro_'+mat+'_'+T.HUECO[t]+'_horizontal';if(!T.hay(n))return'el material '+mat+' no trae esa abertura';const l=T.trazoMapa(m.o),p=l[m.q.i],a=l[Math.max(0,m.q.i-6)],b=l[Math.min(l.length-1,m.q.i+6)],s=/seto|empalizada/.test(mat)?1.2:1.5;
  T.cortaTira(m.id,(X,Y)=>Math.hypot(X-p[0],Y-p[1])<.62);T.pone(n,p[0],p[1],{r:Math.atan2(b[1]-a[1],b[0]-a[0])/G2,s,z:3});return''};
T.buscaTira=n=>{n=T.sinT(n).replace(/^tira_/,'');const ks=Object.keys(T.TI).filter(k=>!T.TI[k].viejo);return ks.find(k=>k==='tira_'+n)||ks.find(k=>T.sinT(T.TI[k].nombre)===n)||ks.find(k=>n.split('_').filter(q=>q.length>2).every(q=>k.includes(q)||T.sinT(T.TI[k].nombre).includes(q)))||null};
/* contorno en pedazos, para puentes y escaleras */
T.pedazos=(o,anc=1)=>{const c=T.linea2(o),f=alMapa(o),W=c.W*anc/2,out=[],n=40;for(let i=0;i<c.L.length-1;i+=n){const l=c.L.slice(Math.max(0,i-2),i+n+3),a=l.map(p=>f([p[0]-Math.sin(p[3])*W,p[1]+Math.cos(p[3])*W])),b=l.map(p=>f([p[0]+Math.sin(p[3])*W,p[1]-Math.cos(p[3])*W])).reverse(),q=[...a.filter((_,k)=>k%5===0||k===a.length-1),...b.filter((_,k)=>k%5===0||k===b.length-1)];out.push([...q,q[0]])}return out};
T.simpleTrazo=simple;
})();
