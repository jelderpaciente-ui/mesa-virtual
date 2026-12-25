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

/* ---------- imágenes: tramo repetible, con su versión a media y a un cuarto ---------- */
const tex={};
function textura(i){ // -> {L,W,c:[lienzos],k:[px por casilla],vis}
  let t=tex[i];if(t)return t.ok?t:null;let r,x=0,y=0,a,b,L,W;
  if(i[0]==='#'){const p=T.pieza('muro_'+i.slice(1)+'_horizontal_largo_4');if(!p)return null;r=p.r;const e=/seto|empalizada/.test(i)?1.2:1.5;x=p.x;a=p.a;b=p.b/e;y=p.y+(p.b-b)/2;L=p.w*e;W=1}
  else if(i[0]==='*'){const p=T.pieza(i.slice(1));if(!p)return null;r=p.r;x=p.x;y=p.y;a=p.a;b=p.b;L=p.w;W=p.h}
  else{const m=IM[i];if(!m)return null;r=T.pideImg('tira:'+i,'tiras/'+i+'.webp');[a,b,L,W]=m}
  if(!r.ok){textura.falta=r;return null}
  t=tex[i]={ok:true,L,W,c:[],k:[]};const de=.4; // sobra un poco a la derecha para no cortar al dar la vuelta
  for(let q=1,k0=a/L;q<=8;q*=2){const k=k0/q,c=document.createElement('canvas');c.width=Math.max(2,Math.round((L+de)*k));c.height=Math.max(2,Math.round(b/q));const g=c.getContext('2d');g.imageSmoothingQuality='high';const w=L*k;if(q===1){g.drawImage(r.bm,x,y,a,b,0,0,w,c.height);g.drawImage(r.bm,x,y,a,b,w,0,w,c.height)}else g.drawImage(t.c[t.c.length-1],0,0,c.width,c.height);t.c.push(c);t.k.push([c.width/(L+de),c.height/W])}
  {const c=t.c[t.c.length-1],d=c.getContext('2d',{willReadFrequently:true}).getImageData(0,0,c.width,c.height).data;let n0=c.height,n1=0;for(let j=0;j<c.height;j++){let s=0;for(let u=0;u<c.width;u++)s+=d[(j*c.width+u)*4+3];if(s/c.width>110){n0=Math.min(n0,j);n1=Math.max(n1,j+1)}}t.vis=n1>n0?(n1-n0)/c.height:1}
  return t}
const nivel=(t,z)=>{let q=0;while(q<t.k.length-1&&t.k[q+1][0]>=z*.95)q++;return q};
T.tiraCarga=n=>{const d=def(n);if(!d)return[];const l=[];for(const c of d.capas)for(const i of[c.i,c.p])if(i){const r=i[0]==='#'?T.pieza('muro_'+i.slice(1)+'_horizontal_largo_4')?.r:i[0]==='*'?T.pieza(i.slice(1))?.r:T.pideImg('tira:'+i,'tiras/'+i+'.webp');if(r)l.push(r.p)}return l};

