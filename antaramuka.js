// Antara muka: bar skill, bingkai status, kotak kesan, peta mini, beg dan kedai.
// Susun atur ikut gambar dalam ui/. Kedudukan ditulis dalam piksel gambar asal.
const uiEl=(t,c,o,s)=>{const e=document.createElement(t);if(c)e.className=c;if(s!=null)e.textContent=s;if(o)o.append(e);return e};
const nombor=v=>Math.floor(v).toLocaleString('ms-MY');
// ---------- Ikon ----------
function lukis(k){const c=document.createElement('canvas');c.width=c.height=112;const g=c.getContext('2d'),G='#ffe3a0',D='#8a5a1c';g.scale(2,2);g.translate(28,26);
 if(k==='auto'){L(g,'M-13-3A13 13 0 0 1 11-7M13 3A13 13 0 0 1-11 7',G,4);S(g,'M6-13L15-6 5-2ZM-6 13L-15 6-5 2Z',G)}
 if(k==='beg'){L(g,'M-6-10C-6-19 6-19 6-10',G,3.4);S(g,'M-14-10H14L17 12Q17 16 13 16H-13Q-17 16-17 12Z','#b9762c');S(g,'M-14-10H14L15 1Q0 8-15 1Z',G);S(g,'M-3 0H3V8H-3Z',D)}
 if(k==='baju')S(g,'M-7-15Q0-9 7-15L18-8 13 1 9-2V16H-9V-2L-13 1-18-8Z',G);
 if(k==='naik'){S(g,'M-13-16C-20 4-10 16 0 16 10 16 20 4 13-16L6-16C10 0 6 8 0 8-6 8-10 0-6-16Z',G)}
 if(k==='pet'){E(g,0,7,9,7.5,G);for(const[x,y]of[[-12,-2],[-5,-10],[5,-10],[12,-2]])E(g,x,y,3.8,5,G)}
 if(k==='skill'){S(g,'M-17-13Q-8-16 0-10 8-16 17-13V12Q8 9 0 14-8 9-17 12Z',G);ln(g,0,-9,0,12,D,2);for(const y of[-6,0,6]){ln(g,-12,y,-5,y+1,D,1.6);ln(g,12,y,5,y+1,D,1.6)}}
 if(k==='bunyi'||k==='senyap'){S(g,'M-16-5H-9L0-13V13L-9 5H-16Z',G);k==='bunyi'?L(g,'M5-6Q9 0 5 6M10-11Q17 0 10 11',G,3):L(g,'M6-6L16 6M16-6L6 6','#ff8d7a',3.4)}
 if(k==='grafik'){for(const[x,y]of[[-11,5],[0,-6],[11,2]]){ln(g,x,-14,x,14,D,3.4);E(g,x,y,4.6,4.6,G)}}
 if(k==='pulang'){S(g,'M0-16L18 0H12V15H-12V0H-18Z',G);S(g,'M-4 15V5H4V15Z',D)}
 if(k==='lompat'){S(g,'M0-16L13-2H5V7H-5V-2H-13Z',G);L(g,'M-11 14Q0 9 11 14',G,3)}
 if(k==='sembang'){S(g,'M-17-13H17V7H-3L-11 15V7H-17Z',G);for(const x of[-8,0,8])E(g,x,-3,2.4,2.4,D)}
 if(k==='karakter'){E(g,0,-8,7.5,8,G);S(g,'M-15 16C-15 4-8 2 0 2 8 2 15 4 15 16Z',G)}
 if(k==='misi'){S(g,'M-13-16H9Q14-16 14-11V11H-8V-11Q-8-16-13-16Z',G);S(g,'M-16 11H11V13Q11 17 7 17H-12Q-16 17-16 11Z','#d29a4a');for(const y of[-9,-3,3])ln(g,-4,y,10,y,D,2)}
 if(k==='pasukan'){for(const[x,c]of[[-10,'#d29a4a'],[10,'#d29a4a'],[0,G]]){const y=x?-3:0;E(g,x,y-7,5.4,5.8,c);S(g,`M${x-9} ${y+15}C${x-9} ${y+3} ${x-4} ${y+1} ${x} ${y+1} ${x+4} ${y+1} ${x+9} ${y+3} ${x+9} ${y+15}Z`,c)}}
 if(k==='dagang'){S(g,'M-17-9H5V-15L18-5 5 5V-1H-17Z',G);S(g,'M17 5H-5V-1L-18 9-5 19V13H17Z','#d29a4a')}
 if(k==='kedai'){S(g,'M-14-2H14V16H-14Z','#b9762c');S(g,'M-14-16H14L18-3Q14 3 9-2 4 3 0-2-4 3-9-2-14 3-18-3Z',G);S(g,'M-4 4H5V16H-4Z',D)}
 if(k==='peta'){S(g,'M-17-11L-6-15 6-11 17-15V11L6 15-6 11-17 15Z',G);ln(g,-6,-14,-6,11,D,2);ln(g,6,-11,6,14,D,2);E(g,0,-1,3.4,3.4,'#a5303a')}
 if(k==='lain')for(const x of[-10,0,10])for(const y of[-10,0,10])E(g,x,y,3.7,3.7,G);
 if(k==='cari'){L(g,'M4 4L15 15',G,5);E(g,-4,-4,12,12,G);E(g,-4,-4,7.5,7.5,D)}
 if(k==='kompos'){S(g,'M-14-2H14L10 16H-10Z','#b9762c');S(g,'M-17-5H17V1H-17Z',G);S(g,'M0-5C-14-6-12-18-3-17 0-16 0-10 0-5 0-12 6-19 14-16 14-7 7-5 0-5Z','#8fd06a')}
 if(k==='tukar'){E(g,-5,-7,6.4,6.8,G);S(g,'M-18 15C-18 5-11 2-5 2 1 2 6 5 7 15Z',G);S(g,'M7-9L17-1 7 7V2H1V-4H7Z','#d29a4a')}
 if(k==='tetapan'){for(let i=0;i<8;i++){g.save();g.rotate(i*Math.PI/4);S(g,'M-3.6-18H3.6L5-10H-5Z',G);g.restore()}E(g,0,0,12.5,12.5,G);E(g,0,0,5,5,D)}
 if(k==='restu'){for(let i=0;i<8;i++){g.save();g.rotate(i*Math.PI/4);S(g,'M0-20C5-12 4-8 0-6-4-8-5-12 0-20Z',i%2?'#ffb84a':'#fff2b8');g.restore()}E(g,0,0,7,7,'#fff8dc');E(g,0,0,4,4,'#ffcf5a')}
 if(k==='azimat'){L(g,'M-13-16Q0 6 13-16',G,2.4);S(g,'M0-4L10 6 0 19-10 6Z','#4fc8d8');S(g,'M0-4L10 6H-10Z','#b8f4fa')}
 if(k==='zirah'){S(g,'M-8-15Q0-9 8-15L18-9 15 2 10 0 9 16Q0 20-9 16L-10 0-15 2-18-9Z','#9fb2bd');S(g,'M-6-4Q0-1 6-4L5 8Q0 11-5 8Z','#e4edf2');L(g,'M-9 12Q0 16 9 12','#f0c060',3)}
 if(k==='akar'){for(const[p,w]of[['M-2-18Q4-8 0 2',9],['M0 0Q-4 10-16 14',6],['M0 0Q3 10 1 19',6],['M1 1Q9 7 17 9',5],['M-7 9Q-10 14-9 19',3],['M10 6Q15 0 19-2',3]])L(g,p,'#5a3214',w+2.5);for(const[p,w]of[['M-2-18Q4-8 0 2',8],['M0 0Q-4 10-16 14',5],['M0 0Q3 10 1 19',5],['M1 1Q9 7 17 9',4],['M-7 9Q-10 14-9 19',2],['M10 6Q15 0 19-2',2]])L(g,p,'#b9793c',w);L(g,'M-3-15Q1-8-1 0','#efc286',2);S(g,'M1-13Q10-22 15-14 9-7 1-13Z','#7fd86a')}
 if(k==='misteri'){S(g,'M-15-4H15V15H-15Z','#a5404e');S(g,'M-17-10H17V-3H-17Z','#d4606c');S(g,'M-3-10H3V15H-3Z',G);L(g,'M0-10C-12-22-14-8 0-10 14-8 12-22 0-10',G,3)}
 return c}
