/* Dibujo del terreno con la tarjeta gráfica: suelos sin repetición, agua, lava y roca con formas naturales, sombras de pared.
   Si no hay WebGL2, el motor usa el dibujo simple. */
const Pincel=(()=>{
const F=8,M=3; // píxeles por casilla de los campos y margen
let c,gl,pr={},tx={},vivo=null;
const COM=`#version 300 es
precision highp float; precision highp int; precision highp sampler2D;
in vec2 p; out vec4 o;
uniform sampler2D uF,uH,uG; uniform vec2 uCam; uniform float uPx;
float h1(vec2 i){uvec2 q=uvec2(ivec2(i))*uvec2(1597334673u,3812015801u);uint n=(q.x^q.y)*1597334673u;n^=n>>15;return float(n>>8)/16777216.;}
vec2 h2(vec2 i){return vec2(h1(i),h1(i+vec2(37.,91.)));}
float vn(vec2 x){vec2 i=floor(x),f=x-i;f=f*f*f*(f*(f*6.-15.)+10.);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 x){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*vn(x);x=mat2(1.6,1.2,-1.2,1.6)*x+7.3;a*=.5;}return s/.9375;}
float fb2(vec2 x){return (vn(x)*2.+vn(x*2.1+5.))/3.;}
vec2 uv(vec2 q){return (q+${M}.)/uCam;}
vec3 vor(vec2 x){vec2 n=floor(x),f=x-n;float a=9.,b=9.;float id=0.;for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){vec2 g=vec2(i,j);vec2 r=g+.12+.76*h2(n+g)-f;float d=dot(r,r);if(d<a){b=a;a=d;id=h1(n+g+17.);}else if(d<b)b=d;}return vec3(sqrt(a),sqrt(b),id);}
`;
const VS=`#version 300 es
in vec2 a; out vec2 p; uniform vec2 uO; uniform float uS; void main(){p=uO+(a*.5+.5)*uS;gl_Position=vec4(a.x,-a.y,0,1);}`;
const FS={
suelo:COM+`uniform sampler2D uT,uOc; uniform vec2 uOcS; uniform float uPer; uniform int uTipo; uniform bool uBase; uniform vec3 uGra; uniform vec4 uVar;
vec3 T(vec2 u){vec2 dx=dFdx(u),dy=dFdy(u);if(uTipo!=0)return textureGrad(uT,u,dx,dy).rgb;
 vec2 s=mat2(1.,0.,-.57735,1.1547)*u*3.1;vec2 b=floor(s);vec3 t=vec3(fract(s),0.);t.z=1.-t.x-t.y;vec2 v1,v2,v3;vec3 w;
 if(t.z>0.){w=vec3(t.z,t.y,t.x);v1=b;v2=b+vec2(0,1);v3=b+vec2(1,0);}else{w=vec3(-t.z,1.-t.y,1.-t.x);v1=b+vec2(1,1);v2=b+vec2(1,0);v3=b+vec2(0,1);}
 w=pow(max(w,0.),vec3(11.));vec3 A=textureGrad(uT,u+h2(v1),dx,dy).rgb,B=textureGrad(uT,u+h2(v2),dx,dy).rgb,C=textureGrad(uT,u+h2(v3),dx,dy).rgb;
 vec3 l=vec3(dot(A,vec3(.33)),dot(B,vec3(.33)),dot(C,vec3(.33)));w*=.35+l;w/=w.x+w.y+w.z;return A*w.x+B*w.y+C*w.z;}
void main(){vec3 k=T(p/uPer);float l=dot(k,vec3(.35,.5,.15));
 k=mix(vec3(l),k,uGra.z);k=(k-.4)*uGra.y+.4;k*=uGra.x;
 float g=fb(p*.16+uVar.x),g2=fb(p*.55+uVar.x*2.);k*=1.+(g-.5)*uVar.y+(g2-.5)*uVar.y*.55;k=mix(k,k*vec3(1.13,1.0,.78),smoothstep(.45,.75,fb2(p*.23+9.))*uVar.z);
 if(uBase){o=vec4(max(k,0.),1.);return;}
 float pared=smoothstep(.12,.4,texture(uF,uv(p)).a);
 if(uTipo==2){vec2 q=p*2.;ivec2 z=ivec2(floor(q));float m=(q.x<0.||q.y<0.||q.x>=uOcS.x||q.y>=uOcS.y)?0.:step(.5,texelFetch(uOc,z,0).r);o=vec4(max(k,0.)*m,m);return;}
 float am=uTipo==1?.55:1.5;vec2 j=(vec2(fb(p*1.3),fb(p*1.3+40.))-.5)*am*2.+(vec2(vn(p*5.),vn(p*5.+30.))-.5)*am*.45;j*=1.-pared;
 float m=texture(uOc,(p*2.+j)/uOcS).r;float a=uTipo==1?smoothstep(.44,.52,m+(l-.4)*.3*(1.-pared)):smoothstep(.36,.62,m+(l-.35)*.55*(1.-pared)+(vn(p*9.)-.5)*.14*(1.-pared));
 o=vec4(max(k,0.)*a,a);}`,
sombra:COM+`void main(){vec2 L=vec2(.707);float s=0.;for(int i=1;i<=12;i++){float t=float(i)/12.;vec2 q=uv(p-L*t*.8);s=max(s,smoothstep(.3,.62,texture(uF,q).a)*(1.-t*.75));s=max(s,smoothstep(.42,.6,texture(uG,uv(p-L*t*1.15)).r)*(1.-t*.7));}
 float ao=texture(uG,uv(p)).b,ar=texture(uH,uv(p)).a;float a=clamp(s*.62+ao*.62+ar*.5,0.,.8);o=vec4(vec3(.018,.02,.035)*a,a);}`,
agua:COM+`uniform int uL;
float ca(sampler2D t,vec2 q){vec4 v=texture(t,uv(q));return uL==0?v.r:uL==1?v.g:v.b;}
float D(vec2 q){return max((ca(uF,q)-.7)*1.15,(ca(uF,q)-.5)*1.35+(fb(q*.85+3.)-.5)*.62+(vn(q*3.3)-.5)*.16+(fb(q*.31+60.)-.5)*3.*smoothstep(.2,.5,ca(uH,q)));}
void main(){float raw=ca(uF,p);if(raw<.004){o=vec4(0);return;}
 float d=D(p),w=ca(uH,p);d=mix(-1.,d,smoothstep(.0,.16,raw));float ins=smoothstep(-.012,.02,d);vec3 col=vec3(0);float a=0.;vec3 em=vec3(0);
 // orilla: tierra húmeda y piedritas
 float ban=smoothstep(-.42,-.04,d)*(1.-ins);a=ban*(uL==1?.78:.6);col=(uL==1?vec3(.035,.018,.014):uL==2?vec3(.07,.09,.03):vec3(.1,.075,.05))*a;
 for(int k=0;k<2;k++){float e=k==0?3.6:6.5;vec3 v=vor(p*e+float(k)*13.);float rr=.2+.24*v.z;float ok=step(k==0?.45:.35,v.z)*smoothstep(-.34,-.2,d+.1*(v.z-.5))*(1.-smoothstep(.03,.12,d));float st=(1.-smoothstep(rr-.07,rr,v.x))*ok;float sh=(1.-smoothstep(rr-.04,rr+.16,vor((p-.028)*e+float(k)*13.).x))*ok*.6;
  col=col*(1.-sh);a=a+(1.-a)*sh;float lum=.55+.65*(1.-v.x/rr)*0.8;float li=lum+.35*(vor((p+.022)*e+float(k)*13.).x-v.x)/rr;vec3 pc=mix(vec3(.3,.275,.245),vec3(.5,.47,.42),h1(vec2(v.z*999.,3.)))*li*(.8+.4*vn(p*22.));if(uL==1)pc*=.5;col=mix(col,pc,st);a=mix(a,1.,st);}
 float som=smoothstep(.0,.3,D(p-vec2(.2)));
 if(uL==0){float dep=smoothstep(.02,.95,d*.95+max(0.,w-.5)*.95);vec3 q=mix(vec3(.3,.45,.4),vec3(.045,.17,.215),pow(dep,.7));vec2 wp=p*1.5+vec2(fb(p*1.1),fb(p*1.1+20.))*1.5;vec3 v=vor(wp);float cau=pow(1.-smoothstep(0.,.32,v.y-v.x),3.);vec3 v9=vor(wp*2.3+4.);cau=cau*.55+pow(1.-smoothstep(0.,.3,v9.y-v9.x),3.)*.3;q+=cau*vec3(.09,.14,.13)*(1.-dep*.6)*(.35+1.1*fb(p*.6+90.));q*=.86+.28*fb(p*.7+8.);
  float esp=smoothstep(.0,.03,d)*(1.-smoothstep(.03,.1+.05*vn(p*4.),d))*(.35+.65*vn(p*7.));q=mix(q,vec3(.75,.85,.8),esp*.5);q*=.55+.45*som;float al=mix(.72,.985,smoothstep(0.,.45,dep));al*=ins;col=mix(col,q,al);a=a+(1.-a)*al;}
 else if(uL==1){vec2 wp=p*1.0+vec2(fb(p*.9+2.),fb(p*.9+31.))*1.7;vec3 v=vor(wp);float ed=v.y-v.x,heat=smoothstep(.3,.72,fb(p*.42+11.));float g1=1.-smoothstep(.0,.07+.42*heat,ed);vec3 v2=vor(p*3.1+vec2(fb(p*2.),fb(p*2.+9.))*1.1);float g2=(1.-smoothstep(.0,.1+.12*heat,v2.y-v2.x))*(.18+.6*heat);float bor=1.-smoothstep(.0,.16,d);float t=clamp(max(max(g1,g2),bor*.75*vn(p*3.+4.)+bor*.25),0.,1.);t=pow(t,1.35);
  float cr=fb(p*7.);vec3 q=mix(vec3(.055,.035,.033),vec3(.15,.095,.08),cr)*(.6+.8*smoothstep(0.,.5,ed));q=mix(q,vec3(.62,.07,.01),smoothstep(.08,.4,t));q=mix(q,vec3(1.,.36,.03),smoothstep(.35,.72,t));q=mix(q,vec3(1.,.83,.36),smoothstep(.74,1.,t));q*=mix(.75,1.,max(som,t));col=mix(col,q,ins);a=mix(a,1.,ins);em=vec3(.42,.12,.018)*pow(clamp(raw*1.25,0.,1.),1.4)*(1.-ins*.75);}
 else{float dep=smoothstep(.02,.8,d+max(0.,w-.5)*.8);vec3 q=mix(vec3(.4,.56,.1),vec3(.06,.22,.035),dep);vec2 wp=p*1.1+vec2(fb(p*1.3),fb(p*1.3+20.))*1.8;q+=vec3(.17,.26,.03)*pow(1.-abs(fb(wp)*2.-1.),6.);for(int k=0;k<2;k++){float e=k==0?2.6:5.5;vec3 b=vor(p*e+float(k)*7.);float r=.12+.2*fract(b.z*7.);float on=step(.62,b.z);float an=smoothstep(r-.07,r-.02,b.x)*(1.-smoothstep(r-.02,r+.02,b.x))*on;q=mix(q,vec3(.86,1.,.5),an*.75);q+=vec3(.12,.16,.03)*(1.-smoothstep(0.,r,b.x))*on;}q*=.6+.4*som;float al=ins*.95;col=mix(col,q,al);a=a+(1.-a)*al;em=vec3(.05,.1,.008)*pow(clamp(raw*1.2,0.,1.),1.5);}
 o=vec4(col*(a>0.?1.:0.)+em,a);}`,
roca:COM+`uniform sampler2D uT;
float Dr(vec2 q){vec4 G=texture(uG,uv(q));return (G.r-.5)*1.5+(1.-smoothstep(.04,.26,G.b))*((fb(q*.95+50.)-.5)*.8+(fb2(q*3.1)-.5)*.24+(fb(q*.36+80.)-.5)*1.5*smoothstep(.3,.6,texture(uH,uv(q)).a));}
vec4 pie(vec2 q){vec2 k=q+vec2(vn(q*2.7),vn(q*2.7+9.))*.22;vec3 a=vor(k*1.75),b=vor(k*4.1+3.);float A=1.-smoothstep(.0,.62,a.x)*.75,s=smoothstep(.0,.2,a.y-a.x),t=smoothstep(0.,.2,b.y-b.x);return vec4(A*s*.75+(1.-b.x)*t*.24+fb(q*8.)*.16,a.z,s,t);}
float H(vec2 q,float d){return pie(q).x*.55*smoothstep(0.,.2,d)+smoothstep(0.,.42,d)*.6;}
void main(){float r=texture(uG,uv(p)).r;if(r<.02){o=vec4(0);return;}float d=Dr(p);d=mix(-1.,d,smoothstep(.02,.2,r));
 float ex=smoothstep(-.16,.0,d)*.72;float ins=smoothstep(-.01,.012,d);if(d<-.17){o=vec4(0);return;}
 vec4 z=pie(p);float e=.022;float h0=H(p,d),hx=H(p+vec2(e,0),Dr(p+vec2(e,0))),hy=H(p+vec2(0,e),Dr(p+vec2(0,e)));vec3 n=normalize(vec3((h0-hx)/e*.42,(h0-hy)/e*.42,1.));float li=max(0.,dot(n,normalize(vec3(-.55,-.6,.62))));
 vec3 t=texture(uT,p/4.3).rgb;float tl=dot(t,vec3(.33));vec3 c=mix(vec3(.31,.285,.26),vec3(.47,.44,.395),z.y)*(.62+.9*tl);c=mix(c,vec3(.25,.29,.15)*(.6+tl),smoothstep(.56,.74,fb(p*.8+70.))*.55);
 c*=.2+1.25*li;c*=.5+.5*z.z;c*=.72+.28*z.w;
 float hondo=smoothstep(.55,1.,texture(uH,uv(p)).a+(fb(p*1.1)-.5)*.3)*smoothstep(.25,.95,d);c=mix(c,vec3(.034,.031,.034)*(.7+.9*tl+.5*li),hondo*.93);
 o=vec4(c*ins,ins+(1.-ins)*ex);}`};
function prog(f){const s=(t,x)=>{const h=gl.createShader(t);gl.shaderSource(h,x);gl.compileShader(h);if(!gl.getShaderParameter(h,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(h));return h};const P=gl.createProgram();gl.attachShader(P,s(gl.VERTEX_SHADER,VS));gl.attachShader(P,s(gl.FRAGMENT_SHADER,f));gl.bindAttribLocation(P,0,'a');gl.linkProgram(P);if(!gl.getProgramParameter(P,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(P));const u={};return{P,u:n=>n in u?u[n]:(u[n]=gl.getUniformLocation(P,n))}}
function arranca(){if(vivo!==null)return vivo;try{c=document.createElement('canvas');gl=c.getContext('webgl2',{alpha:true,premultipliedAlpha:true,preserveDrawingBuffer:true,antialias:false});if(!gl||gl.getParameter(gl.MAX_TEXTURE_SIZE)<2048)return vivo=false;
  c.addEventListener('webglcontextlost',e=>{e.preventDefault();vivo=false;T.limpiaSuelo();T.alCargar()});
  for(const k in FS)pr[k]=prog(FS[k]);const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);gl.pixelStorei(gl.UNPACK_ALIGNMENT,1);return vivo=true}catch(e){console.warn('Dibujo simple:',e);return vivo=false}}
function texIm(clave,im){if(tx[clave])return tx[clave];const t=tx[clave]=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,im);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);const x=gl.getExtension('EXT_texture_filter_anisotropic');if(x)gl.texParameterf(gl.TEXTURE_2D,x.TEXTURE_MAX_ANISOTROPY_EXT,4);return t}
function texDat(clave,w,h,dat,rgba){const t=tx[clave]||(tx[clave]=gl.createTexture());gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,rgba?gl.RGBA:gl.R8,w,h,0,rgba?gl.RGBA:gl.RED,gl.UNSIGNED_BYTE,dat);for(const[a,b]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,a,b);return t}