/* ---------- la línea ---------- */
const dist=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]);
const largo=p=>{let L=0;for(let i=1;i<p.length;i++)L+=dist(p[i],p[i-1]);return L};
function aLoLargo(p,ds){const o=[p[0]];let r=ds;for(let i=1;i<p.length;i++){let a=p[i-1],l=dist(a,p[i]);while(l>=r){const t=r/l;a=[a[0]+(p[i][0]-a[0])*t,a[1]+(p[i][1]-a[1])*t];o.push(a);l=dist(a,p[i]);r=ds}r-=l}const u=p[p.length-1];if(dist(o[o.length-1],u)>ds*.35)o.push(u);else o[o.length-1]=u;return o}
const simple=(p,e)=>{if(p.length<3)return p;let m=0,k=0;const[a,b]=p[0],[c,d]=p[p.length-1],L=Math.hypot(c-a,d-b);for(let i=1;i<p.length-1;i++){const q=L<1e-6?Math.hypot(p[i][0]-a,p[i][1]-b):Math.abs((c-a)*(b-p[i][1])-(a-p[i][0])*(d-b))/L;if(q>m){m=q;k=i}}return m>e?[...simple(p.slice(0,k+1),e).slice(0,-1),...simple(p.slice(k),e)]:[p[0],p[p.length-1]]};
/* quita el temblor de la mano sin mover las puntas */
T.alisaTrazo=(p,sg)=>{if(largo(p)<.3)return[p[0],p[p.length-1]];const ds=.1,q=aLoLargo(p,ds),n=q.length,R=Math.min(Math.ceil(sg*2.5/ds),n-1);if(n<4)return q;const w=[];for(let i=0;i<=R;i++)w.push(Math.exp(-((i*ds/sg)**2)/2));
  const en=i=>i<0?[2*q[0][0]-q[-i][0],2*q[0][1]-q[-i][1]]:i>=n?[2*q[n-1][0]-q[2*n-2-i][0],2*q[n-1][1]-q[2*n-2-i][1]]:q[i],o=q.map((_,i)=>{let x=0,y=0,s=0;for(let k=-R;k<=R;k++){const e=en(i+k),v=w[Math.abs(k)];x+=e[0]*v;y+=e[1]*v;s+=v}return[x/s,y/s]});o[0]=q[0];o[n-1]=q[n-1];return simple(o,.035)};
/* abre las curvas más cerradas de lo que aguanta el ancho, solo donde hace falta */
const abreCurvas=(p,rad,ce)=>{const ds=.1,q=aLoLargo(p,ds),n=q.length-(ce?1:0);if(n<8)return p;const ix=i=>ce?(i+n*4)%n:Math.min(n-1,Math.max(0,i));let hubo=false;
  for(let v=0;v<90;v++){const w=new Float32Array(n);let mal=false;for(let i=0;i<n;i++){if(!ce&&(i<3||i>n-4))continue;const a=q[ix(i-3)],b=q[i],c=q[ix(i+3)];let g=Math.atan2(c[1]-b[1],c[0]-b[0])-Math.atan2(b[1]-a[1],b[0]-a[0]);while(g>Math.PI)g-=2*Math.PI;while(g<-Math.PI)g+=2*Math.PI;if(Math.abs(g)/(3*ds)>1/rad){mal=true;for(let k=-9;k<=9;k++){const j=ce?ix(i+k):i+k;if(j>=0&&j<n)w[j]=Math.max(w[j],1-Math.abs(k)/10)}}}
    if(!mal)break;hubo=true;const o=q.map(e=>e.slice());for(let i=0;i<n;i++)if(w[i]&&(ce||i>0&&i<n-1)){let x=0,y=0,m=0;const R=ce?4:Math.min(4,i,n-1-i);for(let k=-R;k<=R;k++){const e=o[ix(i+k)];x+=e[0];y+=e[1];m++}q[i][0]+=(x/m-q[i][0])*w[i];q[i][1]+=(y/m-q[i][1])*w[i]}if(ce)q[n]=q[0].slice()}
  return hubo?simple(q,.03):p};