const ikonC={};
function salin(c,src){const g=c.getContext('2d');g.clearRect(0,0,c.width,c.height);g.drawImage(src,0,0,c.width,c.height)}
// Lukis model 3D (senjata, tunggangan) sekali, simpan, dan ulang jika teksturnya belum sampai
function ikon3d(c,key,bina){if(ikonC[key]){salin(c,ikonC[key]);return}const q=document.createElement('canvas');q.width=q.height=160;let n=0;
 const cuba=()=>{const{r,o,tex}=bina(),ok=!tex||tex.image?.complete!==false&&tex.image;q.getContext('2d').clearRect(0,0,160,160);portrait(q,r,o);salin(c,q);if(ok)ikonC[key]=q;else if(n++<40)setTimeout(cuba,150)};cuba()}
function ikonSenjata(c,k){ikon3d(c,'w'+k,()=>{const m=wpnMesh(k)||R('ikon-'+k,()=>({w:['',0,0,0,WEAP[k]()]})).o,a=new T3.Group(),b=new T3.Group();m.rotation.set(0,k==='kipas'||k==='kapak'?0:.5,0);b.add(m);b.updateMatrixWorld(true);const x=new T3.Box3().setFromObject(b),s=x.getSize(new T3.Vector3()),t=x.getCenter(new T3.Vector3());m.position.sub(t);b.rotation.z=-Math.PI/4;a.add(b);return{r:{o:a},o:{y:0,d:Math.max(s.y,s.x)*2.25,yaw:0},tex:m.material?.map}})}
// kunci ikon: 'i4' ikon skill/alat, 'w:besi' senjata, 'm:rusa' tunggangan, selain itu lukis()
function ikonKe(c,k){if(k[0]==='w'&&k[1]===':')ikonSenjata(c,k.slice(2));else if(k[0]==='m'&&k[1]===':')ikon3d(c,k,()=>{const an=animal(k.slice(2),1);aAnimal(an,.4,0);return{r:an,o:{y:.8,d:6.6,yaw:1},tex:an.tiger&&tigerG.m.map}});else if(/^i\d+$/.test(k)){const q=document.createElement('canvas');q.width=q.height=112;icon(q.getContext('2d'),+k.slice(1),1);salin(c,q)}else if(k.startsWith('p:')){const[,id,st]=k.split(':');ikon3d(c,k,()=>{const an=animal(id,+st);aAnimal(an,1,0);return{r:an,o:PMODEL[an.pm]?.ik,tex:an.tex}})}else if(k.startsWith('b:')){const id=k.slice(2);ikon3d(c,k+P.cls+P.sex,()=>{const h=human(rupa(id,0));aHuman(h,.4,{});const t=h.hero?.mesh?.material?.map;return{r:h,o:{y:1.02,d:3.9,yaw:.35},tex:t}})}else salin(c,ikonC[k]||=lukis(k))}
// Rupa watak pemain dengan baju tertentu
const rupa=(id,senjata)=>({...CLS[P.cls].look,...BAJU[id][4],hero:1,bare:id==='asal'?1:0,sex:P.sex||'l',w:senjata&&P.eq.senjata?wp().k:0});
const kunciItem=i=>i.slot==='senjata'?'w:'+WP[P.cls][i.w||0][1]:i.slot==='baju'?'zirah':'azimat';
// ---------- Bar skill ----------
// BLT: pusat bulatan dalam ui/skill-fon.webp (telefon, lebar 2172). Bar PC (ui/skill.webp, lebar 4338) ialah gambar sama dengan LEBAR piksel tambahan antara setiap bulatan dan TEPI piksel di kiri dan kanan.
const BLT=[218,331,446,564,679,798,1351,1466,1582,1697,1811,1928],PTK=[1881,1968,2054,2140,2226,2312,2399,2485],LEBAR=47,TEPI=848;
// Telefon: butang serang besar di sudut, skill F1-F4 pada lengkung dalam, yang lain pada lengkung luar. [jarak dari kanan, jarak dari bawah, saiz]
const BUSUR=(()=>{const A=58,o=[],t=(r,a,s)=>[A+r*Math.cos(a*Math.PI/180),A+r*Math.sin(a*Math.PI/180),s];for(let i=0;i<4;i++)o[i]=t(92,-4+i*31.3,46);[9,6,4,8,5].forEach((b,i)=>o[b]=t(144,8+i*20.5,38));o[7]=[A,A,80];return o})();
function letak(e,j){const s=j>11;e.style.setProperty('--x',(s?PTK[(j-12)%8]:BLT[j]+TEPI+LEBAR*(j<6?j:j-1))/43.38+'%');if(!s)e.style.setProperty('--xf',BLT[j]/21.72+'%');e.style.setProperty('--y',(s?(j>19?42:130):221)/3.48+'%');e.classList.toggle('sg',s);e.style.order=j}
// Petak: baris atas F1-F4, F, R, T, X; baris bawah Q, E. Bulatan ialah butang menu.
const TEMPAT=[20,21,22,23,12,13,25,24,26,27];
// Auto, Lompat dan Pulang duduk dalam petak baris bawah (PC) atau lengkung paling luar (telefon). skillbar() mengosongkan #slots, jadi ia dipasang semula di situ.
const PANTAS=[['bAuto',14,'auto','Auto','Z',18],['bJump',15,'lompat','Lompat','',36],['bHome',16,'pulang','Pulang','H',54]].map(([id,j,k,l,kk,a])=>{const e=$(id),c=uiEl('canvas','',e),A=58,q=a*Math.PI/180;c.width=c.height=112;salin(c,lukis(k));uiEl('span','k',e,kk);uiEl('span','l',e,l);letak(e,j);e.classList.add('pantas');for(const[n,v]of[['--r',A+188*Math.cos(q)],['--b',A+188*Math.sin(q)],['--s',36]])e.style.setProperty(n,v.toFixed(1)+'px');return e});
$('bChat').onclick=()=>toast('Sembang perlu log masuk akaun');window.tukarWatak=()=>{save();location.reload()};
const BULAT=[['bMisi','misi','Misi'],['bPasukan','pasukan','Pasukan'],['bDagang','dagang','Dagang'],['bKedai','kedai','Kedai'],['bPeta','peta','Peta'],['bChat','sembang','Sembang'],['bWear','karakter','Karakter'],['bBag','beg','Beg'],['bPet','pet','Pet'],['bSkill','skill','Skill'],['bMount','naik','Haiwan'],['bLain','lain','Lain-lain']],LAIN=[['bCari','cari','Cari jalan'],['bKompos','kompos','Kompos'],['bSnd','bunyi','Bunyi'],['bGfx','grafik','Grafik'],['bAkaun','tetapan','Tetapan'],['bTukar','tukar','Tukar watak']];
for(const S of[BULAT,LAIN])S.forEach(([id,k,l],j)=>{const e=$(id),c=uiEl('canvas','',e);c.width=c.height=112;salin(c,lukis(k));uiEl('span','l',e,e.dataset.l||l);if(S===BULAT)letak(e,j)});
{const buka=(id,k)=>$(id).onclick=()=>open===k?shut():panel(k);buka('bMisi','misi');buka('bKedai','suri');buka('bPeta','dunia');buka('bAkaun','tetapan');buka('bCari','cari');buka('bKompos','kompos');
 $('bPasukan').onclick=()=>toast('Pasukan belum dibuka');$('bDagang').onclick=()=>toast('Dagang antara pemain belum dibuka');$('bTukar').onclick=()=>tukarWatak();
 $('bLain').onclick=()=>{const h=$('lain').hidden;shut();$('lain').hidden=!h}}
