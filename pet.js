// Sistem pet: telur, tetasan, unsur, evolve, kompos dan bingkai pet. Dimuat sebelum skrip utama index.html.
// ---------- Data yang senang diubah ----------
// Spesies pet. Untuk tambah pet baru: tambah di sini, dan tambah tiga modelnya (peringkat 1-3) serta telurnya dalam PMODEL.
const PET={pocong:{n:'Pocong',telur:'Telur Pocong',harga:800,at:1}};
const STAGE=['Small','Adult','Legendary'],EVOLVE=[20,40];            // level untuk evolve ke Adult dan ke Legendary
const TETAS=5*60e3,TETAS_MAX=6,TELUR_MAX=24,PET_MAX=16,BINTANG=5,BINTANG_KUASA=.12; // masa tetas (ms) dan had
const KOMPOS_LV=20,KOMPOS_TAMBAH=1,KOMPOS_AKAR=1.2,AKAR_HARGA=500;   // kompos: level minimum kedua-dua pet, bintang yang ditambah biasa dan dengan Akar Kayu
const AKAR_JATUH=[.03,.15,1];                                        // peluang monster menjatuhkan Akar Kayu: biasa, Ketua, Raja Akar
const NAMA_PET=12;                                                   // panjang nama pet
const PET_KELUAR=2,ROH_HARGA=5000;                                   // had panggil biasa; Azimat Tiga Roh menambahnya kepada 3
const UNSUR={api:{n:'Api',c:'#ff6a3a'},air:{n:'Air',c:'#4aa8ff'},angin:{n:'Angin',c:'#4fe0b8'},tanah:{n:'Tanah',c:'#d09a5a'},petir:{n:'Petir',c:'#b884ff'}};
const PETIR=.05,UNSUR_KUAT=1.15;                                     // peluang unsur Petir; kuasa tambahan di map yang sepadan
const MAP_UNSUR={kota:'angin',rimba:'angin',gurun:'tanah',paya:'air',ais:'air',api:'api'};
const PET_TUGAS=8;                                                   // level pet untuk tugasan "Ikatan roh"
// ---------- Kiraan ----------
const stage=p=>1+(p.ev||0);
const bolehEvolve=p=>(p.ev||0)<EVOLVE.length&&p.lv>=EVOLVE[p.ev||0];
const petKuat=(p,m=z)=>p.u==='petir'||p.u===MAP_UNSUR[m];
const petPow=p=>(6+p.lv*2.6)*PET[p.k].at*(1+.35*(p.ev||0))*(1+BINTANG_KUASA*p.s)*(petKuat(p)?UNSUR_KUAT:1);
// Kompos: pet yang sama jenis, kedua-duanya level 20 ke atas, dan unsur sama atau salah satunya Petir
const bolehKompos=(a,b)=>a!==b&&a.k===b.k&&a.lv>=KOMPOS_LV&&b.lv>=KOMPOS_LV&&(a.u===b.u||a.u==='petir'||b.u==='petir');
const namaPet=q=>q.n||PET[q.k].n;
// Bintang boleh ada pecahan (Akar Kayu menambah lebih daripada satu); nama hanya menunjukkan bintang penuh
const bintang=q=>Math.floor((q.s||0)+1e-6),tandaBintang=q=>bintang(q)?' ★'+bintang(q):'',perpuluhan=v=>String(Math.round(v*10)/10);
const hadPet=()=>P.slot3?3:PET_KELUAR;
const unsurRawak=()=>Math.random()<PETIR?'petir':['api','air','angin','tanah'][Math.random()*4|0];
const idBaru=()=>Date.now()+Math.random();
// ID kekal setiap pet: 'P-' dan 12 aksara rawak (60 bit), jadi tak berulang antara pemain. Tak berubah selepas evolve, tukar nama atau tukar peranti.
const idPet=()=>'P-'+[...crypto.getRandomValues(new Uint8Array(12))].map(v=>'0123456789ABCDEFGHJKMNPQRSTVWXYZ'[v&31]).join('');
function idLama(){const ada=new Set();for(const q of P.pets){if(typeof q.id==='string'&&/^P-/.test(q.id)&&!ada.has(q.id)){ada.add(q.id);continue}const l=q.id;q.id=idPet();ada.add(q.id);const i=P.on.indexOf(l);if(i>=0)P.on[i]=q.id}}
const bersihNama=v=>String(v??'').replace(/[^\p{L}\p{N} _'.-]/gu,'').replace(/\s+/g,' ').trim().slice(0,NAMA_PET);
// Tinggi pet berbanding tinggi watak (TG*BW), jadi pet ikut membesar bila watak dibesarkan. Rakun lebih kecil di PC sahaja.
const NISBAH={pocong1:.5,pocong2:.76,pocong3:.92},RAKUN_PC=.7,layarPC=()=>innerWidth>760&&innerHeight>520;
const skalaPet=r=>r.pm==='rakun'?layarPC()?RAKUN_PC:1:NISBAH[r.pm]?NISBAH[r.pm]*TG*BW/PMODEL[r.pm].s:1;
const tinggiPet=(k,st)=>NISBAH[k+st]?NISBAH[k+st]*TG*BW+(st===3?.12:0):PMODEL[k+st]?.s||1;
// Nama dan bintang di atas kepala pet yang dipanggil
function tagPet(x,y,k,st,u,n,s){const a=pr(x,floorY(x,y)+tinggiPet(k,st)+.12,y);if(a[2]&&a[0]>-80&&a[0]<VW+80)tag(a[0],a[1],n+(s?' ★'+s:''),UNSUR[u]?.c||'#fff4e0',layarPC()?13:11)}
function labelPet(){for(const q of pets)if(P.merge?.d!==q.d)tagPet(q.x,q.y,q.d.k,stage(q.d),q.d.u,namaPet(q.d),bintang(q.d))}
// ---------- Model: fail statik dengan rangka ringkas kita sendiri ----------
// b: tulang [induk,x,y,z] (kedudukan mutlak, tinggi model = 1). w: berat setiap tulang bagi satu titik. s: tinggi dalam dunia. ik: kamera ikon.
const _ss=(a,b,x)=>{x=Math.max(0,Math.min(1,(x-a)/(b-a)));return x*x*(3-2*x)};
const PMODEL={
 telur:{v:()=>typeof PET_TELUR!=='undefined'&&PET_TELUR,s:.95,ik:{y:.47,d:3,yaw:.35,ex:.5},b:[[-1,0,0,0]],w:()=>[[0,1]]},
 pocong1:{v:()=>typeof PET_KECIL!=='undefined'&&PET_KECIL,f:'kecil',s:.95,ik:{y:.5,d:2.9,yaw:.3,ex:.42},b:[[-1,0,0,0],[0,0,.1,0],[1,0,.42,0],[1,.19,.36,0],[1,-.19,.36,0],[1,.08,.12,0],[1,-.08,.12,0]],
  w:(x,y)=>{const a=Math.abs(x),L=x>=0?0:1,ar=_ss(.17,.23,a)*_ss(.12,.2,y)*(1-_ss(.4,.45,y)),lg=1-_ss(.05,.12,y),hd=_ss(.38,.46,y)*(1-ar);return[[3+L,ar],[5+L,lg],[2,hd],[1,Math.max(0,1-ar-lg-hd)]]}},
 pocong2:{v:()=>typeof PET_DEWASA!=='undefined'&&PET_DEWASA,f:'dewasa',s:1.6,ik:{y:1.13,d:2.7,yaw:.3,ex:.45},b:[[-1,0,0,0],[0,0,.5,0],[1,0,.6,0],[2,0,.82,0],[2,.11,.76,0],[2,-.11,.76,0],[1,.045,.5,0],[1,-.045,.5,0],[6,.045,.28,0],[7,-.045,.28,0],[1,.1,.42,0],[1,-.1,.42,0]],
  w:(x,y)=>{const a=Math.abs(x),L=x>=0?0:1,ar=_ss(.085,.115,a)*_ss(.4,.46,y)*(1-_ss(.78,.83,y)),tn=_ss(.1,.16,a)*(1-_ss(.4,.46,y)),lg=(1-_ss(.42,.54,y))*(1-tn)*(1-ar),sh=lg*(1-_ss(.24,.32,y)),hd=_ss(.79,.84,y)*(1-ar),r=Math.max(0,1-ar-tn-lg-hd),ch=r*_ss(.52,.64,y),k=_ss(-.02,.02,x),th=lg-sh;return[[4+L,ar],[10+L,tn],[8+L,sh],[3,hd],[6,th*k],[7,th*(1-k)],[2,ch],[1,r-ch]]}},
 pocong3:{v:()=>typeof PET_AGUNG!=='undefined'&&PET_AGUNG,f:'agung',s:2,ik:{y:1.45,d:3,yaw:.25,ex:.5},b:[[-1,0,0,0],[0,0,.4,0],[1,0,.6,0],[2,0,.83,0],[2,.12,.76,0],[2,-.12,.76,0],[1,.17,.35,0],[1,-.17,.35,0],[1,0,.38,0]],
  w:(x,y)=>{const a=Math.abs(x),L=x>=0?0:1,sd=_ss(.165,.21,a),ar=_ss(.1,.13,a)*(1-sd)*_ss(.4,.47,y)*(1-_ss(.78,.84,y)),hd=_ss(.79,.85,y)*(1-sd)*(1-ar),hm=(1-_ss(.15,.42,y))*(1-sd),r=Math.max(0,1-sd-ar-hd-hm),ch=r*_ss(.5,.64,y);return[[6+L,sd],[4+L,ar],[3,hd],[8,hm],[2,ch],[1,r-ch]]}},
 rakun:{v:()=>typeof PET_RAKUN!=='undefined'&&PET_RAKUN,s:.66,ik:{y:.33,d:3,yaw:.85,ex:.8},b:[[-1,0,0,0],[0,0,.45,.15],[1,0,.62,.42],[1,0,.36,-.24],[1,.13,.33,.42],[1,-.13,.33,.42],[1,.13,.33,-.1],[1,-.13,.33,-.1]],
  w:(x,y,z)=>{const tl=(1-_ss(-.3,-.2,z))*(z<-.3?1:1-_ss(.38,.44,y)),lg=(1-_ss(.2,.34,y))*(1-tl),hd=_ss(.32,.46,z)*_ss(.5,.62,y),k=_ss(-.03,.03,x),f=z>.17?4:6;return[[3,tl],[f,lg*k],[f+1,lg*(1-k)],[2,hd],[1,Math.max(0,1-tl-lg-hd)]]}}};
const _pg={};
function petModel(k){if(_pg[k]!==undefined)return _pg[k];const M=PMODEL[k],H=M&&M.v();if(!H)return _pg[k]=null;
 const raw=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0)).buffer,f=(a,q)=>Float32Array.from(a,v=>v/q),g=new T3.BufferGeometry(),set=(n,a,s)=>g.setAttribute(n,new T3.BufferAttribute(a,s));
 set('position',f(new Int16Array(raw(H.pos)),32000),3);set('normal',f(new Int8Array(raw(H.nor)),127),3);set('uv',f(new Uint16Array(raw(H.uv)),65535),2);g.setIndex(new T3.BufferAttribute(H.i32?new Uint32Array(raw(H.i)):new Uint16Array(raw(H.i)),1));ringankan(g,H);
 const A=g.attributes.position,n=A.count,si=new Uint16Array(n*4),sw=new Float32Array(n*4);
 for(let i=0;i<n;i++){const l=M.w(A.getX(i),A.getY(i),A.getZ(i)).filter(e=>e[1]>.001).sort((a,b)=>b[1]-a[1]).slice(0,4),t=l.reduce((a,e)=>a+e[1],0)||1;l.forEach((e,j)=>{si[i*4+j]=e[0];sw[i*4+j]=e[1]/t})}
 set('skinIndex',si,4);set('skinWeight',sw,4);
 const t=new T3.TextureLoader().load('pet-'+(M.f||k)+'.jpg');t.flipY=false;t.encoding=T3.sRGBEncoding;t.anisotropy=4;
 // sedikit cahaya sendiri supaya mata dan api hijau tak hilang di kawasan gelap
 return _pg[k]={g,t,m:new T3.MeshStandardMaterial({map:t,roughness:.85,color:new T3.Color(.74,.74,.74),emissive:new T3.Color(.14,.14,.14),emissiveMap:t})}}