const memo=new WeakMap();
/* puntos guardados -> línea suave y densa, en casillas propias del trazo: [x,y,recorrido,rumbo,curva] */
T.linea2=o=>{let c=memo.get(o);if(c)return c;const d=def(o.n),f=o.p[0]||1,W=(d?d.an:1)*f,R=(d?d.R:1)*(d&&d.modo==='fijo'?1:Math.max(.6,f)),P=[];for(let i=1;i+1<o.p.length;i+=2)P.push([o.p[i],o.p[i+1]]);
  if(P.length<2)P.push([P[0][0]+.3,P[0][1]]);const ce=P.length>3&&dist(P[0],P[P.length-1])<.02,q=[],n=P.length;
  const esq=(a,v,b)=>{const l1=dist(a,v),l2=dist(v,b);if(!l1||!l2){q.push(v);return}const k=Math.min(R,l1/2,l2/2),A=[v[0]+(a[0]-v[0])*k/l1,v[1]+(a[1]-v[1])*k/l1],B=[v[0]+(b[0]-v[0])*k/l2,v[1]+(b[1]-v[1])*k/l2],m=Math.max(4,Math.min(24,Math.ceil(k*9)));for(let i=0;i<=m;i++){const t=i/m,u=1-t;q.push([A[0]*u*u+2*v[0]*u*t+B[0]*t*t,A[1]*u*u+2*v[1]*u*t+B[1]*t*t])}};
  if(ce){for(let i=0;i<n-1;i++)esq(P[(i+n-2)%(n-1)],P[i],P[i+1]);q.push(q[0].slice())}else{q.push(P[0]);for(let i=1;i<n-1;i++)esq(P[i-1],P[i],P[i+1]);q.push(P[n-1])}
  const u=aLoLargo(q,.05),m=u.length,L=[];let s=0;for(let i=0;i<m;i++){if(i)s+=dist(u[i],u[i-1]);const a=u[i?i-1:ce?m-2:0],b=u[i<m-1?i+1:ce?1:m-1];L.push([u[i][0],u[i][1],s,Math.atan2(b[1]-a[1],b[0]-a[0]),0])}
  const v=i=>ce?(i+m-1)%(m-1):Math.min(m-1,Math.max(0,i));for(let i=0;i<m;i++){const a=L[v(i-3)],b=L[v(i+3)];let g=b[3]-a[3];while(g>Math.PI)g-=2*Math.PI;while(g<-Math.PI)g+=2*Math.PI;L[i][4]=g/.3}
  let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(const e of L){x0=Math.min(x0,e[0]);y0=Math.min(y0,e[1]);x1=Math.max(x1,e[0]);y1=Math.max(y1,e[1])}
  c={L,total:s,W,ce,f,caja:[2*Math.max(-x0,x1)+W,2*Math.max(-y0,y1)+W]};memo.set(o,c);return c};
const en=(c,s)=>{const L=c.L;if(c.ce)s=((s%c.total)+c.total)%c.total;let a=0,b=L.length-1;if(s<=0)return L[0];if(s>=c.total)return L[b];a=Math.min(b-1,Math.max(0,Math.floor(s*20)));while(a>0&&L[a][2]>s)a--;while(a<b-1&&L[a+1][2]<=s)a++;b=a+1;const A=L[a],B=L[b],t=(s-A[2])/((B[2]-A[2])||1);let g=B[3]-A[3];while(g>Math.PI)g-=2*Math.PI;while(g<-Math.PI)g+=2*Math.PI;return[A[0]+(B[0]-A[0])*t,A[1]+(B[1]-A[1])*t,s,A[3]+g*t,A[4]+(B[4]-A[4])*t]};
T.anchoTrazo=(o,s)=>{const c=T.linea2(o),d=def(o.n),k=d&&d.capas.find(q=>q.punta==='aguda');if(!k||c.ce)return c.W;const rd=Math.min(c.total/2,c.W*1.25),l=Math.min(s,c.total-s);return l<rd?c.W*Math.pow(Math.max(0,l/rd),.62):c.W};
T.med=o=>T.esTira(o)?T.linea2(o).caja:T.medida(o.n);
/* la línea en casillas del mapa */
const alMapa=o=>{const a=(o.r||0)*G2,c=Math.cos(a)*o.s,s=Math.sin(a)*o.s,f=o.f?-1:1;return p=>[o.x+p[0]*f*c-p[1]*s,o.y+p[0]*f*s+p[1]*c]};
T.trazoMapa=o=>T.linea2(o).L.map(alMapa(o));
T.sobreTrazo=(o,x,y,m=0)=>{const c=T.linea2(o),R=Math.max(.16,c.W*o.s/2)+m;let d=1e9,k=0;c.L.map(alMapa(o)).forEach((p,i)=>{const q=Math.hypot(p[0]-x,p[1]-y);if(q<d){d=q;k=i}});return{toca:d<=R,d,i:k}};
/* crea el objeto a partir de puntos del mapa */
T.haceTira=(n,pts,q={})=>{let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(const p of pts){x0=Math.min(x0,p[0]);y0=Math.min(y0,p[1]);x1=Math.max(x1,p[0]);y1=Math.max(y1,p[1])}const r=v=>Math.round(v*100)/100,x=r((x0+x1)/2),y=r((y0+y1)/2),s=q.s||1,f=q.f?-1:1,p=[r(q.an||1)];for(const e of pts)p.push(r((e[0]-x)/s*f),r((e[1]-y)/s));const o={n,x,y,r:0,s,p};if(q.f)o.f=1;if(q.z!=null)o.z=q.z;if(q.o)o.o=q.o;if(q.t)o.t=q.t;return o};
const de=o=>({an:o.p[0],s:o.s,f:o.f,z:o.z,o:o.o,t:o.t});T.tiraDatos=de;