// Kuasa tempur: serangan, pertahanan dan darah tanpa kesan sementara, campur pet yang sedang keluar
function kuasaTempur(){const b=P.buff,r=P.ride;P.buff=null;P.ride=0;const s=stats();P.buff=b;P.ride=r;return Math.round(s.atk*5+s.def*4+s.hp*.5+pets.reduce((a,p)=>a+(P.merge?.d===p.d?0:petPow(p.d)*3),0))}
setInterval(()=>{if(playing)$('bp').textContent=nombor(kuasaTempur())},700);
// ---------- Misi: semua tugasan, yang sedang berjalan di atas ----------
function misiUI(){open='misi';const p=$('panel');p.className='misi';p.hidden=false;p.textContent='';const h=uiEl('header','',p);uiEl('h2','',h,'Misi');const x=uiEl('button','q',h,'Tutup');x.onclick=shut;
 const q=QUEST[P.q];if(q){const siap=P.qn>=q[4],k=uiEl('div','kini',p);uiEl('b','',k,q[0]);uiEl('p','',k,siap?'Sudah selesai. Ambil ganjaran daripada Ketua Kampung.':q[1]);const b=uiEl('div','bar',k);uiEl('i','',b).style.width=Math.min(100,P.qn/q[4]*100)+'%';uiEl('span','',b,Math.min(P.qn,q[4])+' / '+q[4]);uiEl('small','',k,'Ganjaran: '+nombor(q[5])+' exp, '+nombor(q[6])+' emas, 3 ubat');const g=uiEl('button','',k,siap?'Jumpa Ketua Kampung':'Pergi sekarang');g.onclick=()=>{shut();questGo()}}else uiEl('p','',p,'Semua misi sudah selesai. Jumpa Ketua Kampung untuk menaikkan cabaran dunia.');
 const s=uiEl('div','snr',p);QUEST.forEach((m,i)=>{const r=uiEl('div',i<P.q?'siap':i===P.q?'kini2':'kunci',s);uiEl('span','',r,(i+1)+'. '+m[0]);uiEl('small','',r,i<P.q?'Selesai':i===P.q?'Sedang dibuat':'Belum dibuka')})}
$('bWear').onclick=()=>open==='baju'?shut():panel('baju');$('bMount').onclick=()=>panel('naik');
$('bSnd').onclick=()=>{muted=!muted;const e=$('bSnd');salin(e.children[0],lukis(muted?'senyap':'bunyi'));e.children[1].textContent=muted?'Senyap':'Bunyi'};
function skillbar(){const b=$('slots');b.innerHTML='';BTN.length=0;const names=[...CLS[P.cls].sk.map(s=>s[0]),'Ubat','Panggil atau simpan pet','Gabung','Serang','Tunggang','Tukar senjata'],key=['F1','F2','F3','F4','Q','E','R','F','T','X'],f=[0,1,2,3].map(i=>()=>{if(choose(i))skill(i)}).concat(potion,panggilPet,merge,strike,ride,swap);
 names.forEach((n,i)=>{const e=uiEl('button','',b);e.title=n+' ('+key[i]+')';e.setAttribute('aria-label',n);const c=uiEl('canvas','',e);c.width=c.height=112;const w=uiEl('span','cdw',e),cd=uiEl('span','cd',w);uiEl('span','k',e,key[i]);const t=uiEl('span','n',e);e.onclick=()=>{f[i]();e.blur()};letak(e,TEMPAT[i]);BUSUR[i].forEach((v,n)=>e.style.setProperty(['--r','--b','--s'][n],v.toFixed(1)+'px'));icon(c.getContext('2d'),i);BTN.push({e,cd,t,f:f[i]})});b.append(...PANTAS);choose(Math.min(sel,[3,2,1,0].find(i=>P.lv>=CLS[P.cls].sk[i][1])))}
// ---------- Kotak kesan di bawah bingkai: satu kotak bagi setiap kesan yang sedang ada ----------
function kesan(){const r=[];
 if(P.buff)r.push(['gagah','i'+Math.max(0,CLS[P.cls].sk.findIndex(s=>s[4]==='buff')),Math.ceil(P.buffT)+'s','Gagah: kuasa skill sedang aktif']);
 if(P.merge)r.push(['gabung','i6','','Gabung dengan '+namaPet(P.merge.d)+', kekal sampai anda pisah']);
 if(P.it.restu>0)r.push(['restu','restu','×'+P.it.restu,'Restu: boleh hidup semula di tempat gugur']);
 return r}
function lukisKesan(){const b=$('status'),r=kesan(),k=r.map(v=>v[0]+v[1]).join();if(b.dataset.k!==k){b.dataset.k=k;b.textContent='';for(const v of r){const e=uiEl('button','',b);e.title=v[3];e.setAttribute('aria-label',v[3]);const c=uiEl('canvas','',e);c.width=c.height=96;ikonKe(c,v[1]);uiEl('span','',e);e.onclick=()=>toast(v[3])}}r.forEach((v,i)=>{const s=b.children[i].lastChild;if(s.textContent!==v[2])s.textContent=v[2]})}
// ---------- Pet di atas skrin: Panggil, Simpan dan Gabung ----------
let petH=0;
function petbar(){const b=$('pets'),kad=innerWidth>760&&innerHeight>520?160:113,atas=innerWidth>760,had=atas?$('map').offsetLeft-$('me').offsetWidth-34:innerWidth-$('quest').offsetWidth-6,muat=Math.max(1,Math.min(5,Math.floor(had/kad))),ms=Math.max(1,Math.ceil(P.pets.length/muat));petH=Math.min(petH,ms-1);
 const isi=P.pets.slice(petH*muat,petH*muat+muat),kunci=[petH,muat,...isi.map(q=>[q.id,q.n,q.lv,q.s,stage(q),Math.round(q.xp/need(q.lv)*143),P.on.includes(q.id),P.merge?.d===q])].join();if(b.dataset.k===kunci)return;b.dataset.k=kunci;b.textContent='';
 for(const q of isi){const on=P.on.includes(q.id),gb=P.merge?.d===q,n=namaPet(q),e=uiEl('div','pt'+(on?' on':'')+(gb?' gb':''),b),f=uiEl('button','pg',e);f.title='Urus '+n;f.setAttribute('aria-label','Urus '+n);f.onclick=()=>panel('pet');const c=uiEl('canvas','',f);c.width=c.height=112;ikonKe(c,'p:'+q.k+':'+stage(q));uiEl('span','lp',e,q.lv);
  const t=uiEl('div','nm',e);uiEl('b','',t,n+tandaBintang(q)).style.color=UNSUR[q.u].c;const x=uiEl('i','',uiEl('div','xp',t));x.style.width=Math.min(100,q.xp/need(q.lv)*143)+'%';t.title='EXP pet';
  const a=uiEl('div','ak',e),bt=(s,f,c)=>{const k=uiEl('button',c,a,s);k.title=s+' '+n;k.onclick=()=>{f();k.blur()}};bt(on?'Simpan':'Summon',()=>summon(q),on?'sp':'');if(on)bt(gb?'Pisah':'Gabung',()=>merge(q),'gbg')}
 if(ms>1){const h=uiEl('div','hl',b),k=(s,d,l)=>{const e=uiEl('button','',h,s);e.setAttribute('aria-label',l);e.onclick=()=>{petH=(petH+d+ms)%ms;petbar()}};k('▲',-1,'Pet sebelum');uiEl('span','',h,petH+1);k('▼',1,'Pet seterusnya')}}