/* campos: manchas suavizadas de cada cosa, a 8 px por casilla */
let cam=null;const lien=document.createElement('canvas');
function borron(a,w,h,r,n=2){const N=w*h;let s=Float32Array.from(a),d=new Float32Array(N);const k=1/(2*r+1);
  for(let v=0;v<n;v++){for(let y=0;y<h;y++){const o=y*w;let ac=s[o]*r;for(let i=0;i<=r;i++)ac+=s[o+Math.min(i,w-1)];for(let x=0;x<w;x++){d[o+x]=ac*k;ac+=s[o+Math.min(x+r+1,w-1)]-s[o+Math.max(x-r,0)]}}
    for(let x=0;x<w;x++){let ac=d[x]*r;for(let i=0;i<=r;i++)ac+=d[x+Math.min(i,h-1)*w];for(let y=0;y<h;y++){s[y*w+x]=ac*k;ac+=d[x+Math.min(y+r+1,h-1)*w]-d[x+Math.max(y-r,0)*w]}}}
  return s}
function campos(){const E=T.E;if(cam&&cam.E===E&&!cam.mal.size)return cam;const w=(E.w+2*M)*F,h=(E.h+2*M)*F;
  if(!cam||cam.E!==E||cam.w!==w||cam.h!==h)cam={E,w,h,mal:new Set(['liq','muros','suelo']),f:new Uint8Array(w*h*4),h2:new Uint8Array(w*h*4),g:new Uint8Array(w*h*4),luz:new Uint8Array(w*h),ver:0,occ:{}};
  if(lien.width!==w||lien.height!==h){lien.width=w;lien.height=h}const g=lien.getContext('2d',{willReadFrequently:true});
  const lee=fn=>{g.setTransform(1,0,0,1,0,0);g.fillStyle='#000';g.fillRect(0,0,w,h);g.setTransform(F,0,0,F,M*F,M*F);g.fillStyle=g.strokeStyle='#fff';g.lineCap='round';g.lineJoin='round';const n=fn(g);const d=g.getImageData(0,0,w,h).data,o=new Uint8Array(w*h);if(n)for(let i=0;i<o.length;i++)o[i]=d[i*4];o.hay=n;return o};
  const mete=(D,ch,a,m=1)=>{for(let i=0,j=ch;i<a.length;i++,j+=4)D[j]=Math.min(255,a[i]*m)};
  const DX=[0,1,0,-1],DY=[-1,0,1,0];
  if(cam.mal.has('liq'))T.LIQ.forEach((l,ch)=>{const a=lee(g=>{let n=0;const q=E.liq,V=(i,j)=>q['v'+i+','+j]===l;
      for(const k in q){if(k[0]==='v'){if(q[k]!==l)continue;n++;const[i,j]=k.slice(1).split(',').map(Number);g.beginPath();g.arc(i*2,j*2,1.18,0,7);g.fill();g.lineWidth=2.3;for(const[a,b]of[[1,0],[0,1]])if(V(i+a,j+b)){g.beginPath();g.moveTo(i*2,j*2);g.lineTo((i+a)*2,(j+b)*2);g.stroke()}if(V(i+1,j)&&V(i,j+1)&&V(i+1,j+1))g.fillRect(i*2,j*2,2,2)}
        else{const v=q[k];if(v[0]!==l)continue;n++;const[i,j]=k.slice(1).split(',').map(Number),cx=i*2+1,cy=j*2+1,m=v[1],b=[0,1,2,3].filter(d=>m>>d&1);g.lineWidth=1.62;
          const wob=(x,y)=>[(azar(x*7+1,y*13+3)-.5)*.5,(azar(x*11+5,y*3+7)-.5)*.5],s=d=>{const x=cx+DX[d],y=cy+DY[d],o=wob(x,y);return[x+(DX[d]?0:o[0]),y+(DY[d]?0:o[1])]},ce=wob(cx+.3,cy+.6),C=[cx+ce[0]*.8,cy+ce[1]*.8];
          if(!b.length){g.beginPath();g.arc(cx,cy,.85,0,7);g.fill();continue}
          if(b.length===2){const A=s(b[0]),B=s(b[1]);g.beginPath();g.moveTo(...A);g.quadraticCurveTo(...(b[1]-b[0]===2?C:[cx,cy]),...B);g.stroke()}else for(const d of b){g.beginPath();g.moveTo(...s(d));g.lineTo(...C);g.stroke()}
          for(const d of b){const X=i+DX[d],Y=j+DY[d];if(X<0||Y<0||X*2>=E.w||Y*2>=E.h){g.beginPath();g.moveTo(...s(d));g.lineTo(cx+DX[d]*5,cy+DY[d]*5);g.stroke()}}
          if(b.length===1){for(const[a,e]of[[0,0],[1,0],[0,1],[1,1]])if(V(i+a,j+e)){g.beginPath();g.moveTo(...C);g.lineTo((i+a)*2,(j+e)*2);g.stroke()}
            const d=(b[0]+2)%4,X=i+DX[d],Y=j+DY[d];if(X<0||Y<0||X*2>=E.w||Y*2>=E.h){g.beginPath();g.moveTo(...C);g.lineTo(cx+DX[d]*6,cy+DY[d]*6);g.stroke()}}}}
      return n});
    mete(cam.f,ch,a.hay?borron(a,w,h,3,2):a);mete(cam.h2,ch,a.hay?borron(a,w,h,8,2):a)});
  if(cam.mal.has('muros')){
    const traza=(g,ro,opaco)=>{let n=0;g.lineCap='butt';g.lineWidth=ro?1.05:.38;for(const k in E.muros){const v=E.muros[k];if((v[0]==='roca')!==ro)continue;if(opaco&&'avr'.includes(v[2]||'-'))continue;if(!ro&&!opaco&&'ar'.includes(v[2]||'-'))continue;n++;const[x,y]=k.split(',').map(Number),cx=x+.5,cy=y+.5,b=[0,1,2,3].filter(d=>v[1]>>d&1);
        g.beginPath();if(b.length===2&&(b[1]-b[0])!==2&&(ro||v[2]==='c'||v[2]==='d')){const A=[cx+DX[b[0]]*.5,cy+DY[b[0]]*.5],B=[cx+DX[b[1]]*.5,cy+DY[b[1]]*.5];g.moveTo(...A);if(v[2]==='d')g.lineTo(...B);else g.quadraticCurveTo(cx,cy,...B);g.stroke()}else{for(const d of b){g.moveTo(cx-DX[d]*.19,cy-DY[d]*.19);g.lineTo(cx+DX[d]*.5,cy+DY[d]*.5)}g.stroke();if(!b.length||ro){g.beginPath();g.arc(cx,cy,ro?.52:.2,0,7);g.fill()}}}return n};
    const mu=lee(g=>traza(g,false)),ro=lee(g=>{let n=traza(g,true);for(const k in E.suelo)if(E.suelo[k]==='macizo'){n++;g.fillRect(k%1000/2,Math.floor(k/1000)/2,.51,.51)}
        if(E.base==='macizo'){n++;g.fillRect(-M,-M,E.w+2*M,E.h+2*M);g.fillStyle='#000';for(const k in E.suelo)if(E.suelo[k]!=='macizo')g.fillRect(k%1000/2,Math.floor(k/1000)/2,.51,.51);g.fillStyle='#fff';g.fillRect(-M,-M,M,E.h+2*M);g.fillRect(E.w,-M,M,E.h+2*M);g.fillRect(-M,-M,E.w+2*M,M);g.fillRect(-M,E.h,E.w+2*M,M);traza(g,true)}
        else{for(const lado of[0,1])for(let i=0;i<E.h*2;i++){const x=lado?E.w*2-1:0;if(E.suelo[i*1000+x]==='macizo')g.fillRect(lado?E.w:-M,i/2,M,.51)}for(const lado of[0,1])for(let i=0;i<E.w*2;i++){const y=lado?E.h*2-1:0;if(E.suelo[y*1000+i]==='macizo')g.fillRect(i/2,lado?E.h:-M,.51,M)}}return n}),
      op=lee(g=>traza(g,false,true));
    cam.hayRoca=ro.hay;cam.hayMuro=mu.hay;const rb=ro.hay?borron(ro,w,h,3,2):ro;
    mete(cam.f,3,mu.hay?borron(mu,w,h,1,2):mu);mete(cam.g,0,rb);mete(cam.g,2,mu.hay?borron(mu,w,h,5,2):mu,1.5);mete(cam.h2,3,ro.hay?borron(ro,w,h,9,2):ro);
    for(let i=0;i<w*h;i++)cam.luz[i]=op[i]>110||rb[i]>150?1:0;cam.ver++}
  if(cam.mal.has('suelo'))cam.occ={};
  if(gl){gl.activeTexture(gl.TEXTURE5);texDat('F',w,h,cam.f,true);texDat('H',w,h,cam.h2,true);texDat('G',w,h,cam.g,true)}cam.mal.clear();return cam}