/* ---------- dibujo ---------- */
const negro=(t,q)=>{t.so=t.so||[];if(t.so[q])return t.so[q];const a=t.c[q],c=document.createElement('canvas');c.width=a.width;c.height=a.height;const g=c.getContext('2d');g.drawImage(a,0,0);g.globalCompositeOperation='source-in';g.fillStyle='#05080a';g.fillRect(0,0,c.width,c.height);return t.so[q]=c};
function capaDobla(g,B,o,c,d,k,H){ // dobla el tramo sobre la línea en rebanadas finas
  const t=textura(k.i);if(!t)return false;const pu=k.p?textura(k.p):null;if(k.p&&!pu)return false;
  const z=B.z,ff=d.modo==='prop'?c.f:1,W=t.W*(d.modo==='fijo'?1:c.f),T0=c.total;let cl=pu?pu.L*ff:0;const kp=pu?Math.min(1,T0*.48/cl):1;cl*=kp;const cu=T0-2*cl;let P=t.L*ff;
  if(k.ent||c.ce){const n=Math.max(1,Math.round(cu/P));if(cu/n/P>.55)P=cu/n}
  const q=nivel(t,z*W/t.W),A=t.c[q],[kx,ky]=t.k[q],qp=pu?nivel(pu,z*W/pu.W):0;let s=0;
  const rd=k.punta?Math.min(T0/2,k.punta==='aguda'?W*1.25:W*.55):0,min=1.4/z;
  while(s<T0){const e0=en(c,s),cv=Math.abs(e0[4]);const k0=Math.max(cv,Math.abs(en(c,s+.15)[4]),.004);let u=Math.min(.3,Math.max(3/z,Math.min(Math.sqrt(2.4/(k0*z)),2.6/(z*k0*W))));u=Math.max(min,Math.min(u,.07/Math.max(.05,cv)));if(rd&&!c.ce&&(s<rd||s>T0-rd))u=Math.min(u,1.2/z);if(pu)for(const b of[cl,T0-cl])if(s<b-1e-6&&s+u>b)u=b-s;u=Math.min(u,T0-s);if(u<1e-5)break;const m=s+u/2,e=en(c,m);s+=u;
    const X=B.a*e[0]+B.c*e[1]+B.e,Y=B.b*e[0]+B.d*e[1]+B.f,R=W*z*.6+4;if(X<-R||Y<-R||X>H[0]+R||Y>H[1]+R)continue;
    let h=W;if(rd&&!c.ce){const l=Math.min(m,T0-m);if(l<rd){const v=l/rd;h=W*(k.punta==='aguda'?Math.pow(v,.62):Math.sqrt(Math.max(0,1-(1-v)**2)));if(h*z<1)continue}}
    let I=A,sx,sc=kx*t.L/P,an=u*(1+cv*W/2)+1.1/z,fl=1;
    if(pu&&(m<cl||m>T0-cl)){I=pu.c[qp];const l=m<cl?m:T0-m;fl=m<cl?1:-1;sc=pu.k[qp][0]/(ff*kp);sx=l*sc;an=Math.min(an,2*l,2*(cl-l)+u);if(an<u)an=u}
    else{let v=(m-cl)/P;v=(v-Math.floor(v))*t.L;sx=v*kx;if(!c.ce&&!pu)an=Math.min(an,2*Math.min(m,T0-m)+1e-3);an=Math.max(an,u);if(an*sc>.38*kx)an=.38*kx/sc;if(sx<an*sc/2)sx+=t.L*kx}
    const co=Math.cos(e[3]),si=Math.sin(e[3]);g.setTransform((B.a*co+B.c*si)*fl,(B.b*co+B.d*si)*fl,-B.a*si+B.c*co,-B.b*si+B.d*co,X,Y);
    const sw=an*sc;g.drawImage(I,Math.max(0,sx-sw/2),0,Math.min(sw,I.width-Math.max(0,sx-sw/2)),I.height,-an/2,-h/2,an,h)}
  return true}