// Tarikh dan masa sebenar pada papan atas peta mini
function masa(){const d=new Date(),q=v=>String(v).padStart(2,'0'),s=d.getDate()+'-'+(d.getMonth()+1)+', '+q(d.getHours())+':'+q(d.getMinutes());if($('masa').textContent!==s)$('masa').textContent=s}
// ---------- Tombol gerak (skrin sentuh) ----------
// Sentuh dan seret di bahagian kiri skrin: tombol pudar muncul di bawah jari, dan hilang bila dilepaskan. Ketik tanpa seret masih dikira ketikan biasa pada dunia.
(()=>{const T=$('tombol'),R=46;let id=null,x0=0,y0=0,ev=null,ulang=0,ketik=0;
 const tamat=()=>{id=null;joy.on=joy.x=joy.y=0;T.className='';T.firstChild.style.transform=''};
 addEventListener('pointerdown',e=>{if(ulang||!playing||P.dead||e.pointerType!=='touch')return;
  if(id!==null){const b=e.target.closest?.('#slots button,#bar button');if(b){ketik=performance.now();e.preventDefault();b.click()}return}
  if(e.target.id!=='view'||jumpNext||e.clientX>innerWidth*.42||e.clientY<innerHeight*.32)return;e.stopPropagation();e.preventDefault();id=e.pointerId;ev=e;x0=Math.max(R+8,e.clientX);y0=Math.min(innerHeight-R-8,e.clientY);T.style.left=x0+'px';T.style.top=y0+'px';T.className='guna'},true);
 addEventListener('pointermove',e=>{if(e.pointerId!==id)return;e.stopPropagation();if(P.dead)return tamat();const dx=e.clientX-x0,dy=e.clientY-y0,l=Math.hypot(dx,dy);if(!joy.on){if(Math.hypot(e.clientX-ev.clientX,e.clientY-ev.clientY)<9)return;joy.on=1;shut();setAuto(0)}const k=Math.min(1,R/(l||1));T.firstChild.style.transform=`translate(${dx*k}px,${dy*k}px)`;joy.x=l<8?0:dx/l;joy.y=l<8?0:dy/l},true);
 for(const n of['pointerup','pointercancel'])addEventListener(n,e=>{if(e.pointerId!==id)return;e.stopPropagation();const ketikan=!joy.on&&n==='pointerup',a=ev;tamat();if(ketikan){ulang=1;const o={pointerId:a.pointerId,pointerType:'touch',clientX:a.clientX,clientY:a.clientY,bubbles:true};$('view').dispatchEvent(new PointerEvent('pointerdown',o));$('view').dispatchEvent(new PointerEvent('pointerup',o));ulang=0}},true);
 // jari kedua: butang sudah ditekan di atas, jadi klik asli (kalau pelayar menghantarnya) diabaikan
 addEventListener('click',e=>{if(e.isTrusted&&performance.now()-ketik<500){e.stopPropagation();e.preventDefault()}},true);addEventListener('blur',tamat)})();
// ---------- Tetapan ----------
function tetapanUI(){open='tetapan';const p=$('panel');p.className='';p.hidden=false;p.textContent='';const h=uiEl('header','',p);uiEl('h2','',h,'Tetapan');const x=uiEl('button','q',h,'Tutup');x.onclick=shut;
 const baris=(n,k,t,f)=>{const r=uiEl('div','row',p),d=uiEl('div','',r);uiEl('b','',d,n);uiEl('small','',d,k);const b=uiEl('button','',r,t);b.onclick=f};
 baris('Bahasa / Language',BHS.kod==='ms'?'Tekan untuk tukar ke English':'Tap to switch to Bahasa Melayu',BHS.kod==='ms'?'Bahasa Melayu':'English',()=>{BHS.set(BHS.kod==='ms'?'en':'ms');tetapanUI()});
 baris('Bunyi','Kesan bunyi dalam game',muted?'Mati':'Hidup',()=>{$('bSnd').click();tetapanUI()});
 baris('Kualiti grafik','Pilih Rendah kalau game terasa berat',$('bGfx').dataset.l==='Grafik'?'Auto':$('bGfx').dataset.l||'Auto',()=>{$('bGfx').click();tetapanUI()});
 baris('Jimat bateri','Hidup: 30 bingkai sesaat, telefon lebih sejuk. Mati: lebih lancar tetapi lebih panas',JIMAT?'Hidup':'Mati',()=>{setJimat(!JIMAT);tetapanUI()});
 baris('Akaun','Simpan permainan, kemudian kembali ke skrin pilih watak','Tukar watak',()=>tukarWatak());
 const v=uiEl('small','versi',p,'Versi '+versiTeks(VERSI.kini)+(VERSI.baru?' (ada versi baru: '+versiTeks(VERSI.baru)+')':''));semakVersi().then(()=>{if(v.isConnected)v.textContent='Versi '+versiTeks(VERSI.kini)+(VERSI.baru?' (ada versi baru: '+versiTeks(VERSI.baru)+')':VERSI.web?' (terkini)':' (tak dapat semak versi baru)')})}
// ---------- Versi: app hanya mengambil versi baru semasa dibuka, jadi beritahu pemain yang sedang main bila ada yang baru ----------
const VERSI={kini:+document.querySelector('meta[name=versi]').content||0,baru:0,web:0,url:'https://astal90.github.io/semangat-rimba/version.json',tutup:0},versiTeks=v=>v?String(v).replace(/^(\d{4})(\d\d)(\d\d)(\d\d)(\d\d)$/,'$1.$2.$3.$4$5'):'?';
const bacaVersi=u=>fetch(u,{cache:'no-store'}).then(r=>r.ok?r.json():0).then(j=>j&&j.v||0).catch(()=>0);
async function semakVersi(){const v=await bacaVersi(VERSI.url+'?t='+Date.now());VERSI.web=v;if(VERSI.kini&&v>VERSI.kini){VERSI.baru=v;versiUI()}}
function versiUI(){if(!playing||$('versiBaru')||VERSI.tutup===VERSI.baru)return;const e=uiEl('div','',document.body);e.id='versiBaru';e.setAttribute('role','status');
 const t=uiEl('span','',e,'Versi baharu game sudah ada.'),b=uiEl('button','',e,'Kemas kini');b.onclick=async()=>{b.disabled=true;if(!await mulaKemas()){t.textContent='Tutup dan buka semula game untuk dapatkan versi baharu.';b.remove()}};
 const x=uiEl('button','q',e,'Nanti');x.onclick=()=>{VERSI.tutup=VERSI.baru;e.remove()}}
// Buka alat kemas kini app, atau di pelayar ambil semula fail yang dipakai (yang tak berubah dijawab 304) kemudian muat semula. false = app lama yang perlu ditutup dan dibuka semula.
const LAYAR=/^https?:$/.test(location.protocol)&&location.hostname!=='appassets.androidplatform.net';
async function mulaKemas(){if(playing)save();if(!LAYAR){try{return(await fetch('_kemas/mula')).ok}catch(e){return false}}
 MUATAN.mula('Memuat turun kemas kini');const L=[...new Set([location.pathname,...performance.getEntriesByType('resource').filter(r=>r.name.startsWith(location.origin)).map(r=>r.name)])];let i=0,g=0;
 await Promise.all([0,1,2,3].map(async()=>{while(L.length){const u=L.pop();try{const r=await fetch(u,{cache:'no-cache'});if(!r.ok&&r.status!==404)throw 0;await r.arrayBuffer()}catch(e){g++}MUATAN.maju(++i/(i+L.length))}}));
 if(g){await new Promise(ok=>MUATAN.gagal('Tiada sambungan internet. Kemas kini perlu selesai sebelum anda boleh main.','Cuba Semula',ok));return mulaKemas()}
 location.reload();return true}
