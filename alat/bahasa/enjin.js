// Bahasa paparan: Bahasa Melayu ialah asal, English pilihan (skrin log masuk dan Tetapan). Dijana oleh alat/bahasa/bina.py daripada alat/bahasa/bahasa.txt.
// Kod game kekal menulis teks Melayu; teks itu diterjemah tepat sebelum dipaparkan (DOM dan canvas). Nama watak dan sembang pemain tidak diterjemah.
const BHS=(()=>{let kod='ms';try{kod=localStorage.getItem('rimba-bahasa')==='en'?'en':'ms'}catch(e){}
 const D=new Map(),POLA=[],cache=new Map(),lari=s=>s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
 for(const[a,b]of BHS_KAMUS)if(/#|\{\}/.test(a)){const j=[];POLA.push([new RegExp('^'+a.split(/(#|\{\})/).map(t=>t==='#'?(j.push(1),'([\\d.,]*\\d|∞)'):t==='{}'?(j.push(0),'(.+?)'):lari(t)).join('')+'$'),b,j,a.replace(/#|\{\}/g,'').length-j.filter(v=>!v).length*2])}else D.set(a,b);
 POLA.sort((a,b)=>b[3]-a[3]);
 function satu(t){if(D.has(t))return D.get(t);for(const[r,b,j]of POLA){const m=r.exec(t);if(!m)continue;const n=[],k=[];j.forEach((v,i)=>v?n.push(m[i+1]):k.push(terjemah(m[i+1])));return b.replace(/#|\{\}/g,x=>x==='#'?n.shift()??'':k.shift()??'')}}
 function pecah(t){for(const s of[/\n/,/(?<=[.!?]) +(?=[A-Z0-9+★])/,/ {2,}/,/ · /,/, /]){const l=t.split(s);if(l.length<2)continue;const p=l.map(terjemah);if(p.some((v,i)=>v!==l[i])){const g=t.match(new RegExp(s.source,'g'));return p.reduce((a,v,i)=>a+g[i-1]+v)}}}
 const asing=new Set();
 function terjemah(s){if(kod==='ms'||s.length>900||!/[A-Za-z]{2}/.test(s))return s;let r=cache.get(s);if(r!==undefined)return r;const m=/^(\s*)([\s\S]*?)(\s*)$/.exec(s),t=m[2],h=satu(t)??pecah(t);if(h===undefined&&asing.size<4e3)asing.add(t);r=h===undefined?s:m[1]+h+m[3];if(cache.size>5e3)cache.clear();cache.set(s,r);return r}
 // DOM: teks asal diingat supaya bahasa boleh ditukar tanpa memuat semula
 const asal=new WeakMap(),LANGKAU='#log,#siaran,#sembang input,script,style,textarea,.watak b,#mname,[data-asli]',ATR=['title','aria-label','placeholder'];
 function teks(n){const v=n.nodeValue,a=asal.get(n);const src=a&&a[1]===v?a[0]:v;if(!/[A-Za-z]{2}/.test(src)||n.parentElement?.closest(LANGKAU))return;const o=terjemah(src);asal.set(n,[src,o]);if(o!==v)n.nodeValue=o}
 function atr(e){for(const k of ATR){const v=e.getAttribute(k);if(!v)continue;let a=asal.get(e);if(!a)asal.set(e,a={});const src=a[k]&&a[k][1]===v?a[k][0]:v,o=terjemah(src);a[k]=[src,o];if(o!==v)e.setAttribute(k,o)}}
 function jalan(n){if(n.nodeType===3)return teks(n);if(n.nodeType!==1||n.matches('script,style,canvas:not([aria-label]):not([title])'))return;atr(n);for(let c=n.firstChild;c;c=c.nextSibling)jalan(c)}
 const semua=()=>{document.documentElement.lang=kod;jalan(document.body)};
 new MutationObserver(l=>{for(const m of l)if(m.type==='childList')m.addedNodes.forEach(jalan);else if(m.type==='characterData')teks(m.target);else atr(m.target)}).observe(document.documentElement,{subtree:true,childList:true,characterData:true,attributes:true,attributeFilter:ATR});
 // Canvas: nama kawasan, NPC, monster dan nombor terapung
 for(const f of['fillText','strokeText','measureText']){const a=CanvasRenderingContext2D.prototype[f];CanvasRenderingContext2D.prototype[f]=function(s,...r){return a.call(this,terjemah(String(s)),...r)}}
 document.addEventListener('DOMContentLoaded',semua);if(document.body)semua();
 return{get kod(){return kod},t:terjemah,asing,set(k){kod=k==='en'?'en':'ms';cache.clear();try{localStorage.setItem('rimba-bahasa',kod)}catch(e){}semua()}}})();
