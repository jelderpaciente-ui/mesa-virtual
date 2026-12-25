/* Trazos con la tarjeta gráfica: cada trazo es una sola malla que dobla su textura sin cortes, y los
   caminos iguales se juntan en una sola superficie. Si no hay WebGL2, tiras.js los dibuja más sencillo. */
(()=>{
const VS=`#version 300 es
in vec2 p;in vec3 q;in vec2 t;uniform mat3 M;uniform vec2 R;out vec3 Q;out vec2 U;
void main(){vec2 x=(M*vec3(p,1.)).xy/R*2.-1.;gl_Position=vec4(x.x,-x.y,0.,1.);Q=q;U=t;}`;
/* q: recorrido, distancia al centro, medio ancho */
const CAB=`#version 300 es
precision highp float;in vec3 Q;in vec2 U;out vec4 C;uniform float total,al;uniform int punta;
float hondo(){float h=Q.z-abs(Q.y);if(punta==1){float f=max(max(-Q.x,Q.x-total),0.);return Q.z-length(vec2(f,Q.y));}if(punta==2)return min(h,min(Q.x,total-Q.x));return h;}
float lee(vec4 m){return m.r*3.-.5;}
`;
const FT=CAB+`uniform sampler2D T,K;uniform int une,negro;uniform float eps,fin;uniform vec2 Rm;
void main(){vec4 c=texture(T,U,-.6);float a=al;if(une==4){C=c*a*(1.-texture(K,gl_FragCoord.xy/Rm).g);return;}if(une==3){float v=lee(texture(K,gl_FragCoord.xy/Rm)),e=hondo(),q=v-e;vec2 de=vec2(dFdx(e),dFdy(e));for(int i=0;i<4;i++){vec2 o=i<2?vec2(float(i*2-1)*1.5,0.):vec2(0.,float(i*2-5)*1.5);q=max(q,lee(texture(K,(gl_FragCoord.xy+o)/Rm))-e-dot(de,o));}a*=smoothstep(fin,fin*2.2,q)*(1.-smoothstep(.02,.06,q))*smoothstep(.0,.05,e);C=vec4(.03,.028,.025,1.)*a;return;}if(une>0){float u=lee(texture(K,gl_FragCoord.xy/Rm)),d=clamp(une==2?Q.z-abs(Q.y):hondo(),-.5,2.5);a*=une==2?1.-smoothstep(.10,.30,u-d):1.-smoothstep(fin*1.3,fin*2.4+eps,u-d);}
C=negro==1?vec4(vec3(.02,.031,.039)*c.a,c.a)*a:c*a;}`;
const FS=CAB+`uniform float suave;void main(){float a=smoothstep(-suave,suave,hondo())*al;C=vec4(vec3(.02,.031,.039)*a,a);}`;
const FM=CAB+`uniform float huella;void main(){float d=hondo(),h=0.;if(huella>0.){float x=(abs(Q.y)-Q.z*.44)/.13;h=exp(-x*x)*smoothstep(0.,.5,d);}if(U.x>.5){float v=abs(Q.y)/Q.z;h=smoothstep(.405,.425,v)*(1.-smoothstep(.535,.555,v))*step(0.,Q.x)*step(Q.x,total);}C=vec4((d+.5)/3.,h,0.,1.);}`;
/* superficie común: textura fija al mapa, orillas gastadas, un poco hundida */
const VQ=`#version 300 es
void main(){vec2 v=vec2(gl_VertexID&1,gl_VertexID>>1);gl_Position=vec4(v*2.-1.,0.,1.);}`;
const FF=`#version 300 es
precision highp float;out vec4 C;uniform sampler2D T,K;uniform vec2 Rm,R,org;uniform float z,cas,al,borde;uniform vec3 tono;uniform mat2 inv;uniform int hoyo;
float h(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x*p.y+p.x*.37);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){return n(p)*.5+n(p*2.1+7.)*.27+n(p*4.3+3.)*.15+n(p*8.9+1.)*.08;}
/* la versión más suave solo manda en los rincones: ahí redondea el encuentro sin gastar las puntas */
float B(vec2 x){vec4 k=texture(K,x/2./Rm);return max(k.r,k.b-.008)*3.-.5;}
void main(){vec2 x=gl_FragCoord.xy,px=vec2(x.x,R.y-x.y),w=inv*(px-org);float d=B(x);if(d<-.32)discard;
float e=.06*z;vec2 g=vec2(B(x+vec2(e,0))-B(x-vec2(e,0)),B(x-vec2(0,e))-B(x+vec2(0,e)))/.12;
if(hoyo==1){ // abismo: pared de roca por repisas que baja a lo negro
 d+=(fb(w*1.15)-.5)*.42+(fb(w*4.2+9.)-.5)*.26;float f2=(n(w*17.)-.5)*.07,a=smoothstep(-.015,.03,d+f2),fu=smoothstep(-.20,.02,d)*.38*(1.-a);if(a+fu<.004)discard;
 float t=clamp(d/.78,0.,1.),q=t*3.2+(fb(w*2.3+11.)-.5)*1.9,fr=fract(q),es=clamp((floor(q)+smoothstep(.45,1.,fr))/3.2,0.,1.);vec2 s=normalize(g+vec2(1e-5));float luz=-dot(s,vec2(.707));
 float bu=fb(w*5.5)-fb(w*5.5+vec2(.22,.22));vec3 c=mix(texture(T,w/cas,-.5).rgb,texture(T,w.yx/cas*1.7,-.5).rgb,.45);c=mix(vec3(dot(c,vec3(.33))),c,.72);c*=1.+.30*luz+bu*1.4;c*=1.-.45*smoothstep(.25,.0,abs(fr-.42))*smoothstep(.06,.2,t);
 c*=1.+.16*(1.-smoothstep(.0,.07,d));c*=pow(1.-max(es,t*.55),1.55)*(1.-smoothstep(.72,1.,t));c*=tono;float A=a+fu;C=vec4(clamp(c,0.,1.)*a,A)*al;return;}
float ru=(fb(w*1.7)-.5)*.30+(fb(w*6.3+20.)-.5)*.16;d+=ru*borde;
float fino=(n(w*31.)-.5)*.10;float a=smoothstep(-.05,.07,d+fino);if(a<.004)discard;
vec3 c=texture(T,w/cas,-.5).rgb,c2=texture(T,mat2(.8,.6,-.6,.8)*w/cas*.61+.37,-.5).rgb;float m=smoothstep(.35,.65,fb(w*.55+40.));c=mix(c,c2,m*.8);
float hu=texture(K,x/2./Rm).g*(.55+.6*fb(w*vec2(1.3)+9.));c*=1.-.20*hu;
c*=.90+.24*(fb(w*.8+3.)-.2);float bo=1.-smoothstep(.0,.30,d);float luz=dot(normalize(g+vec2(1e-5)),vec2(.707));
c*=1.-bo*.30-bo*max(0.,luz)*.26;c*=1.+bo*max(0.,-luz)*.16;c*=tono;C=vec4(min(c,vec3(1.))*a,a)*al;}`;
/* redondea la unión en una copia a media escala: así los encuentros quedan suaves y sale barato */
const FB=`#version 300 es
precision highp float;out vec4 C;uniform sampler2D K;uniform vec2 Rm;uniform float r;
void main(){vec2 x=gl_FragCoord.xy*2.;vec4 s=texture(K,x/Rm)*2.;float g=s.r;for(int i=0;i<8;i++){float a=float(i)*.7854;vec2 e=vec2(cos(a),sin(a))*r*(i%2==0?1.:.55);s+=texture(K,(x+e)/Rm);g+=texture(K,(x+e*2.7)/Rm).r;}C=vec4(s.rg/10.,g/10.,1.);}`;
const mat3=(B,ox,oy)=>new Float32Array([B.a,B.b,0,B.c,B.d,0,B.e-ox,B.f-oy,1]);
let G=null,muerto=false;
function arranca(){if(G||muerto)return G;try{const cv=document.createElement('canvas');cv.width=cv.height=1024;const g=cv.getContext('webgl2',{alpha:true,antialias:true,premultipliedAlpha:true,preserveDrawingBuffer:false});if(!g)throw 0;
  const sh=(t,s)=>{const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS)&&!g.isContextLost())throw new Error(g.getShaderInfoLog(o));return o};
  const pr=(v,f)=>{const o=g.createProgram();g.attachShader(o,sh(g.VERTEX_SHADER,v));g.attachShader(o,sh(g.FRAGMENT_SHADER,f));['p','q','t'].forEach((n,i)=>g.bindAttribLocation(o,i,n));g.linkProgram(o);if(!g.getProgramParameter(o,g.LINK_STATUS)&&!g.isContextLost())throw new Error(g.getProgramInfoLog(o));const u={};return{o,u:n=>u[n]===undefined?u[n]=g.getUniformLocation(o,n):u[n]}};
  G={cv,g,tx:new Map(),max:Math.min(2048,g.getParameter(g.MAX_TEXTURE_SIZE)),tex:pr(VS,FT),som:pr(VS,FS),mas:pr(VS,FM),fun:pr(VQ,FF),bor:pr(VQ,FB),buf:g.createBuffer(),vao:g.createVertexArray(),vac:g.createVertexArray(),an:g.getExtension('EXT_texture_filter_anisotropic')};
  g.bindVertexArray(G.vao);g.bindBuffer(g.ARRAY_BUFFER,G.buf);[[0,2,0],[1,3,8],[2,2,20]].forEach(([i,n,o])=>{g.enableVertexAttribArray(i);g.vertexAttribPointer(i,n,g.FLOAT,false,28,o)});
  G.mt=g.createTexture();G.fb=g.createFramebuffer();G.mw=G.mh=0;G.fino=!!(g.getExtension('EXT_color_buffer_float')||g.getExtension('EXT_color_buffer_half_float'));G.m2=g.createTexture();G.f2=g.createFramebuffer();G.m2w=G.m2h=0;
  cv.addEventListener('webglcontextlost',e=>{e.preventDefault();G=null;T.alCargar&&setTimeout(()=>T.alCargar(),300)});
}catch(e){console.warn('trazos sin WebGL2',e&&e.message||'');muerto=true;G=null}return G}
function textura(clave,fuente,rep){const g=G.g;let t=G.tx.get(clave);if(t)return t;t=g.createTexture();g.bindTexture(g.TEXTURE_2D,t);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,fuente);g.generateMipmap(g.TEXTURE_2D);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR_MIPMAP_LINEAR);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_S,rep?g.REPEAT:g.CLAMP_TO_EDGE);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_T,rep===2?g.REPEAT:g.CLAMP_TO_EDGE);if(G.an)g.texParameterf(g.TEXTURE_2D,G.an.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(8,g.getParameter(G.an.MAX_TEXTURE_MAX_ANISOTROPY_EXT)));G.tx.set(clave,t);return t}
/* mallas: 7 números por vértice (x,y, recorrido,lado,medio ancho, u,v) */
const junta=l=>{let n=0;for(const a of l)n+=a.length;const r=new Float32Array(n);n=0;for(const a of l){r.set(a,n);n+=a.length}return r};
T.malla={
  viva:()=>!!arranca(),fino:()=>G&&G.fino,
  /* cinta: muestras [{x,y,s,a,h,k}]; u=uv(s). Cinco columnas, y en una curva cerrada el lado de adentro no se dobla sobre sí mismo */
  cinta(M,ext,uv,hw,alto){const o=[],N=ext?2:4;let ant=null;for(const m of M){const c=Math.cos(m.a),s=Math.sin(m.a),w=m.h+ext,F=[],u=uv?uv(m.s):0;for(let q=0;q<=N;q++){const v=q/N,e=(v*2-1)*w;let d=e;if(!ext&&m.k*d>.94)d=.94/m.k;F.push([m.x-s*d,m.y+c*d,m.s,e,hw||m.h,u,alto?.5+e/alto:v])}if(ant)for(let q=0;q<N;q++)o.push(...ant[q],...ant[q+1],...F[q],...F[q],...ant[q+1],...F[q+1]);ant=F}return new Float32Array(o)},
  junta,
  /* pasos: lista de órdenes; caja en px del lienzo destino */
  pinta(dst,caja,pasos,pad=0){const q=arranca();if(!q)return false;const g=q.g,N=q.max;pad=Math.min(220,Math.ceil(pad));const NN=N-2*pad,x0=Math.floor(caja[0]),y0=Math.floor(caja[1]),x1=Math.ceil(caja[2]),y1=Math.ceil(caja[3]);
    for(let ty=y0;ty<y1;ty+=NN)for(let tx=x0;tx<x1;tx+=NN){const dw=Math.min(NN,x1-tx),dh=Math.min(NN,y1-ty),ox=tx-pad,oy=ty-pad,w=dw+2*pad,h=dh+2*pad; // pad: lo que hace falta ver alrededor para que no se note el corte
      if(q.cv.width<w)q.cv.width=Math.min(N,Math.ceil(w/256)*256);if(q.cv.height<h)q.cv.height=Math.min(N,Math.ceil(h/256)*256);
      if(G!==q||g.isContextLost())return false;
      const vista=()=>{g.bindFramebuffer(g.FRAMEBUFFER,null);g.viewport(0,0,w,h);g.enable(g.BLEND);g.blendEquation(g.FUNC_ADD);g.blendFunc(g.ONE,g.ONE_MINUS_SRC_ALPHA)};g.disable(g.SCISSOR_TEST);vista();g.clearColor(0,0,0,0);g.clear(g.COLOR_BUFFER_BIT);
      const manda=v=>{g.bindVertexArray(q.vao);g.bindBuffer(g.ARRAY_BUFFER,q.buf);g.bufferData(g.ARRAY_BUFFER,v,g.STREAM_DRAW);g.drawArrays(g.TRIANGLES,0,v.length/7)};
      const base=(P,d)=>{g.uniformMatrix3fv(P.u('M'),false,mat3(d.B,ox-(d.dx||0),oy-(d.dy||0)));g.uniform2f(P.u('R'),w,h);g.uniform1f(P.u('total'),d.total);g.uniform1f(P.u('al'),d.al==null?1:d.al);g.uniform1i(P.u('punta'),d.punta||0)};
      for(const k of pasos){
        if(k.caja){const u=k.t==='mascara'?(k.suave||0)*3.2+8:0,a=Math.max(0,Math.floor(k.caja[0]-ox-u)),b=Math.max(0,Math.floor(k.caja[1]-oy-u)),c=Math.min(w,Math.ceil(k.caja[2]-ox+u)),e=Math.min(h,Math.ceil(k.caja[3]-oy+u)); // la máscara se limpia con margen: si no, asoman restos de la anterior
          if(c<=a||e<=b)continue;g.enable(g.SCISSOR_TEST);k.re=[a,h-e,c-a,e-b];g.scissor(...k.re)}
        const lugar=(tx,fb,a,b,A,B)=>{const W=Math.max(A,Math.min(N,Math.ceil(a/256)*256)),H=Math.max(B,Math.min(N,Math.ceil(b/256)*256));g.activeTexture(g.TEXTURE0);g.bindTexture(g.TEXTURE_2D,tx);q.fino?g.texImage2D(g.TEXTURE_2D,0,g.RGBA16F,W,H,0,g.RGBA,g.HALF_FLOAT,null):g.texImage2D(g.TEXTURE_2D,0,g.RGBA8,W,H,0,g.RGBA,g.UNSIGNED_BYTE,null);for(const[u,v]of[[g.TEXTURE_MIN_FILTER,g.LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR],[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE]])g.texParameteri(g.TEXTURE_2D,u,v);g.bindFramebuffer(g.FRAMEBUFFER,fb);g.framebufferTexture2D(g.FRAMEBUFFER,g.COLOR_ATTACHMENT0,g.TEXTURE_2D,tx,0);if(q.fino&&g.checkFramebufferStatus(g.FRAMEBUFFER)!==g.FRAMEBUFFER_COMPLETE){q.fino=false;return lugar(tx,fb,a,b,A,B)}return[W,H]};
        if(k.t==='mascara'){ // unión de todos los trazos iguales: gana la distancia más honda
          if(q.mw<w||q.mh<h)[q.mw,q.mh]=lugar(q.mt,q.fb,w,h,q.mw,q.mh);
          g.activeTexture(g.TEXTURE1);g.bindTexture(g.TEXTURE_2D,null);g.activeTexture(g.TEXTURE0);g.bindTexture(g.TEXTURE_2D,null);
          g.bindFramebuffer(g.FRAMEBUFFER,q.fb);g.viewport(0,0,w,h);g.clearColor(0,0,0,1);g.clear(g.COLOR_BUFFER_BIT);g.clearColor(0,0,0,0);g.blendEquation(g.MAX);g.useProgram(q.mas.o);for(const d of k.l){base(q.mas,d);g.uniform1f(q.mas.u('huella'),k.huella||0);manda(d.v)}
          if(k.suave){const a=Math.ceil(w/2),b=Math.ceil(h/2);if(q.m2w<a||q.m2h<b)[q.m2w,q.m2h]=lugar(q.m2,q.f2,a,b,q.m2w,q.m2h);g.bindFramebuffer(g.FRAMEBUFFER,q.f2);g.viewport(0,0,a,b);if(k.re)g.scissor(k.re[0]>>1,k.re[1]>>1,(k.re[2]>>1)+1,(k.re[3]>>1)+1);g.disable(g.BLEND);g.useProgram(q.bor.o);g.activeTexture(g.TEXTURE0);g.bindTexture(g.TEXTURE_2D,q.mt);g.uniform1i(q.bor.u('K'),0);g.uniform2f(q.bor.u('Rm'),q.mw,q.mh);g.uniform1f(q.bor.u('r'),k.suave);g.bindVertexArray(q.vac);g.drawArrays(g.TRIANGLE_STRIP,0,4)}
          vista();continue}
        if(k.t==='sombra'){g.useProgram(q.som.o);for(const d of k.l){base(q.som,d);g.uniform1f(q.som.u('suave'),d.suave);manda(d.v)}continue}
        if(k.t==='tex'){const P=q.tex;g.useProgram(P.o);g.activeTexture(g.TEXTURE1);g.bindTexture(g.TEXTURE_2D,k.une?q.mt:null);g.activeTexture(g.TEXTURE0);g.uniform1i(P.u('T'),0);g.uniform1i(P.u('K'),1);g.uniform2f(P.u('Rm'),q.mw,q.mh);
          for(const d of k.l){g.bindTexture(g.TEXTURE_2D,textura(d.clave,d.img,d.rep));base(P,d);g.uniform1i(P.u('une'),k.une||0);g.uniform1i(P.u('negro'),d.negro?1:0);g.uniform1f(P.u('eps'),1.2/k.z);g.uniform1f(P.u('fin'),q.fino?.002:.012);manda(d.v)}continue}
        if(k.t==='funde'){const P=q.fun;g.useProgram(P.o);g.activeTexture(g.TEXTURE1);g.bindTexture(g.TEXTURE_2D,q.m2);g.activeTexture(g.TEXTURE0);g.bindTexture(g.TEXTURE_2D,textura(k.clave,k.img,2));g.uniform1i(P.u('T'),0);g.uniform1i(P.u('K'),1);g.uniform2f(P.u('Rm'),q.m2w,q.m2h);g.uniform2f(P.u('R'),w,h);g.uniform2f(P.u('org'),k.org[0]-ox,k.org[1]-oy);g.uniform1f(P.u('z'),k.z);g.uniform1f(P.u('cas'),k.cas);g.uniform1f(P.u('al'),1);g.uniform1f(P.u('borde'),k.borde==null?1:k.borde);g.uniform1i(P.u('hoyo'),k.hoyo||0);g.uniform3fv(P.u('tono'),k.tono||[1,1,1]);g.uniformMatrix2fv(P.u('inv'),false,k.inv);g.bindVertexArray(q.vac);g.drawArrays(g.TRIANGLE_STRIP,0,4)}}
      g.disable(g.SCISSOR_TEST);dst.save();dst.setTransform(1,0,0,1,0,0);dst.imageSmoothingEnabled=false;dst.drawImage(q.cv,pad,q.cv.height-h+pad,dw,dh,tx,ty,dw,dh);dst.restore()}
    return true}};
})();
