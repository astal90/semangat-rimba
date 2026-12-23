// Bina ringan.js: senarai segi tiga yang lebih ringan bagi setiap model, untuk telefon.
// Verteks asal dikongsi, jadi hanya indeks yang disimpan. Jalankan semula bila model baru ditambah atau diganti:
//   npm i meshoptimizer --prefix /tmp/mo && node alat/ringan/bina.mjs /tmp/mo
import fs from 'fs';import path from 'path';import vm from 'vm';import {pathToFileURL} from 'url';
const {MeshoptSimplifier:M}=await import(pathToFileURL(path.resolve(process.argv[2],'node_modules/meshoptimizer/index.js')).href).catch(()=>import(pathToFileURL(path.resolve(process.argv[2],'node_modules/meshoptimizer/index.module.js')).href));await M.ready;
// sasaran bilangan segi tiga ikut jenis fail; nombor ketiga = had ralat (NPC dan pet nampak bertompok kalau terlalu ringan)
const SASAR=[[/^hero-[fm]\.js$/,16000],[/^mount-/,14000],[/^npc-/,12000,.012],[/^mob-/,5000],[/^pet-/,12000,.012],[/^wpn-/,4000]];
const root=path.resolve(path.dirname(new URL(import.meta.url).pathname),'../..'),out={};
for(const f of fs.readdirSync(root).sort()){const s=SASAR.find(([r])=>r.test(f));if(!s||!f.endsWith('.js'))continue;const c={};const src=fs.readFileSync(path.join(root,f),'utf8'),n=/const ([A-Z_0-9]+)\s*=/.exec(src)[1];vm.runInNewContext(src+`;this.H=${n}`,c);const H=c.H,raw=b=>{const u=Buffer.from(b,'base64');return u.buffer.slice(u.byteOffset,u.byteOffset+u.length)};
 const pos=Float32Array.from(new Int16Array(raw(H.pos)),v=>v/32000),nor=Float32Array.from(new Int8Array(raw(H.nor)),v=>v/127),uv=Float32Array.from(new Uint16Array(raw(H.uv)),v=>v/65535),ix=Uint32Array.from(H.i32?new Uint32Array(raw(H.i)):new Uint16Array(raw(H.i)));
 const n1=pos.length/3,at=new Float32Array(n1*5);for(let i=0;i<n1;i++)at.set([nor[i*3],nor[i*3+1],nor[i*3+2],uv[i*2],uv[i*2+1]],i*5);
 const t=s[1]*3;if(ix.length<=t*1.2)continue;const[r,e]=M.simplifyWithAttributes(ix,pos,3,at,5,[.3,.3,.3,.6,.6],null,t,s[2]||.05,[]);
 if(n1>65535)throw Error(f+' terlalu banyak verteks');out[n]=Buffer.from(Uint16Array.from(r).buffer).toString('base64');console.log(f,ix.length/3,'->',r.length/3,'ralat',e.toFixed(4))}
fs.writeFileSync(path.join(root,'ringan.js'),'// Dijana oleh alat/ringan/bina.mjs. Jangan ubah dengan tangan.\nconst RINGAN=new Map();\n'+Object.entries(out).map(([n,b])=>`typeof ${n}!=='undefined'&&RINGAN.set(${n},"${b}");\n`).join(''));