function petRig(k,u){const G=petModel(k);if(!G)return null;const M=PMODEL[k],o=new T3.Group(),body=new T3.Group(),B=M.b.map(()=>new T3.Bone());o.add(body);
 M.b.forEach(([p,x,y,z],i)=>{const q=p<0?[0,0,0,0]:M.b[p];B[i].position.set(x-q[1],y-q[2],z-q[3]);if(p>=0)B[p].add(B[i])});
 const q=new T3.SkinnedMesh(G.g,G.m);q.add(B[0]);q.bind(new T3.Skeleton(B));q.frustumCulled=false;q.castShadow=true;q.scale.setScalar(M.s);body.add(q);
 if(u&&UNSUR[u]){const c=glowS(UNSUR[u].c,M.s*1.5,.3);c.position.y=M.s*.42;c.renderOrder=-1;body.add(c)}   // cahaya unsur di belakang badan
 return{o,body,pm:k,B,tex:G.t}}
// k: nama spesies, 'telur', 'rakun' atau 'harimau'; s: peringkat pet; u: unsur
function animal(k,s=1,u){const r=k==='harimau'?tigerRig():petRig(PMODEL[k]?k:k+s,u);if(r)return r;const o=new T3.Group(),body=new T3.Group();o.add(body);return{o,body,B:[]}}
function aAnimal(r,t,mov,atk=0){if(r.tiger)return tigerAnim(r,t,mov,atk);const B=r.B,b=r.body,S=Math.sin,w=mov?1:0,br=S(t*2);
 if(r.pm==='pocong1'){ // melompat macam pocong
  const f=t*7.5,h=w*Math.abs(S(f)),sq=w*(1-h)*.1;b.position.y=h*.3;b.position.z=atk*.35;b.scale.set(1+sq,1-sq+br*.01,1+sq);B[1].rotation.set(w*.1+atk*.45,0,S(t*1.4)*.03);B[2].rotation.set(-w*.12+S(t*1.7)*.04-atk*.2,w?0:S(t*.8)*.25,S(t*1.1)*.06);
  B[3].rotation.set(-w*.5-atk*1.3,0,.1+h*.7+br*.05);B[4].rotation.set(-w*.5-atk*1.3,0,-.1-h*.7-br*.05);B[5].rotation.x=h*.4;B[6].rotation.x=h*.4}
 else if(r.pm==='pocong2'){const f=S(t*7.5)*w;b.position.z=atk*.3;B[1].position.y=.5+w*Math.abs(Math.cos(t*7.5))*.012;B[1].rotation.set(0,f*.07,0);B[2].rotation.set(w*.1+br*.015+atk*.3,-f*.1,S(t*.9)*.015);B[3].rotation.set(-w*.05+S(t*1.2)*.04,w?0:S(t*.6)*.3,0);
  B[4].rotation.set(-f*.35-atk*1.7+br*.03,0,.06);B[5].rotation.set(f*.35-atk*1.7+br*.03,0,-.06);B[6].rotation.x=f*.5;B[7].rotation.x=-f*.5;B[8].rotation.x=w*Math.max(0,-Math.cos(t*7.5))*.7;B[9].rotation.x=w*Math.max(0,Math.cos(t*7.5))*.7;
  B[10].rotation.set(w*.3+S(t*2.2)*.1,S(t*1.7)*.12,.1+S(t*1.9)*.12);B[11].rotation.set(w*.3+S(t*2.4)*.1,-S(t*1.8)*.12,-.1-S(t*2.1)*.12)}
 else if(r.pm==='pocong3'){ // terapung
  b.position.y=.1+S(t*1.8)*.05;b.position.z=atk*.3;B[1].rotation.set(w*.16,0,S(t*1.1)*.02);B[2].rotation.set(br*.015+atk*.2,S(t*.7)*.05,0);B[3].rotation.set(-w*.12+S(t*1.2)*.04,w?0:S(t*.5)*.3,0);B[4].rotation.set(-w*.15-atk*1.8,0,.1+br*.05+atk*.3);B[5].rotation.set(-w*.15-atk*1.8,0,-.1-br*.05-atk*.3);
  B[6].rotation.set(w*.25+S(t*1.7)*.05,S(t*1.3)*.14,S(t*1.5)*.06);B[7].rotation.set(w*.25+S(t*1.9)*.05,-S(t*1.4)*.14,-S(t*1.6)*.06);B[6].position.y=-.05+S(t*2.1)*.02;B[7].position.y=-.05+S(t*2.3)*.02;B[8].rotation.set(w*.22+S(t*2)*.04,0,S(t*1.6)*.05)}
 else if(r.pm==='rakun'){const f=t*13,a=w*S(f)*.6;b.position.y=w*Math.abs(Math.cos(f))*.03;B[1].rotation.set(w*S(f*2)*.03+atk*.2,0,0);B[2].rotation.set(w*S(f*2)*.05+S(t*1.6)*.05,w?0:S(t*.7)*.4,S(t*1.1)*.04);B[3].rotation.set(-w*.15+S(t*2)*.05,S(t*(mov?6:2.4))*.35,0);B[4].rotation.x=a;B[5].rotation.x=-a;B[6].rotation.x=-a;B[7].rotation.x=a}}