// Semasa dibuka: pelayar yang memegang salinan lama dikemas kini sendiri sekali; app sudah dikemas kini oleh pembungkusnya.
VERSI.sedia=Promise.race([semakVersi(),new Promise(r=>setTimeout(r,6000))]).then(()=>{if(!VERSI.baru||!LAYAR)return;try{if(sessionStorage.getItem('rimba-kemas')===String(VERSI.baru))return;sessionStorage.setItem('rimba-kemas',VERSI.baru)}catch(e){return}return mulaKemas().then(()=>new Promise(()=>{}))});
setInterval(semakVersi,120000);document.addEventListener('visibilitychange',()=>{if(!document.hidden)semakVersi()});
// ---------- Cari jalan: senarai tempat dalam peta semasa ----------
function cariUI(){open='cari';const p=$('panel');p.className='cari';p.hidden=false;p.textContent='';const h=uiEl('header','',p);uiEl('h2','',h,'Cari jalan');const x=uiEl('button','q',h,'Tutup');x.onclick=shut;uiEl('small','map',p,W.d.n);uiEl('button','dn',p,'Peta Dunia').onclick=()=>panel('dunia');
 const L=tempatPeta();for(const[k,t]of[['npc','Orang'],['raksasa','Kawasan raksasa'],['pintu','Pintu ke peta lain']]){const q=L.filter(a=>a.k===k);if(!q.length)continue;uiEl('h3','',p,t);const g=uiEl('div','snr',p);for(const a of q){const b=uiEl('button','q '+k,g);uiEl('span','',b,a.n);if(a.lv>1||k==='raksasa')uiEl('small','',b,'Lv'+a.lv);b.onclick=()=>{shut();pergi(a);toast('Berjalan ke '+a.n)}}}}
// ---------- Peta Dunia: tekan nama kawasan untuk pergi. Di gerbang teleport terus sampai, di tempat lain watak berjalan ikut pintu. ----------
// [zon, nama, x, y] pada gambar map/dunia.webp (1448x1086); zon kosong = belum dibuka
const DUNIA=[['kota','Kota Pusaka',415,590],['rimba','Rimba Berkabus',328,283],['gurun','Gurun Bara',1190,700],['paya','Paya Gelap',658,728],['ais','Tanah Ais',1168,215],['api','Gunung Api',1320,395],['','Pulau Bayu',912,912],['','Tasik Hati',938,390],['','Tanah Hilang',1155,547],['','Istana Awan',745,228],['','Bandar Pasar',738,528]];
function duniaUI(){const p=$('panel'),tp=!!P.gerbang;open='dunia';p.hidden=false;p.className='dunia';p.textContent='';const d=uiEl('div','pt',p),nota=uiEl('div','nota',p,tp?'Gerbang teleport: tekan kawasan untuk terus ke sana.':'Tekan kawasan untuk berjalan ke sana.'),x=uiEl('button','q x',p,'Tutup');x.onclick=shut;
 for(const[id,n,a,b]of DUNIA){const e=uiEl('button',id===z?'sini':'',d);e.style.left=a/14.48+'%';e.style.top=b/10.86+'%';e.setAttribute('aria-label',n);if(id===z)uiEl('span','',e,'Anda di sini');else if(id&&P.lv<Z[id].lv)uiEl('span','kunci',e,'Lv'+Z[id].lv);
  e.onclick=()=>{if(!id){nota.textContent=n+' belum dibuka.';return}if(id===z){nota.textContent='Anda sudah berada di '+n+'.';return}if(P.dead)return;if(P.lv<Z[id].lv){nota.textContent=n+' perlu tahap '+Z[id].lv+'.';return}shut();if(tp){goal=null;P.ride=0;enter(id,...Z[id].mula)}else{setAuto(0);P.target=null;goal={z:id,x:Z[id].mula[0]+.5,y:Z[id].mula[1]+.5};travel();if(goal)toast('Berjalan ke '+n)}}}}
$('mini').onclick=()=>{if(playing)open==='dunia'?shut():panel('dunia')};$('mini').title='Buka Peta Dunia';
// ---------- Peta mini bulat, berpusat pada pemain ----------
let petaZ=2.4;const petaK=()=>240/(N*TW),petaS=()=>petaZ*N/(N>400?110:46);
$('zin').onclick=()=>{petaZ=Math.min(5,petaZ*1.35);if(P)hud()};$('zout').onclick=()=>{petaZ=Math.max(1.1,petaZ/1.35);if(P)hud()};
function petaXY(x,y){const f=(x,y)=>{const[a,b]=iso(x,y);return[(a+W.OX)*petaK(),12+b*petaK()]},[a,b]=f(x,y),[c,d]=f(P.x,P.y);return[(a-c)*petaS()+120,(b-d)*petaS()+120]}
function petaTitik(x,y,c,r){const[a,b]=petaXY(x,y);if(Math.hypot(a-120,b-120)<124)E($('mini').getContext('2d'),a,b,r,r,c)}
function peta(){const g=$('mini').getContext('2d'),[a,b]=iso(P.x,P.y);g.clearRect(0,0,240,240);const k=petaK(),s=petaS();g.drawImage(W.mi,120-(a+W.OX)*k*s,120-(12+b*k)*s,240*s,144*s);
 for(const p of W.d.ports)petaTitik(p[0],p[1],'#7af0dc',8);for(const q of W.d.npcs)petaTitik(q[2],q[3],'#ffd45e',6.5);for(const q of mobs)petaTitik(q.x,q.y,'#ff6a5a',q.k==='raja'?10:5);petaTitik(P.x,P.y,'#1a1018',9);petaTitik(P.x,P.y,'#fff',6.5)}
// ---------- Kemas kini bingkai ----------
function hud(){const s=stats(),w=(i,v)=>$(i).style.width=Math.max(0,Math.min(100,v*100))+'%',x=P.xp/need(P.lv);$('mname').textContent=CLS[P.cls].n;$('lvn').textContent=P.lv;w('hp',P.hp/s.hp);w('mp',P.mp/s.mp);w('xp',x);$('xpt').textContent='EXP '+(x*100).toFixed(1)+'%';$('hpt').textContent=Math.ceil(P.hp)+' / '+Math.round(s.hp);$('mpt').textContent=Math.floor(P.mp)+' / '+Math.round(s.mp);
 BTN.forEach(({e,cd,t},i)=>{let q=0,n='';if(i<4){const k=CLS[P.cls].sk[i];q=P.lv<k[1]?1:P.cds[i]/k[3];n=P.lv<k[1]?'Lv'+k[1]:P.cds[i]>0?Math.ceil(P.cds[i]):'★'+P.sk[i].lv}else if(i===4){q=P.pcd/4;n=P.it.pot}else if(i===5){n=P.on.length+'/'+hadPet();e.classList.toggle('sel',P.on.length>0)}else if(i===8)e.classList.toggle('sel',!!P.ride);else if(i===6){q=P.mcd/3;n='';e.classList.toggle('sel',!!P.merge)}cd.style.height=q*100+'%';t.textContent=n});
 const m=P.target;$('foe').textContent=m?m.n+' '+Math.max(0,m.hp)+' / '+m.max:'';petDetik();lukisKesan();petbar();masa();peta()}
