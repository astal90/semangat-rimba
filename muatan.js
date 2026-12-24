// Skrin memuatkan: latar game penuh, status sebenar dan bar emas. Digunakan semasa game dibuka, selepas menekan Main, dan untuk kemas kini di pelayar.
const MUATAN=(()=>{const e=document.getElementById('muatan'),S=e.querySelector('.s'),P=e.querySelector('.p'),B=e.querySelector('i'),M=e.querySelector('.m'),A=e.querySelector('.a');let q=0,buka=true,skrip=0;
 const tahan=v=>{if(buka){v.stopImmediatePropagation();if(v.type==='keydown'&&v.key!=='F5'&&v.key!=='F11'&&v.target.tagName!=='BUTTON')v.preventDefault()}};for(const k of['keydown','keyup'])addEventListener(k,tahan,true);
 // Bar tidak pernah berundur dalam satu pusingan. n ialah 0 hingga 1 daripada kerja yang benar-benar siap.
 const maju=n=>{q=Math.max(q,Math.min(1,n));B.style.width=(q*100).toFixed(1)+'%';P.textContent=Math.floor(q*100)+'%'};
 const muat=v=>{if(v.target.tagName==='SCRIPT'&&v.target.src)maju(++skrip/+e.dataset.n)};document.addEventListener('load',muat,true);
 return{get buka(){return buka},mula(s){buka=true;q=0;e.hidden=false;e.classList.remove('hilang');M.textContent='';A.hidden=true;S.textContent=s;maju(0)},teks(s){S.textContent=s},maju,
  // Mesej dengan butang; f dipanggil apabila ditekan.
  gagal(m,b,f){M.textContent=m;A.textContent=b;A.hidden=false;A.onclick=()=>{A.hidden=true;M.textContent='';f()}},
  tutup(){if(!buka)return;buka=false;document.removeEventListener('load',muat,true);e.classList.add('hilang');setTimeout(()=>{if(!buka)e.hidden=true},260)}}})();