const azar=(i,k)=>{let h=Math.imul(i+1,374761393)+Math.imul(k+7,668265263);h=Math.imul(h^(h>>>13),1274126177);return((h^(h>>>16))>>>0)/4294967296};
function capaCada(g,B,o,c,d,k,H){ // reparte piezas sueltas a lo largo de la línea
  const t=textura(k.i);if(!t)return false;const w=t.L/k.n,z=B.z,fp=d.modo==='prop'?c.f:1,fw=d.modo==='fijo'?1:c.f,W=c.W,q=nivel(t,z*fp),A=t.c[q],[kx,ky]=t.k[q],T0=c.total,sitio=[];
  const h=t.W*(k.y||k.orilla!=null&&!k.y?1:fw),paso=k.cada*fp;
  if(k.puntas){if(!c.ce)sitio.push(k.orilla,T0-k.orilla)}
  else if(k.orilla!=null){const a=c.ce?0:Math.min(k.orilla,T0/2),L=T0-2*a,n=Math.max(1,Math.round(L/paso));for(let i=0;i<=n-(c.ce?1:0);i++)sitio.push(a+L*i/n)}
  else if(k.cubre){let s=0;const l=[];while(s<T0){const cv=Math.abs(en(c,s+paso/2)[4]),u=paso/(1+cv*W/2);l.push(s+u/2);s+=u}const e=T0/s;for(const v of l)sitio.push(v*e)}
  else{const n=Math.max(1,Math.round(T0/paso));for(let i=0;i<n;i++)sitio.push((i+.5)*T0/n)}
  const al=g.globalAlpha,id=Math.round(Math.abs(o.p[1]*31+o.p[2]*17)*10)|0;
  for(const so of k.so?[k.so*z,0]:[0])sitio.forEach((s,i)=>{const e=en(c,s),I=so?negro(t,q):A;for(const y0 of k.y||[0]){const r=azar(i,id+(y0>0?5:0)),a=e[3]+(k.giro?(azar(i,id+99)-.5)*2*k.giro*G2:0),co=Math.cos(a),si=Math.sin(a),y=y0*fw+(k.corre?(azar(i,id+55)-.5)*2*k.corre*fp:0),px=e[0]-Math.sin(e[3])*y,py=e[1]+Math.cos(e[3])*y,X=B.a*px+B.c*py+B.e+so,Y=B.b*px+B.d*py+B.f+so,R=(h+w)*z*fp;if(X<-R||Y<-R||X>H[0]+R||Y>H[1]+R)continue;
    const sp=k.y||k.orilla!=null?1:fp,v=Math.min(k.n-1,r*k.n|0);g.setTransform(B.a*co+B.c*si,B.b*co+B.d*si,-B.a*si+B.c*co,-B.b*si+B.d*co,X,Y);g.globalAlpha=al*(so?.42:1);g.drawImage(I,v*w*kx,0,w*kx,A.height,-w*sp/2,-h/2,w*sp,h)}});g.globalAlpha=al;return true}