const mojado=(x,y)=>{const k=campos(),i=(Math.floor((y+M)*F)*k.w+Math.floor((x+M)*F))*4;return Math.max(k.f[i],k.f[i+1],k.f[i+2])};
const solido=(x,y)=>{const k=campos(),i=Math.floor((y+M)*F)*k.w+Math.floor((x+M)*F);return Math.max(k.f[i*4+3],k.g[i*4])};
/* la misma cuenta que hace la tarjeta gráfica, para saber dónde queda de verdad cada orilla */
const jh=(x,y)=>{let n=Math.imul(Math.imul(x,1597334673)^Math.imul(y,3812015801|0),1597334673);n^=n>>>15;return(n>>>8)/16777216};
const jv=(x,y)=>{const i=Math.floor(x),j=Math.floor(y),q=t=>t*t*t*(t*(t*6-15)+10),u=q(x-i),v=q(y-j),a=jh(i,j),b=jh(i+1,j),c=jh(i,j+1),d=jh(i+1,j+1);return(a+(b-a)*u)*(1-v)+(c+(d-c)*u)*v};
const jf=(x,y)=>{let a=.5,s=0;for(let i=0;i<4;i++){s+=a*jv(x,y);const X=1.6*x-1.2*y+7.3;y=1.2*x+1.6*y+7.3;x=X;a*=.5}return s/.9375},jf2=(x,y)=>(jv(x,y)*2+jv(x*2.1+5,y*2.1+5))/3,ss=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
const lee2=(A,ch,x,y)=>{const k=cam,u=Math.max(0,Math.min(k.w-1.001,(x+M)*F-.5)),v=Math.max(0,Math.min(k.h-1.001,(y+M)*F-.5)),i=Math.floor(u),j=Math.floor(v),a=u-i,b=v-j,o=(j*k.w+i)*4+ch,w=k.w*4;return((A[o]*(1-a)+A[o+4]*a)*(1-b)+(A[o+w]*(1-a)+A[o+w+4]*a)*b)/255};
function orilla(x,y,ch){campos();const f=lee2(cam.f,ch,x,y);if(f<.02)return-1;if(vivo!==true)return(f-.5)*1.35;const w=lee2(cam.h2,ch,x,y);const d=Math.max((f-.7)*1.15,(f-.5)*1.35+(jf(x*.85+3,y*.85+3)-.5)*.62+(jv(x*3.3,y*3.3)-.5)*.16+(jf(x*.31+60,y*.31+60)-.5)*3*ss(.2,.5,w));return-1+(d+1)*ss(0,.16,f)}
function piedra(x,y){campos();const g=lee2(cam.g,0,x,y);if(g<.02)return-1;if(vivo!==true)return(g-.5)*1.5;const d=(g-.5)*1.5+(1-ss(.04,.26,lee2(cam.g,2,x,y)))*((jf(x*.95+50,y*.95+50)-.5)*.8+(jf2(x*3.1,y*3.1)-.5)*.24+(jf(x*.36+80,y*.36+80)-.5)*1.5*ss(.3,.6,lee2(cam.h2,3,x,y)));return-1+(d+1)*ss(.02,.2,g)}
/* qué tan claro, contrastado y saturado va cada suelo; y cuánto varía a lo grande */
const GRA=n=>/^madera_oscura/.test(n)?[1.12,.9,.95]:/^(madera|tablas)/.test(n)?[.86,.8,.98]:/^marmol/.test(n)?[.8,.85,.9]:/^(losas|piedra|adoquin)/.test(n)?[.9,.88,.95]:/^(hierba|pasto)/.test(n)?[.93,1.08,.8]:/^nieve/.test(n)?[.86,.9,.9]:/^cueva_osc|volc/.test(n)?[1.12,1,1]:[.95,.95,.92];
const TIPO=n=>/^(madera|marmol|metal|nada|tablas)/.test(n)?2:/^(losas|adoquin|piedra_oscura)/.test(n)?1:/^espacio/.test(n)?2:0;
function trozo(L,cx,cy,px){ // -> dibuja el trozo y devuelve el lienzo, o null si falta una imagen
  const E=T.E,k=campos(),S=8,n=S*2,m=4,vis=new Set();
  for(let j=-m;j<n+m;j++)for(let i=-m;i<n+m;i++){const X=Math.min(E.w*2-1,Math.max(0,cx*n+i)),Y=Math.min(E.h*2-1,Math.max(0,cy*n+j)),v=E.suelo[Y*1000+X];if(v&&v!=='macizo')vis.add(v)}
  const base=E.base==='macizo'?'cueva_oscura':E.base,ord=[...vis].sort((a,b)=>(TIPO(a)-TIPO(b))||(a<b?-1:1)),pide={};let falta=false;
  for(const s of new Set([base,...ord,...(k.hayRoca?['roca_de_cueva']:[])])){if(!s||s==='nada')continue;const r=T.imgSuelo(s);if(!r)continue;if(!r.ok)falta=true;else pide[s]=r}
  if(c.width!==px||c.height!==px){c.width=c.height=px}gl.viewport(0,0,px,px);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);gl.enable(gl.BLEND);
  const usa=q=>{const P=pr[q];gl.useProgram(P.P);gl.uniform2f(P.u('uO'),cx*S,cy*S);gl.uniform1f(P.u('uS'),S);gl.uniform1f(P.u('uPx'),px/S);gl.uniform2f(P.u('uCam'),k.w/F,k.h/F);['F','H','G'].forEach((t,i)=>{gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,tx[t]);gl.uniform1i(P.u('u'+t),i)});gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);return P},va=()=>gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
  const suelo=(s,esBase)=>{const r=pide[s];if(!r&&s!=='nada')return;const P=usa('suelo');gl.activeTexture(gl.TEXTURE3);gl.bindTexture(gl.TEXTURE_2D,s==='nada'?texIm('roca0',(()=>{const q=document.createElement('canvas');q.width=q.height=4;return q})()):texIm('s:'+s,r.bm));gl.uniform1i(P.u('uT'),3);gl.uniform1f(P.u('uPer'),s==='nada'?4:T.casSuelo(s));gl.uniform1i(P.u('uTipo'),TIPO(s));gl.uniform1i(P.u('uBase'),esBase?1:0);gl.uniform3f(P.u('uGra'),...GRA(s));const nat=TIPO(s)===0,sp=/^espacio|metal/.test(s);gl.uniform4f(P.u('uVar'),s.length*3.7,sp?0:nat?.62:.42,/^(hierba|pasto)/.test(s)?.75:nat?.3:.12,0);
    if(!esBase){gl.activeTexture(gl.TEXTURE4);let t=k.occ[s];if(!t){const d=new Uint8Array(E.w*E.h*4);for(const q in E.suelo)if(E.suelo[q]===s){const x=q%1000,y=Math.floor(q/1000);if(x<E.w*2&&y<E.h*2){d[y*E.w*2+x]=255;if(nat)for(let b=-3;b<=3;b++)for(let a=-3;a<=3;a++){const X=x+a,Y=y+b;if(X>=0&&Y>=0&&X<E.w*2&&Y<E.h*2&&(E.suelo[Y*1000+X]||E.base)==='macizo')d[Y*E.w*2+X]=255}}}t=k.occ[s]=texDat('o:'+s,E.w*2,E.h*2,d,false)}gl.activeTexture(gl.TEXTURE4);gl.bindTexture(gl.TEXTURE_2D,tx['o:'+s]);gl.uniform1i(P.u('uOc'),4);gl.uniform2f(P.u('uOcS'),E.w*2,E.h*2);if(s==='nada')gl.blendFunc(gl.ZERO,gl.ONE_MINUS_SRC_ALPHA)}va()};
  if(base&&base!=='nada')suelo(base,true);for(const s of ord)suelo(s,false);
  T.LIQ.forEach((l,i)=>{for(const q in E.liq)if((E.liq[q][0].length>1?E.liq[q][0]:E.liq[q])===l){const P=usa('agua');gl.uniform1i(P.u('uL'),i);va();break}});
  if(k.hayMuro||k.hayRoca){usa('sombra');va()}
  if(k.hayRoca&&pide.roca_de_cueva){const P=usa('roca');gl.activeTexture(gl.TEXTURE3);gl.bindTexture(gl.TEXTURE_2D,texIm('s:roca_de_cueva',pide.roca_de_cueva.bm));gl.uniform1i(P.u('uT'),3);va()}
  return{c,falta}}
return{arranca,trozo,orilla,piedra,mojado,solido,campos,ensucia:q=>{if(cam)cam.mal.add(q)},reinicia:()=>{cam=null},M,F,get vivo(){return vivo===true}};
})();
