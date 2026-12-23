// Gambar kecil seluruh map (peta mini), dilukis oleh game sendiri: node kecil.js <url game> <fail.png> [lebar]
const{chromium}=require('playwright');(async()=>{const[,,u,f,L=2048]=process.argv,W=+L,b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage({viewport:{width:W,height:W/2}});
p.on('pageerror',e=>console.log('RALAT',e.message));await p.goto(u);await p.waitForTimeout(1500);
await p.evaluate(()=>{window.requestAnimationFrame=()=>0;begin({cls:'pendekar',body:1});Z3.L3.kemas(1)});
for(let i=0;i<80;i++){await p.waitForTimeout(500);if(await p.evaluate(()=>{T+=.6;Z3.L3.kemas(1);return Z3.L3.sedia()}))break}
const d=await p.evaluate(W=>{const n=Z3.n,h=n*Math.SQRT2/2,c=CAM;c.left=-h;c.right=h;c.top=h/2;c.bottom=-h/2;c.near=-900;c.far=1200;c.updateProjectionMatrix();RD.setPixelRatio(1);RD.setSize(W,W/2,false);c.position.set(n/2,0,n/2).addScaledVector(CDIR,60);c.lookAt(n/2,0,n/2);c.updateMatrixWorld();SC.fog=null;pts.visible=false;Z3.L3.kemas(1);for(const[,r]of rigs)r.o.visible=false;for(const[g]of Z3.npc)g.o.visible=false;SC.background.set(0x10181a);RD.render(SC,c);return RD.domElement.toDataURL('image/png')},W);
require('fs').writeFileSync(f,Buffer.from(d.split(',')[1],'base64'));await b.close()})()