function capaSombra(g,B,o,c,d,z){const so=d.so;if(!so)return;let W=c.W;const k=d.capas[0];if(k.t==='dobla'&&k.i[0]==='#'){const t=textura(k.i);if(t)W=t.vis}else if(k.t==='dobla'&&k.punta==null){const t=textura(k.i);if(t)W=Math.min(W,t.W*t.vis*(d.modo==='fijo'?1:c.f))}
  g.lineJoin='round';g.lineCap='butt';const sm=so*z*o.s;for(const[q,m,al]of[[0,.35,.20],[.5,.2,.17],[1,.35,.13]]){g.setTransform(B.a,B.b,B.c,B.d,B.e+sm*q,B.f+sm*q);g.beginPath();c.L.forEach((p,i)=>{if(i%2===0||i===c.L.length-1)g[i?'lineTo':'moveTo'](p[0],p[1])});if(c.ce)g.closePath();g.lineWidth=W*.97+so*m*1.4;g.strokeStyle='rgba(5,8,10,'+al+')';g.stroke()}}
/* lista de trazos del mismo tipo: capa por capa, para que los cruces y uniones queden limpios */
T.pintaTiras=(g,os,v,z,H)=>{const d=def(os[0].n);let pend=0;if(!d)return 0;const M=g.getTransform?g.getTransform():{a:1,b:0,c:0,d:1,e:0,f:0};H=H||[g.canvas.width,g.canvas.height];g.save();g.imageSmoothingEnabled=true;g.imageSmoothingQuality='low'; // ya elegimos la versión del tamaño justo
  const B=os.map(o=>{const a=(o.r||0)*G2,c=Math.cos(a)*o.s*z,s=Math.sin(a)*o.s*z,f=o.f?-1:1,x=(o.x-v.x)*z,y=(o.y-v.y)*z,q=(u,w)=>[M.a*u+M.c*w,M.b*u+M.d*w],A=q(c*f,s*f),C=q(-s,c),E=q(x,y);return{a:A[0],b:A[1],c:C[0],d:C[1],e:E[0]+M.e,f:E[1]+M.f,z:z*o.s*Math.hypot(M.a,M.b)}}),L=os.map(T.linea2);
  const sc=Math.hypot(M.a,M.b);os.forEach((o,i)=>capaSombra(g,B[i],o,L[i],d,z*sc));
  for(const k of d.capas)os.forEach((o,i)=>{if(!(k.t==='dobla'?capaDobla:capaCada)(g,B[i],o,L[i],d,k,H))pend++});g.restore();return pend};
/* muestra para el panel */
T.muestraTira=(n,lado=128)=>{const d=def(n),c=document.createElement('canvas');c.width=c.height=lado;const an=d.modo==='fijo'?.8:d.an,z=lado/Math.max(1.9,an*2.35),m=lado/z,l=m/2+.6;const p=[];for(let i=0;i<=16;i++){const t=i/16*2-1;p.push([m/2+t*l*.86,m/2-t*l*.62-Math.sin(t*2.6)*m*.09])}const o=T.haceTira(n,p.map(q=>[q[0],q[1]]));const f=T.pintaTiras(c.getContext('2d'),[o],{x:0,y:0},z);return f?null:c};