// ---------- Tetasan (ikut jam sebenar, jadi terus berjalan walaupun game ditutup) ----------
function mulaTetas(e){if(P.tetas.length>=TETAS_MAX){toast('Tempat tetas penuh');return}P.telur.splice(P.telur.indexOf(e),1);P.tetas.push({...e,siap:Date.now()+TETAS});beep(420,.3,'sine',.06,840);save()}
function semakTetas(){if(!P.tetas.length||window.ONL?.w&&!ONL.aktif)return;let jadi=0;for(const e of[...P.tetas])if(Date.now()>=e.siap&&P.pets.length<PET_MAX){P.tetas.splice(P.tetas.indexOf(e),1);const q={id:idPet(),k:e.k,u:unsurRawak(),lv:1,xp:0,s:0,ev:0};P.pets.push(q);jadi=q;quest('hatch',q.k)}
 if(jadi){toast('Telur menetas! '+namaPet(jadi)+' unsur '+UNSUR[jadi.u].n+(jadi.u==='petir'?', yang paling jarang!':' kini milik anda.'));beep(500,.6,'sine',.09,1500);burst(P.x,P.y,UNSUR[jadi.u].c,36);save();petbar();if(open==='pet'&&!$('butir'))petUI()}}
const bakiTetas=e=>{const s=Math.max(0,Math.ceil((e.siap-Date.now())/1000));return s?Math.floor(s/60)+':'+String(s%60).padStart(2,'0'):'Penuh'};
// ---------- Evolve dan kompos ----------
function evolve(q){if(!bolehEvolve(q))return 0;q.ev=(q.ev||0)+1;const p=pets.find(p=>p.d===q)||P;burst(p.x,p.y,UNSUR[q.u].c,50,50);fx.push({ring:1,x:p.x,y:p.y,r:3,c:UNSUR[q.u].c,t:0,l:.9});beep(330,.8,'sine',.1,1400);quest('evolve',q.k);return 1}
function evolveSatu(q){if(evolve(q)){toast(namaPet(q)+' berevolusi menjadi '+STAGE[q.ev]+'!');save();petbar();petUI()}}
function evolveSemua(){let n=0;for(const q of P.pets)while(evolve(q))n++;toast(n?n+' evolusi berjaya!':'Belum ada pet yang layak. Adult perlu tahap '+EVOLVE[0]+', Legendary perlu tahap '+EVOLVE[1]+'.');if(n){save();petbar();petUI()}}
// q pet utama, o pet kedua (akan hilang), akar: guna satu Akar Kayu
const tambahKompos=(q,akar)=>Math.min(BINTANG,Math.round((q.s+(akar?KOMPOS_AKAR:KOMPOS_TAMBAH))*10)/10);
function kompos(q,o,akar){if(!P.pets.includes(q)||!P.pets.includes(o)||q.s>=BINTANG||!bolehKompos(q,o)||P.on.includes(o.id)||akar&&!(P.it.akar>0))return 0;q.s=tambahKompos(q,akar);if(akar)P.it.akar--;P.pets.splice(P.pets.indexOf(o),1);burst(P.x,P.y,UNSUR[q.u].c,40,50);beep(400,.6,'sine',.08,1400);toast(namaPet(q)+' kini ★'+perpuluhan(q.s)+'!');save();petbar();return 1}
// ---------- Simpanan lama ----------
// Pet dan tunggangan asal sudah dibuang. Harganya dipulangkan sebagai emas sekali sahaja; senarai asal disimpan dalam petsLama dan mountsLama.
const MOUNT_LAMA={seladang:250,rusa:1300,kuau:4200,pari:0},PET_LAMA=150,TALI_LAMA=60;
function buangPetAsal(){let e=0;const l=P.pets.filter(q=>!PET[q.k]),m=P.mounts.filter(k=>!MT[k]);if(l.length){P.petsLama=[...(P.petsLama||[]),...l];P.pets=P.pets.filter(q=>PET[q.k]);e+=l.length*PET_LAMA}
 if(m.length){P.mountsLama=[...(P.mountsLama||[]),...m];P.mounts=P.mounts.filter(k=>MT[k]);e+=m.reduce((a,k)=>a+(MOUNT_LAMA[k]||0),0)}if(!MT[P.mount])P.mount=P.mounts[0]||null;
 if(P.it.net){e+=P.it.net*TALI_LAMA;P.it.net=0}P.on=P.on.filter(i=>P.pets.some(q=>q.id===i));if(P.kutip&&!KUTIP[P.kutip])P.kutip='rakun';P.gold+=e;return e}