// ---------- Tetingkap bergambar (beg dan kedai) ----------
const belum=()=>toast('Bahagian ini belum dibuka');
function tetingkap(cls,img,W0,H0){const p=$('panel');p.hidden=false;p.className='win '+cls;p.textContent='';const d=uiEl('div','dlm',p);d.style.backgroundImage='url(ui/'+img+'.webp)';
 const di=(e,x,y,w,h)=>{e.style.cssText+=`;left:${x/W0*100}%;top:${y/H0*100}%;width:${w/W0*100}%;height:${h/H0*100}%`;return e};
 return{d,di,btn:(x,y,w,h,label,f,c='')=>{const b=di(uiEl('button',c,d),x,y,w,h);b.title=label;b.setAttribute('aria-label',label);b.onclick=f;return b},teks:(x,y,w,h,s,c)=>di(uiEl('div',c,d,s),x,y,w,h)}}
// Kad butiran: ikon, nama, keterangan dan butang tindakan
function butir(ikon,nama,warna,baris,aksi){$('butir')?.remove();const t0=performance.now(),b=uiEl('div','',$('panel').firstChild);b.id='butir';b.setAttribute('role','dialog');const h=uiEl('div','hd',b),c=uiEl('canvas','',h);c.width=c.height=128;ikonKe(c,ikon);const q=uiEl('div','',h),n=uiEl('b','',q,nama);n.style.color=warna||'var(--gold)';for(const s of baris)if(s)uiEl('small','',q,s);
 const a=uiEl('div','act',b);for(const[s,f,off,lain]of aksi){const e=uiEl('button',lain?'q':'',a,s);e.disabled=!!off;e.onclick=()=>{if(performance.now()-t0>250)f()}}const x=uiEl('button','q',a,'Tutup');x.onclick=()=>b.remove()}
const BENDA=[['akar','akar','Akar Kayu','Bahan ajaib untuk kompos pet dengan Nenek Kebayan'],['pot','i4','Ubat merah','Pulih 40% darah dan tenaga'],['restu','restu','Restu','Hidup semula di tempat anda gugur']];
function begUI(){const{btn,teks}=tetingkap('beg','beg',1536,1024),s=stats(),isi=[],lagi=()=>{save();begUI()},buang=i=>P.bag.splice(P.bag.indexOf(i),1);
 const tambah=(i,tanda,aksi)=>{const e=P.eq[i.slot],df=itemVal(i)-(e&&!tanda?itemVal(e):0);isi.push({k:kunciItem(i),nama:itemName(i),w:RAR[i.r][1],e:tanda,n:i.p?'+'+i.p:'',b:[SLOT[i.slot][0]+(tanda?', '+tanda.toLowerCase():''),itemStat(i)+(!tanda&&e?(df>0?' (lebih baik +'+df+')':''):''),i.slot==='senjata'?WP[P.cls][i.w||0][5]:''],a:aksi})};
 for(const t in SLOT)if(P.eq[t])tambah(P.eq[t],'Dipakai',[]);
 if(P.eq2)tambah(P.eq2,'Kedua',[['Tukar senjata',()=>{swap();lagi()}]]);
 for(const[id,k,n,d]of BENDA){const v=P.it[id]||0;if(v>0)isi.push({k,nama:n,n:v,b:[d,'Bilangan: '+v],a:id==='pot'?[['Guna',()=>{potion();lagi()}]]:[]})}
 const murah=P.bag.filter(i=>i.r<2);
 for(const i of P.bag)tambah(i,'',[['Pakai',()=>{const e=P.eq[i.slot];buang(i);if(e)P.bag.push(e);P.eq[i.slot]=i;lagi()}],...(i.slot==='senjata'?[['Jadikan kedua',()=>{buang(i);if(P.eq2)P.bag.push(P.eq2);P.eq2=i;lagi()},0,1]]:[]),['Jual '+nombor(itemVal(i)*3)+' emas',()=>{buang(i);P.gold+=itemVal(i)*3;lagi()},0,1],...(i.r<2&&murah.length>1?[['Jual semua Biasa dan Halus ('+murah.length+')',()=>{for(const m of murah)P.gold+=itemVal(m)*3;P.bag=P.bag.filter(m=>m.r>1);lagi()},0,1]]:[])]);
 for(let j=0;j<40;j++){const v=isi[j],x=78+(j%10)*139.1,y=158+(j/10|0)*130.7;if(!v)continue;const b=btn(x,y,129,122,v.nama,()=>butir(v.k,v.nama,v.w,v.b,v.a),'sl ada');if(v.w)b.style.setProperty('--r',v.w+'88');const c=uiEl('canvas','',b);c.width=c.height=128;ikonKe(c,v.k);if(v.n)uiEl('span','n',b,v.n);if(v.e)uiEl('span','e',b,v.e==='Kedua'?'2':'✓')}
 teks(410,711,250,60,nombor(P.gold),'nil');teks(410,810,250,61,'0','nil');teks(958,711,258,60,'0','nil');
 btn(1288,43,85,82,'Bantuan',()=>butir('beg','Maklumat watak','',['Serangan '+Math.round(s.atk)+', pertahanan '+Math.round(s.def)+', darah '+Math.round(s.hp),'Peralatan dalam beg: '+P.bag.length+' daripada 30','Tekan barang untuk pakai, guna atau jual.'],[]));
 btn(1393,43,85,82,'Tutup',shut);
 btn(1257,707,196,68,'Susun',()=>{const u=Object.keys(SLOT);P.bag.sort((a,b)=>u.indexOf(a.slot)-u.indexOf(b.slot)||b.r-a.r||itemVal(b)-itemVal(a));lagi();beep(700,.12,'sine',.04,900)});
 btn(962,790,227,92,'Pertukaran',belum);btn(1222,790,230,92,'Tambah Nilai',belum)}
// ---------- Karakter (bingkai Wardrobe) ----------
let krT='baju',krPilih=null,krMilik=0,krH=0,krYaw=.25;
const KRT=[[108,74,'Muka'],[183,68,'Baju','baju'],[253,67,'Hiasan kepala'],[322,63,'Roh'],[387,68,'Sembang'],[457,66,'Avatar'],[525,66,'Rambut'],[593,63,'Tunggangan','mount'],[658,62,'Pet','pet'],[722,61,'Kot'],[785,66,'Mainan'],[853,67,'Gelaran'],[923,80,'Cahaya']];
function krIsi(){const lagi=()=>{save();karakterUI()},beli=(v,f)=>[nombor(v.c)+' emas',()=>{if(P.gold<v.c||P.lv<v.lv)return;P.gold-=v.c;f();lagi()},P.gold<v.c||P.lv<v.lv];
 if(krT==='baju')return Object.entries(BAJU).map(([id,[n,c,lv,d]])=>{const v={id,k:'b:'+id,n,c,lv,ada:P.bajus.includes(id),pakai:P.baju===id,b:[d]};if(!v.ada)v.b.push(c?(lv>1?'Perlu tahap '+lv:''):'Hadiah menewaskan Raja Akar');v.a=v.ada?[[v.pakai?'Dipakai':'Pakai',()=>{P.baju=id;lagi()},v.pakai]]:c?[beli(v,()=>{P.bajus.push(id);P.baju=id})]:[];return v});
 if(krT==='mount')return Object.entries(MT).map(([id,[n,c,lv,sp]])=>{const v={id,k:'m:'+id,n,c,lv,ada:P.mounts.includes(id),pakai:P.mount===id,b:['Kelajuan +'+Math.round(sp*100-100)+'%']},pilih=()=>{P.mount=id;skillbar()};if(!v.ada)v.b.push(c?'Perlu tahap '+lv:'Hadiah percuma daripada Ketua Kampung');v.a=v.ada?[[v.pakai?'Dipilih':'Pilih',()=>{pilih();lagi()},v.pakai]]:c?[beli(v,()=>{P.mounts.push(id);pilih()})]:[];return v});
 if(krT==='pet')return Object.entries(KUTIP).map(([id,q])=>{const on=P.kutip===id;return{id,k:'p:'+id+':1',n:q.n,ada:1,pakai:on,b:[q.d+'.','Barang pemain lain tak dikutip sebelum masanya. Peralatan ditinggalkan kalau beg penuh.'],a:[[on?'Simpan':'Summon',()=>{P.kutip=on?'':id;lagi()}]]}});
 return[]}