/* ---------- armar, unir, cortar ---------- */
const puntas=o=>{const l=T.trazoMapa(o);return[l[0],l[l.length-1]]};
const crudo=o=>{const f=alMapa(o),P=[];for(let i=1;i+1<o.p.length;i+=2)P.push(f([o.p[i],o.p[i+1]]));return P};
/* si empiezas en la punta de otro igual, lo sigues; si empiezas a media línea, sales de ella */
T.engancha=(n,x,y,no)=>{let m=null;for(const id in T.E.obj){const o=T.E.obj[id];if(o.n!==n||!o.p||id===no)continue;const c=T.linea2(o),R=Math.max(.45,Math.min(.8,c.W*o.s*.45));if(!c.ce)puntas(o).forEach((p,i)=>{const d=Math.hypot(p[0]-x,p[1]-y);if(d<R&&(!m||!m.punta||d<m.d))m={id,punta:i+1,p,d}});if(!m){const q=T.sobreTrazo(o,x,y);if(q.d<R*.8){const l=T.trazoMapa(o)[q.i];m={id,punta:0,p:l,d:q.d}}}}return m};
T.armaTrazo=(n,pts,op={})=>{ // -> {o, quita:[ids]}
  const d=def(n),W=d.an*(d.modo==='fijo'?1:op.an||1),quita=[];let p=pts.map(q=>[+q[0],+q[1]]).filter((q,i,a)=>!i||dist(q,a[i-1])>.02);if(!p.length)return null;if(p.length<2)p.push([p[0][0]+.5,p[0][1]]);let q={an:d.modo==='fijo'?1:op.an||1};
  const a=op.suelto?null:T.engancha(n,...p[0]);if(a)p[0]=a.p.slice();const b=op.suelto||largo(p)<.6?null:T.engancha(n,...p[p.length-1]);const mismo=a&&b&&a.id===b.id;if(b&&!(mismo&&a.punta===b.punta))p[p.length-1]=b.p.slice();
  let ce=!!op.cerrar;if(!ce&&!a&&!b&&largo(p)>3.2*Math.max(.6,W)&&dist(p[0],p[p.length-1])<Math.max(.5,W*.4))ce=true;
  if(!op.recta)p=ce?(()=>{const l=[...p,p[0]],k=Math.max(2,l.length>>1),v=T.alisaTrazo([...l.slice(-k,-1),...l,...l.slice(1,k)],.14+W*.22);const c=T.alisaTrazo(l,.14+W*.22);return c})():T.alisaTrazo(p,.14+W*.22);
  if(ce){if(dist(p[0],p[p.length-1])>.02)p.push(p[0].slice());else p[p.length-1]=p[0].slice()}
  if(a&&a.punta){const o=T.E.obj[a.id],l=crudo(o);if(a.punta===1)l.reverse();q={...de(o)};if(a.punta===1&&o.f)delete q.f;p=[...l.slice(0,-1),...(l.length>1&&dist(l[l.length-1],p[1]||p[0])<.05?[]:[l[l.length-1]]),...p.slice(1)];quita.push(a.id);if(mismo&&b.punta&&b.punta!==a.punta)p[p.length-1]=p[0].slice()}
  if(b&&b.punta&&!mismo){const o=T.E.obj[b.id],l=crudo(o);if(b.punta===2)l.reverse();if(!quita.length)q={...de(o)};p=[...p.slice(0,-1),...l];quita.push(b.id)}
  if(!op.recta){const c2=p.length>3&&dist(p[0],p[p.length-1])<.02;p=abreCurvas(p,Math.max(.3,W*.62),c2);if(c2)p[p.length-1]=p[0].slice()}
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
T.buscaTira=n=>{n=T.sinT(n).replace(/^tira_/,'');const ks=Object.keys(T.TI);return ks.find(k=>k==='tira_'+n)||ks.find(k=>T.sinT(T.TI[k].nombre)===n)||ks.find(k=>n.split('_').filter(q=>q.length>2).every(q=>k.includes(q)||T.sinT(T.TI[k].nombre).includes(q)))||null};
/* contorno en pedazos, para puentes y escaleras */
T.pedazos=(o,anc=1)=>{const c=T.linea2(o),f=alMapa(o),W=c.W*anc/2,out=[],n=40;for(let i=0;i<c.L.length-1;i+=n){const l=c.L.slice(Math.max(0,i-2),i+n+3),a=l.map(p=>f([p[0]-Math.sin(p[3])*W,p[1]+Math.cos(p[3])*W])),b=l.map(p=>f([p[0]+Math.sin(p[3])*W,p[1]-Math.cos(p[3])*W])).reverse(),q=[...a.filter((_,k)=>k%5===0||k===a.length-1),...b.filter((_,k)=>k%5===0||k===b.length-1)];out.push([...q,q[0]])}return out};
T.simpleTrazo=simple;
})();