// ---------- Bingkai pet (ui/pet.webp, 1076 x 1461) ----------
let ptPilih=null,ptH=0,ptT=0;const PTY=[121,335.5,549.5,763];
function petUI(){open='pet';const lama=$('panel').classList.contains('petw')?$('panel').scrollTop:0,{d,di,btn,teks}=tetingkap('petw','pet',1076,1461),pn=$('panel');pn.scrollTop=lama;
 // kad butiran sentiasa di tengah bahagian yang nampak
 const kad=(...a)=>{butir(...a);const b=$('butir'),v=Math.min(pn.clientHeight||1e4,innerHeight);b.style.inset='0 0 auto';b.style.top=Math.max(4,pn.scrollTop+(v-b.offsetHeight)/2)+'px'};
 const tukarNama=q=>{kad('p:'+q.k+':'+stage(q),'Tukar nama pet',UNSUR[q.u].c,['Paling panjang '+NAMA_PET+' aksara. Kosongkan untuk guna nama asal, '+PET[q.k].n+'.'],[['Simpan',simpan]]);const i=document.createElement('input');i.className='nmpet';i.maxLength=NAMA_PET;i.value=namaPet(q);i.setAttribute('aria-label','Nama pet');
  function simpan(){const v=bersihNama(i.value);if(!v||v===PET[q.k].n)delete q.n;else q.n=v;save();petbar();petUI()}
  for(const n of['keydown','keyup'])i.addEventListener(n,e=>{e.stopPropagation();if(n==='keydown'&&e.key==='Enter')simpan();if(e.key==='Escape')$('butir')?.remove()});$('butir').querySelector('.act').before(i);i.focus();i.select()},susun=[...P.pets].sort((a,b)=>P.on.includes(b.id)-P.on.includes(a.id)||(b.ev||0)-(a.ev||0)||b.lv-a.lv),ms=Math.max(1,Math.ceil(susun.length/4));ptH=Math.min(ptH,ms-1);if(!P.pets.some(q=>q.id===ptPilih))ptPilih=susun[0]?.id??null;
 const kini=()=>P.pets.find(q=>q.id===ptPilih),pilih=f=>()=>{const q=kini();q?f(q):toast('Belum ada pet. Tetaskan telur dahulu.')};
 teks(345,18,370,66,'Pet','tjk');
 btn(750,20,68,62,'Bantuan',()=>kad('p:telur:1','Tentang pet','',['Tekan telur di kanan bawah untuk mula menetas ('+TETAS/60e3+' minit). Telur yang sedang ditetas ada di kiri bawah.','Evolve: Adult pada tahap '+EVOLVE[0]+', Legendary pada tahap '+EVOLVE[1]+'.','Kompos dibuat dengan Nenek Kebayan di Kota Pusaka. Perlu dua pet yang sama, kedua-duanya tahap '+KOMPOS_LV+' ke atas.','Unsur kuat di map: '+Object.keys(MAP_UNSUR).map(k=>UNSUR[MAP_UNSUR[k]].n+' di '+Z[k].n).join(', ')+'. Petir kuat di semua map.','Boleh panggil '+hadPet()+' pet serentak, tetapi bukan dua pet yang sama jenis.'],[]));
 btn(834,20,68,62,'Tutup',shut);
 susun.slice(ptH*4,ptH*4+4).forEach((q,j)=>{const y=PTY[j],on=P.on.includes(q.id),n=namaPet(q),pos=Object.keys(UNSUR).indexOf(q.u);
  const u=di(uiEl('div','uns',d),72,y+6,75,111);u.style.backgroundPosition=pos*25+'% 0';uiEl('span','',u,UNSUR[q.u].n);if(bintang(q))teks(72,y+130,75,72,bintang(q),'bin');
  const s=btn(163,y-3,779,199,'Pilih '+n,()=>{ptPilih=q.id;petUI()},'brs'+(q.id===ptPilih?' on':''));s.setAttribute('aria-pressed',q.id===ptPilih);
  const c=di(uiEl('canvas','pic',d),193,y+18,150,156);c.width=150;c.height=156;const e=document.createElement('canvas');e.width=e.height=156;ikonKe(e,'p:'+q.k+':'+stage(q));const lukis=(i=0)=>{if(!c.isConnected)return;c.getContext('2d').clearRect(0,0,150,156);c.getContext('2d').drawImage(e,-3,0);if(i<30&&!ikonC['p:'+q.k+':'+stage(q)])setTimeout(lukis,200,i+1)};lukis();
  const nb=btn(372,y+16,300,52,'Tukar nama '+n,()=>tukarNama(q),'pnm');nb.textContent=n+tandaBintang(q);nb.style.color=UNSUR[q.u].c;
  btn(688,y+13,60,58,'Kompos '+n,()=>kad('p:'+q.k+':'+stage(q),'Kompos '+n,UNSUR[q.u].c,['Jumpa Nenek Kebayan di Kota Pusaka untuk kompos.','Perlu dua '+PET[q.k].n+' tahap '+KOMPOS_LV+' ke atas, unsur '+(q.u==='petir'?'apa-apa':UNSUR[q.u].n+' atau Petir')+'.'],[['Pergi jumpa Nenek Kebayan',()=>{shut();pergiNenek()}]]));
  const sm=btn(762,y+13,117,58,(on?'Simpan ':'Panggil ')+n,()=>{summon(q);petUI()},on?'smp':'');if(on)sm.textContent='Simpan';
  teks(372,y+80,370,34,STAGE[stage(q)-1]+'  ·  Tahap '+q.lv,'pin');teks(372,y+112,400,34,'Kuasa '+Math.round(petPow(q))+(petKuat(q)?'  ▲ kuat di map ini':''),'pin');
  const x=uiEl('i','',teks(372,y+151,330,16,'','pxp'));x.style.width=Math.min(100,q.xp/need(q.lv)*143)+'%';
  if(bolehEvolve(q)){const b=btn(735,y+118,150,52,'Evolve '+n,()=>evolveSatu(q),'evo');b.textContent='Evolve'}else if((q.ev||0)<EVOLVE.length)teks(715,y+124,180,40,'Evolve Lv'+EVOLVE[q.ev||0],'pin kn')});
 btn(957,114,44,52,'Pet sebelum',()=>{ptH=Math.max(0,ptH-1);petUI()});btn(957,900,44,52,'Pet seterusnya',()=>{ptH=Math.min(ms-1,ptH+1);petUI()});
 if(ms>1){const b=di(uiEl('div','tatal',d),966,172+ptH*720/ms,26,720/ms-6);b.title='Muka '+(ptH+1)+' daripada '+ms}
 teks(882,970,94,38,P.on.length+'/'+hadPet(),'bil').title='Pet yang sedang dipanggil';
 // kiri: sedang ditetas; kanan: telur
 const kotak=(x0,j)=>[x0+(j%3)*115.5,1037+(j/3|0)*117,101,98],telur=b=>{const c=uiEl('canvas','',b);c.width=c.height=128;ikonKe(c,'p:telur:1')};
 P.tetas.forEach((e,j)=>{const b=btn(...kotak(138,j),PET[e.k].telur+' sedang ditetas',()=>kad('p:telur:1',PET[e.k].telur,'',[Date.now()<e.siap?'Akan menetas dalam '+bakiTetas(e)+'. Boleh tutup game, masanya tetap berjalan.':'Sudah siap, tetapi tempat pet penuh ('+PET_MAX+'). Kompos atau lepaskan satu pet dahulu.'],[]),'sl tts');telur(b);const s=uiEl('span','n',b,bakiTetas(e));s.dataset.siap=e.siap});
 const mt=Math.max(1,Math.ceil(P.telur.length/6));ptT=Math.min(ptT,mt-1);
 P.telur.slice(ptT*6,ptT*6+6).forEach((e,j)=>{const b=btn(...kotak(612,j),PET[e.k].telur,()=>kad('p:telur:1',PET[e.k].telur,'',['Menetas dalam '+TETAS/60e3+' minit. Unsurnya rawak: Api, Air, Angin, Tanah, atau Petir yang jarang.',P.tetas.length>=TETAS_MAX?'Tempat tetas penuh.':''],[['Tetaskan',()=>{mulaTetas(e);petUI()},P.tetas.length>=TETAS_MAX]]),'sl');telur(b)});
 btn(966,1040,38,46,'Telur sebelum',()=>{ptT=Math.max(0,ptT-1);petUI()});btn(966,1208,38,46,'Telur seterusnya',()=>{ptT=Math.min(mt-1,ptT+1);petUI()});
 btn(486,1040,105,205,'Batch Hatch',belum);
 btn(90,1287,178,74,'Detail',pilih(q=>{const h=80+q.lv*25;kad('p:'+q.k+':'+stage(q),namaPet(q)+tandaBintang(q),UNSUR[q.u].c,[STAGE[stage(q)-1]+', tahap '+q.lv+(q.s?', ★'+perpuluhan(q.s):'')+'. Kuasa '+Math.round(petPow(q))+'.','Unsur '+UNSUR[q.u].n+': kuasa +'+Math.round(UNSUR_KUAT*100-100)+'% di '+(q.u==='petir'?'semua map':Object.keys(MAP_UNSUR).filter(k=>MAP_UNSUR[k]===q.u).map(k=>Z[k].n).join(', '))+'.',(q.ev||0)<EVOLVE.length?'Evolve menjadi '+STAGE[(q.ev||0)+1]+' pada tahap '+EVOLVE[q.ev||0]+'.':'Peringkat tertinggi.','Pet boleh naik sampai 2 tahap di atas tahap anda.','ID: '+q.id],
  [['Makan: '+nombor(h)+' emas',()=>{if(P.gold<h||q.lv>=P.lv+2)return;P.gold-=h;petXp(q,need(q.lv)*.36);petbar();save();petUI()},P.gold<h||q.lv>=P.lv+2],['Tukar nama',()=>tukarNama(q),0,1]])}));
 btn(276,1287,162,74,'Skill',belum);btn(443,1287,170,74,'Loyalty',belum);
 btn(620,1287,164,74,'Lepaskan pet',pilih(q=>kad('p:'+q.k+':'+stage(q),'Lepaskan '+namaPet(q)+'?',UNSUR[q.u].c,[STAGE[stage(q)-1]+', tahap '+q.lv+(q.s?', ★'+perpuluhan(q.s):'')+'. Pet ini akan hilang terus dan tak boleh dikembalikan.'],[['Ya, lepaskan',()=>{P.on=P.on.filter(i=>i!==q.id);P.pets.splice(P.pets.indexOf(q),1);syncPets();save();petUI()}]])));
 btn(792,1287,196,74,'Evolve All',evolveSemua);}