function karakterUI(t,baru){if(t)krT=t;if(baru){krPilih=null;krH=0}open='baju';
 const{d,di,btn,teks}=tetingkap('karakter','karakter',1448,1086),s=stats(),semua=krIsi(),isi=krMilik?semua.filter(v=>v.ada):semua,ms=Math.max(1,Math.ceil(isi.length/12)),v=semua.find(q=>q.id===krPilih)||semua.find(q=>q.pakai)||(krT==='pet'?semua[0]:null);krH=Math.min(krH,ms-1);
 btn(1372,44,64,62,'Tutup',shut);
 // watak di tengah: tarik untuk pusing
 const c=di(uiEl('canvas','krw',d),236,150,556,800);c.width=556;c.height=800;const m=human(rupa(krT==='baju'&&v?v.id:P.baju,1));aHuman(m,.4,{w:P.eq.senjata?wp().k:0});let n=0;
 const gambar=()=>{c.getContext('2d').clearRect(0,0,556,800);portrait(c,m,{y:.92,d:5.4,yaw:krYaw})},tunggu=()=>{if(!c.isConnected)return;gambar();let belumSiap=0;m.o.traverse(o=>{const x=o.material?.map;if(x&&!x.image)belumSiap=1});if(belumSiap&&n++<40)setTimeout(tunggu,150)};tunggu();
 let px=null;c.onpointerdown=e=>{px=e.clientX;c.setPointerCapture(e.pointerId)};c.onpointermove=e=>{if(px===null)return;krYaw+=(e.clientX-px)*.012;px=e.clientX;gambar()};c.onpointerup=c.onpointercancel=()=>px=null;
 teks(236,108,556,42,$('mname').textContent+'  Lv'+P.lv,'nama');
 // peralatan yang dipakai
 [P.eq.senjata,P.eq.baju,P.eq.azimat,P.eq2].forEach((i,j)=>{const x=46+(j%2)*97,y=147+(j>>1)*109.3,l=j===3?'Senjata kedua':SLOT[['senjata','baju','azimat'][j]][0];if(!i)return;const b=btn(x,y,82,88,l+': '+itemName(i),()=>butir(kunciItem(i),itemName(i),RAR[i.r][1],[l,itemStat(i)],j===3?[['Tukar senjata',()=>{swap();save();karakterUI()}]]:[]),'sl ada');b.style.setProperty('--r',RAR[i.r][1]+'88');const q=uiEl('canvas','',b);q.width=q.height=128;ikonKe(q,kunciItem(i));if(i.p)uiEl('span','n',b,'+'+i.p)});
 for(const[y,h,l,k]of KRT){const b=btn(806,y,92,h,l,()=>k?karakterUI(k,1):belum(),'krt'+(k===krT?' on':''));b.setAttribute('aria-pressed',k===krT)}
 teks(1026,118,150,38,semua.filter(q=>q.ada).length+' / '+semua.length,'nil');
 [['Semua',0,1196],['Dimiliki',1,1318]].forEach(([l,k,x])=>{const b=btn(x,118,k?116:112,40,l,()=>{krMilik=k;krH=0;karakterUI()},'krp'+(krMilik===k?' on':''));uiEl('span','',b,l)});
 isi.slice(krH*12,krH*12+12).forEach((q,j)=>{const b=btn(916+(j%4)*120.5,183+(j/4|0)*149,110,136,q.n,()=>{krPilih=q.id;karakterUI()},'sl krs'+(q===v?' on':'')+(q.ada?'':' blm')),e=uiEl('canvas','',b);e.width=e.height=128;ikonKe(e,q.k);uiEl('span','t',b,q.n);if(q.pakai)uiEl('span','e',b,'✓')});
 btn(1392,176,32,34,'Atas',()=>{krH=Math.max(0,krH-1);karakterUI()});btn(1392,594,32,34,'Bawah',()=>{krH=Math.min(ms-1,krH+1);karakterUI()});
 const k=di(uiEl('div','krb',d),930,680,470,330);
 if(v){uiEl('b','',k,v.n);for(const l of v.b)if(l)uiEl('small','',k,l);const a=uiEl('div','act',k);for(const[l,f,off,lain]of v.a){const b=uiEl('button',lain?'q':'',a,l);b.disabled=!!off;b.onclick=f}}
uiEl('small','st',k,'Serangan '+Math.round(s.atk)+'  ·  Pertahanan '+Math.round(s.def)+'  ·  Darah '+Math.round(s.hp)+'  ·  Emas '+nombor(P.gold))}
// ---------- Skill (bingkai buku skill) ----------
// Kedudukan enam baris dalam ui/skill-buku.webp: [atas, tinggi]
const SKB=[[346,141],[502,143],[660,142],[818,134],[966,134],[1115,134]];let skH=0;
function skillTerang(s,i){const o=s[5],q=skm(i),pc=v=>Math.round(v*100)+'%',b=o.stun?', monster kaku '+o.stun+' saat':'';return{aoe:()=>'Serang semua monster di sekeliling, kuasa '+pc(o.m*q)+b,proj:()=>'Tembakan ke arah sasaran, kuasa '+pc(o.m*q)+b,rain:()=>o.n+' serangan berturut-turut, kuasa '+pc(o.m*q)+' setiap satu',heal:()=>'Pulih '+pc(o.m*q)+' darah',buff:()=>[['atk','Serangan'],['def','Pertahanan'],['spd','Kelajuan']].filter(k=>o[k[0]]).map(k=>k[1]+' +'+pc(o[k[0]]-1)).join(', ')+' selama '+Math.round(o.t*q)+' saat'}[s[4]]()}
function skillUI(){open='skill';const{btn,teks}=tetingkap('skillw','skill-buku',1024,1446),sk=CLS[P.cls].sk,ms=Math.max(1,Math.ceil(sk.length/6));skH=Math.min(skH,ms-1);
 btn(826,48,68,68,'Bantuan',()=>butir('skill','Skill '+CLS[P.cls].n,'',['Skill naik tahap apabila digunakan, sampai tahap 10.','Setiap tahap menambah kesan sebanyak 12%.','Tekan satu skill untuk lihat butiran, guna atau pilih. Di PC, klik kanan melancarkan skill yang dipilih.'],[]));btn(918,48,68,68,'Tutup',shut);
 for(const[n,x,y,w]of[['Combo',386,161,256],['Social',663,161,246],['Ability',114,241,251],['Special',387,241,258]])btn(x,y,w,62,n,belum);
 sk.slice(skH*6,skH*6+6).forEach((s,j)=>{const i=skH*6+j,q=P.sk[i],[y,h]=SKB[j],kunci=P.lv<s[1],b=btn(94,y,646,h,s[0],()=>butir('i'+i,s[0],'',[kunci?'Dibuka pada tahap '+s[1]:'Tahap '+q.lv+(q.lv>9?' (maksimum)':', EXP '+q.xp+' / '+skn(q.lv)),skillTerang(s,i),'Tenaga '+s[2]+', rehat '+s[3]+' saat'],[['Guna',()=>{shut();BTN[i].f()},kunci],['Pilih',()=>{choose(i);skillUI()},kunci||sel===i,1]]),'skb'+(kunci?' kc':'')+(sel===i&&!kunci?' on':''));
  const c=uiEl('canvas','',b);c.width=c.height=112;icon(c.getContext('2d'),i);uiEl('b','',b,s[0]);uiEl('span','f',b,'F'+(i+1));const t=uiEl('div','t',b),v=(l,n)=>{uiEl('i','',t,l);uiEl('span','',t,n)};if(kunci)uiEl('span','',t,'Dibuka pada tahap '+s[1]);else{v('Tahap:',q.lv);v('EXP:',q.lv>9?'Maks':q.xp+'/'+skn(q.lv));const x=uiEl('u','',b);x.style.width=(q.lv>9?1:q.xp/skn(q.lv))*66+'%'}});
 btn(860,504,70,54,'Atas',()=>{skH=Math.max(0,skH-1);skillUI()});btn(860,1094,70,54,'Bawah',()=>{skH=Math.min(ms-1,skH+1);skillUI()});teks(846,1168,98,52,skH+1+'/'+ms,'hlm')}
