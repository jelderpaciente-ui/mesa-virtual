/* Fuera de Claude (dentro de la Mesa Virtual): los mapas se guardan en este navegador. */
(()=>{
if(window.claude&&new URLSearchParams(location.search).get('mesa')!=='1')return;
window.TALLER_LOCAL=true;
const abre=new Promise((res,rej)=>{const r=indexedDB.open('taller-mapas',1);r.onupgradeneeded=()=>{r.result.createObjectStore('docs');r.result.createObjectStore('imgs')};r.onsuccess=()=>res(r.result);r.onerror=()=>rej(r.error)});
const pide=r=>new Promise((a,b)=>{r.onsuccess=()=>a(r.result);r.onerror=()=>b(r.error)});
const D={},urls={},subs=[];const copia=o=>JSON.parse(JSON.stringify(o)),md={fromCache:false,hasPendingWrites:false};
const lista=(async()=>{const b=await abre;const t=b.transaction(['docs','imgs']),k=await pide(t.objectStore('docs').getAllKeys()),v=await pide(t.objectStore('docs').getAll()),ik=await pide(t.objectStore('imgs').getAllKeys()),iv=await pide(t.objectStore('imgs').getAll());k.forEach((q,i)=>D[q]=v[i]);ik.forEach((q,i)=>urls[q]=URL.createObjectURL(iv[i]));return b})();
const snap=p=>({id:p.split('/').pop(),exists:p in D,data:()=>D[p],metadata:md});
const hijos=c=>Object.keys(D).filter(k=>k.startsWith(c+'/')&&k.split('/').length===c.split('/').length+1).sort().map(snap),col=c=>{const docs=hijos(c);return{docs,size:docs.length,empty:!docs.length,metadata:md}};
const avisa=p=>{const c=p.split('/').slice(0,-1).join('/');for(const s of subs)if(s.on&&(s.p===p||s.p===c))setTimeout(()=>s.on&&s.f(s.c?col(s.p):snap(s.p)),0)};
const canal='BroadcastChannel'in window?new BroadcastChannel('taller-mapas'):null;if(canal)canal.onmessage=e=>{const[p,d]=e.data;if(d===null)delete D[p];else D[p]=d;avisa(p)};
const guarda=async(p,d)=>{const b=await lista;await new Promise((a,x)=>{const t=b.transaction('docs','readwrite');d===null?t.objectStore('docs').delete(p):t.objectStore('docs').put(d,p);t.oncomplete=a;t.onerror=()=>x({code:/quota/i.test(t.error?.name||'')?'quota_exceeded':'unavailable'})});if(d===null)delete D[p];else D[p]=d;avisa(p);canal?.postMessage([p,d])};
const oye=(p,c,f,e)=>{const s={p,c,f,on:true};subs.push(s);lista.then(()=>s.on&&f(c?col(p):snap(p)),()=>e&&e({code:'unavailable'}));return()=>{s.on=false;subs.splice(subs.indexOf(s),1)}};
const doc=p=>({id:p.split('/').pop(),path:p,get:async()=>{await lista;return snap(p)},set:d=>guarda(p,copia(d)),update:async d=>{await lista;if(!(p in D))throw{code:'invalid_argument'};return guarda(p,{...D[p],...copia(d)})},delete:()=>guarda(p,null),acquire:async()=>({acquired:true}),onSnapshot:(f,e)=>oye(p,false,f,e)});
const db={doc,collection:p=>({path:p,get:async()=>{await lista;return col(p)},onSnapshot:(f,e)=>oye(p,true,f,e)})};
const assets={upload:async blob=>{const id='i'+Date.now().toString(36)+Math.random().toString(36).slice(2,8),b=await lista;await pide(b.transaction('imgs','readwrite').objectStore('imgs').put(blob,id));urls[id]=URL.createObjectURL(blob);return{id}}};
const downloads={save:async({filename,data})=>{const u=URL.createObjectURL(data instanceof Blob?data:new Blob([data]));const a=document.createElement('a');a.href=u;a.download=filename;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),6e4)}};
T.blob=id=>urls[id]||'';
window.TALLER_CLAUDE={use:async n=>{if(n==='db'){try{await lista;return db}catch{return null}}return{assets,downloads}[n]||null}};
try{navigator.storage?.persist?.()}catch{}
})();