// ---------- Bingkai kompos di Nenek Kebayan (ui/kompos.webp, 1122 x 1402) ----------
let kpA=null,kpB=null,kpAkar=0,kpSusun=0;
function pergiNenek(){const n=Z.kota.npcs.find(n=>n[0]==='nenek');goal={z:'kota',x:n[2]+.5,y:n[3]+1.7,npc:'nenek'};setAuto(0);P.target=null;if(P.mounts.length)P.ride=1;travel()}
function komposUI(baru){open='kompos';if(baru){kpA=kpB=null;kpAkar=P.it.akar>0?1:0}
 const pn=$('panel'),ada=pn.classList.contains('kompos'),lama=ada?pn.scrollTop:0,{d,di,btn,teks}=tetingkap('kompos','kompos',1122,1402);pn.scrollTop=lama;
 const cari=i=>P.pets.find(q=>q.id===i),A=cari(kpA);if(!A)kpA=kpB=null;let B=cari(kpB);if(B&&(!bolehKompos(A,B)||P.on.includes(B.id))){B=null;kpB=null}if(!(P.it.akar>0))kpAkar=0;
 const urut=(a,b)=>(kpSusun?b.lv-a.lv:a.lv-b.lv)||a.s-b.s,calon=P.pets.filter(q=>A?bolehKompos(A,q)&&!P.on.includes(q.id):q.lv>=KOMPOS_LV&&q.s<BINTANG).sort(urut),gambar=(c,q)=>ikonKe(c,'p:'+q.k+':'+stage(q));
 btn(994,118,82,82,'Tutup',shut);
 for(const[x,y,w,h,n]of[[90,262,480,68,'Main Attribute'],[581,262,457,68,'Sub-Attribute'],[96,343,231,56,'Initial'],[339,343,221,56,'Luck'],[572,343,242,56,'Compose Luck'],[825,343,212,56,'1D']])btn(x,y,w,h,n,belum);
 // kiri: pet utama
 if(A){const b=btn(96,440,390,405,'Tukar pet utama',()=>{kpA=kpB=null;komposUI()},'sl utm'),c=uiEl('canvas','',b);c.width=c.height=256;gambar(c,A);teks(110,462,362,44,namaPet(A),'knm').style.color=UNSUR[A.u].c;teks(110,782,362,44,'★'+perpuluhan(A.s)+'  (Lv.'+A.lv+')','knm')}
 else teks(120,560,342,160,'Pilih pet utama di bawah','kpt');
 // kanan: syarat pet kedua
 const L=(y,s,ok)=>{const e=teks(560,y,450,48,s,'ksy');if(ok!==undefined)e.classList.add(ok?'ok':'tk')};
 teks(560,478,450,64,'Syarat pet kedua','kpt');L(558,'Pet: '+(A?PET[A.k].n:'sama dengan pet utama'),B?1:undefined);L(608,'Tahap: '+KOMPOS_LV+' ke atas',B?1:undefined);L(658,'Unsur: '+(A?A.u==='petir'?'apa-apa':UNSUR[A.u].n+(' atau Petir'):'sama, atau Petir'),B?1:undefined);
 L(724,A?'★'+perpuluhan(A.s)+'  →  ★'+perpuluhan(tambahKompos(A,kpAkar)):'');
 const sb=btn(860,808,180,46,'Susun ikut tahap',()=>{kpSusun=kpSusun?0:1;komposUI()},'ksn');sb.setAttribute('aria-pressed',!!kpSusun);uiEl('i','',sb,kpSusun?'✓':'');uiEl('span','',sb,'Lv tinggi');
 // jalur tengah: pet kedua dan bahan ajaib
 teks(98,884,660,74,B?'Guna: '+namaPet(B)+' '+UNSUR[B.u].n+tandaBintang(B)+' (Lv.'+B.lv+')':'Guna: ','kgn');
 const akar=()=>{if(!(P.it.akar>0)){toast('Akar Kayu habis. Beli di kedai Mak Suri atau tewaskan monster.');return}kpAkar=kpAkar?0:1;komposUI()},ab=btn(785,886,72,72,'Guna Akar Kayu',akar,'sl akr'+(kpAkar?' on':'')),ac=uiEl('canvas','',ab);ac.width=ac.height=128;ikonKe(ac,'akar');ab.setAttribute('aria-pressed',!!kpAkar);uiEl('span','n',ab,P.it.akar||0);
 const at=btn(867,900,184,46,'Akar Kayu',akar,'kak'+(kpAkar?' on':''));at.textContent=kpAkar?'Akar Kayu ✓':'Akar Kayu';
 // bawah: senarai pilihan
 const l=di(uiEl('div','klt',d),84,990,960,238);
 for(const q of calon){const b=uiEl('button','kpp'+(q.id===kpB?' on':''),l);b.title=namaPet(q)+' '+UNSUR[q.u].n+' tahap '+q.lv;b.onclick=()=>{const t=l.scrollTop;if(A)kpB=q.id===kpB?null:q.id;else kpA=q.id;komposUI();if(A)pn.querySelector('.klt').scrollTop=t};const c=uiEl('canvas','',b);c.width=c.height=112;gambar(c,q);uiEl('b','',b,namaPet(q)).style.color=UNSUR[q.u].c;uiEl('small','',b,UNSUR[q.u].n+' Lv'+q.lv+tandaBintang(q))}
 if(!calon.length)uiEl('p','',l,A?'Tiada pet kedua yang memenuhi syarat. Pet yang sedang dipanggil perlu disimpan dahulu.':'Pet utama perlu tahap '+KOMPOS_LV+' ke atas dan belum mencapai ★'+BINTANG+'.');
 btn(410,1258,302,80,'Compose',()=>{if(!A||!B){toast(A?'Pilih pet kedua dahulu':'Pilih pet utama dahulu');return}
  butir('p:'+B.k+':'+stage(B),'Kompos sekarang?',UNSUR[A.u].c,[namaPet(B)+' '+UNSUR[B.u].n+' (Lv.'+B.lv+(B.s?', ★'+perpuluhan(B.s):'')+') akan hilang terus.',namaPet(A)+' menjadi ★'+perpuluhan(tambahKompos(A,kpAkar))+(kpAkar?', dan satu Akar Kayu digunakan.':'.')],[['Ya, kompos',()=>{if(kompos(A,B,kpAkar)){kpB=null;if(A.s>=BINTANG)kpA=null}komposUI()}]]);
  const b=$('butir'),v=Math.min(pn.clientHeight||1e4,innerHeight);b.style.inset='0 0 auto';b.style.top=Math.max(4,pn.scrollTop+(v-b.offsetHeight)/2)+'px'})}
// Dipanggil oleh hud(): kemas kini kiraan detik pada bingkai yang sedang dibuka
function petDetik(){semakTetas();if(open==='pet')for(const s of $('panel').querySelectorAll('[data-siap]')){const v=bakiTetas({siap:+s.dataset.siap});if(s.textContent!==v)s.textContent=v}}
// Butang E: panggil pet terkuat yang boleh dipanggil, atau simpan semua
function panggilPet(){if(P.dead)return;if(P.on.length){P.on=P.merge?[P.merge.d.id]:[];syncPets();save();return}
 for(const q of[...P.pets].sort((a,b)=>petPow(b)-petPow(a)))if(P.on.length<hadPet()&&!P.on.some(i=>P.pets.find(p=>p.id===i).k===q.k))P.on.push(q.id);if(!P.on.length){toast('Belum ada pet. Beli telur di kedai Mak Suri.');return}syncPets();save()}