// ---------- Kedai ----------
let kdT=3,kdS=0,kdP=0;
function barangKedai(){const W3=(w,n,d,c,k,lv)=>({k:'w:'+k,n,d,c,lv,f:()=>take({slot:'senjata',w,r:2,lv:P.lv,p:0}),beg:1});
 if(kdT===3)return[{k:'i4',n:'Ubat merah',d:'Pulih 40% darah dan tenaga',c:30,f:()=>P.it.pot++},{k:'i4',n:'Lima ubat merah',d:'Lebih jimat',c:130,f:()=>P.it.pot+=5},{k:'restu',n:'Restu',d:'Hidup semula di tempat anda gugur',c:150,f:()=>P.it.restu=(P.it.restu||0)+1},{k:'akar',n:'Akar Kayu',d:'Bahan ajaib. Kompos menambah '+perpuluhan(KOMPOS_AKAR)+' bintang, bukan '+perpuluhan(KOMPOS_TAMBAH),c:AKAR_HARGA,f:()=>P.it.akar=(P.it.akar||0)+1},{k:'misteri',n:'Bungkusan misteri',d:'Satu senjata rawak ikut tahap anda',c:220+P.lv*20,f:()=>loot(P.lv,0),beg:1},
  ...(P.cls==='pendekar'?[W3(4,'Pedang Darah','Pedang berat yang tajam, khas untuk Pendekar',900,'darah',1),W3(5,'Pedang Petir','Bilah berkilat, untuk Pendekar tahap 10 ke atas',2500,'petir',10)]:P.cls==='pawang'?[W3(4,'Tongkat Ular','Tongkat bersemangat ular, khas untuk Pawang',900,'ular',1),W3(5,'Tongkat Bulan','Tongkat bercahaya, untuk Pawang tahap 10 ke atas',2500,'bulan',10)]:[])];
 if(kdT===2&&kdS===0)return[...Object.entries(PET).map(([k,v])=>({k:'p:telur:1',n:v.telur,d:'Menetas dalam '+TETAS/60e3+' minit menjadi pet '+v.n+' Small dengan unsur rawak',c:v.harga,penuh:P.telur.length>=TELUR_MAX&&'Tempat telur penuh. Tetaskan satu dahulu.',f:()=>P.telur.push({id:idBaru(),k})})),
  {k:'i6',n:'Azimat Tiga Roh',d:'Boleh memanggil 3 pet serentak selama-lamanya. Boleh juga didapati dengan menewaskan Raja Akar',c:ROH_HARGA,ada:!!P.slot3,adaT:'Anda sudah ada azimat ini.',f:()=>P.slot3=1}];
 if(kdT===2&&kdS===1)return Object.entries(MT).filter(([,m])=>m[1]).map(([id,[n,c,lv,v]])=>({k:'m:'+id,n,d:'Tunggangan, kelajuan +'+Math.round(v*100-100)+'%',c,lv,ada:P.mounts.includes(id),f:()=>{P.mounts.push(id);P.mount=id;skillbar()}}));
 return[]}
function kedaiUI(){const{btn,teks}=tetingkap('kedai','kedai',1522,1033),br=barangKedai(),ms=Math.max(1,Math.ceil(br.length/15));kdP=Math.min(kdP,ms-1);
 btn(1406,72,64,62,'Tutup',shut);
 [['Pakej Promosi',459,150],['Baru Tiba',618,147],['Eudemon',775,147],['Item',931,146],['Mata Wang',1086,145]].forEach(([n,x,w],i)=>{const b=btn(x,113,w,41,n,()=>{kdT=i;kdS=kdP=0;kedaiUI()},'tab'+(i===kdT?' on':''));b.textContent=n;b.setAttribute('aria-pressed',i===kdT)});
 [['Semua',469,150],['Tunggangan',623,156],['Tunggangan Terbang',784,198],['Astral',987,153],['Pahlawan',1144,153]].forEach(([n,x,w],i)=>btn(x,163,w,37,n,()=>{if(kdT!==2)kdT=2;kdS=i;kdP=0;kedaiUI()},'sub'+(kdT===2&&i===kdS?' on':'')));
 br.slice(kdP*15,kdP*15+15).forEach((v,j)=>{const kurang=P.lv<(v.lv||1),b=btn(470+(j%3)*326.5,224+(j/3|0)*122,315,110,v.n,()=>{
   const penuh=v.penuh||v.beg&&P.bag.length>=30&&'Beg penuh. Kosongkan satu ruang dahulu.';butir(v.k,v.n,'',[v.d,'Harga: '+nombor(v.c)+' emas. Emas anda: '+nombor(P.gold),v.ada?v.adaT||'Anda sudah ada tunggangan ini.':kurang?'Perlu tahap '+v.lv+'.':penuh?penuh:P.gold<v.c?'Emas tak cukup.':''],[['Beli',()=>{if(P.gold<v.c)return;P.gold-=v.c;v.f();P.rek=[{k:v.k,n:v.n},...(P.rek||[])].slice(0,5);save();toast(v.n+' dibeli');beep(900,.15,'sine',.05,1300);kedaiUI()},v.ada||kurang||penuh||P.gold<v.c]])},'brg'+(v.ada||kurang||P.gold<v.c?' mhl':''));
   const c=uiEl('canvas','',b);c.width=c.height=128;ikonKe(c,v.k);uiEl('b','',b,v.n);uiEl('small','',b,v.ada?'Dimiliki':kurang?'Tahap '+v.lv:nombor(v.c)+' emas')});
 teks(211,729,80,32,'1/1','hlm');teks(896,836,85,33,kdP+1+'/'+ms,'hlm');
 btn(836,828,46,48,'Halaman sebelum',()=>{kdP=Math.max(0,kdP-1);kedaiUI()});btn(995,828,46,48,'Halaman seterusnya',()=>{kdP=Math.min(ms-1,kdP+1);kedaiUI()});
 (P.rek||[]).forEach((v,i)=>{const b=btn(77+i*68,825,63,63,v.n,()=>toast('Pembelian: '+v.n),'sl'),c=uiEl('canvas','',b);c.width=c.height=96;ikonKe(c,v.k)});
 teks(524,918,178,40,nombor(P.gold),'nil');teks(803,918,190,40,'0','nil');teks(1124,918,230,40,'0','nil');btn(158,916,177,52,'Tambah Nilai',belum)}
for(const n of['kompos','pet','pet-unsur','skill-buku','beg','kedai','kotak','tab-merah','karakter'])new Image().src='ui/'+n+'.webp';
