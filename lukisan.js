// ---------- Map besar daripada kepingan lukisan (PETA.<zon>.d3) ----------
// Lantai: satu satah dengan 20 tekstur berulang yang dipilih oleh peta bahan. Objek: gambar daripada atlas, dilipat pada bucu
// hadapannya supaya kedalaman tepat dan watak boleh berada di belakang atau di hadapan. Data dijana oleh alat/bandar/.
function lukis3(w,G3){const p=PETA[w.id],n=p.n,g2=RD.capabilities.isWebGL2,Q=FON?512:1024,KP=40,b64=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0));
 const uji=new T3.TextureLoader(),V='map/bandar_',masa={value:0},hidup={mati:0};
 // gambar kecil: dilihat sementara tekstur dimuat, dan dipakai oleh peta mini
 const kg=new T3.BufferGeometry();kg.setAttribute('position',new T3.Float32BufferAttribute([0,0,0,n,0,0,n,0,n,0,0,n],3));kg.setAttribute('uv',new T3.Float32BufferAttribute([.5,1,1,.5,.5,0,0,.5],2));kg.setIndex([0,2,1,0,3,2]);
 const km=new T3.Mesh(kg,new T3.MeshBasicMaterial({color:0x22302a,toneMapped:false,depthTest:false,depthWrite:false,fog:false,side:T3.DoubleSide}));km.renderOrder=-12;km.frustumCulled=false;G3.add(km);
 uji.load(V+'kecil.webp',t=>{t.encoding=T3.sRGBEncoding;km.material.map=t;km.material.color.set(0xffffff);km.material.needsUpdate=true;petaMini(w,t.image)});
 const gambar=s=>{const m=T3.DefaultLoadingManager;m.itemStart(s);return ambilGbr(s).finally(()=>m.itemEnd(s))},ambilGbr=(s,cuba=0)=>new Promise((ok,no)=>{const im=new Image();im.onload=()=>(im.decode?im.decode():Promise.resolve()).then(()=>ok(im),()=>ok(im));im.onerror=()=>cuba<4?setTimeout(()=>ambilGbr(s,cuba+1).then(ok,no),1500*(cuba+1)):no(s);im.src=s});
 const tekstur=(im,fmt,near)=>{const t=new T3.Texture(im);t.flipY=false;t.generateMipmaps=false;t.magFilter=t.minFilter=near?T3.NearestFilter:T3.LinearFilter;if(fmt)t.format=fmt;t.unpackAlignment=1;t.needsUpdate=true;return t};
 if(g2)(async()=>{const nt=p.u.length,[mb,sh]=await Promise.all([gambar(V+'bahan.webp'),gambar(V+'bayang.webp')]),D=new Uint8Array(Q*Q*4*nt),c=document.createElement('canvas');c.width=c.height=Q;const x=c.getContext('2d',{willReadFrequently:true});
  await Promise.all(p.u.map(async(_,i)=>{const im=await gambar(V+'t'+i+'.webp');x.drawImage(im,0,0,Q,Q);D.set(x.getImageData(0,0,Q,Q).data,i*Q*Q*4)}));
  const A=new T3.DataArrayTexture(D,Q,Q,nt);A.format=T3.RGBAFormat;A.wrapS=A.wrapT=T3.RepeatWrapping;A.magFilter=T3.LinearFilter;A.minFilter=T3.LinearMipmapLinearFilter;A.generateMipmaps=true;A.anisotropy=FON?1:4;A.onUpdate=()=>{A.image.data=null;A.onUpdate=null};A.needsUpdate=true;
  const hz=128,hd=new Uint8Array(hz*hz*4);for(let i=0;i<hd.length;i++)hd[i]=hash(i,5,3)*255;const H=new T3.DataTexture(hd,hz,hz);H.wrapS=H.wrapT=T3.RepeatWrapping;H.magFilter=H.minFilter=T3.LinearFilter;H.needsUpdate=true;
  const m=new T3.ShaderMaterial({glslVersion:T3.GLSL3,depthTest:false,depthWrite:false,toneMapped:false,side:T3.DoubleSide,uniforms:{T:{value:A},M:{value:tekstur(mb,0,1)},B:{value:tekstur(sh,T3.RedFormat)},H:{value:H},t:masa,u:{value:p.u}},
   vertexShader:'out vec2 p;void main(){p=position.xz;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
   fragmentShader:`precision highp float;precision highp int;precision highp sampler2DArray;in vec2 p;out vec4 o;uniform sampler2DArray T;uniform sampler2D M,B,H;uniform float t;uniform float u[${nt}];
    const float N=${n}.;vec2 dx,dy;
    vec3 tek(int i,vec2 q){float k=1./u[i];return textureGrad(T,vec3(q*k,float(i)),dx*k,dy*k).rgb;}
    vec3 bah(int i){if(i>2)return tek(i,p);vec2 a=i==2?vec2(.12,.2):i==1?vec2(.1,.55):vec2(-.12,-.28);vec2 g=(texture(H,p*.02+t*.012).rg-.5)*1.1;return mix(tek(i,p-a*t+g),tek(i,p.yx*.83+a.yx*t*.6-g),.45);}
    void main(){dx=dFdx(p);dy=dFdy(p);vec2 h=texture(H,p*.0043).rg,k=texture(H,p*.017).rg;vec2 q=clamp(N-abs(N-abs(p)),vec2(.6),vec2(N-.6))*2.-.5;q+=((h-.5)*2.4+(k-.5)*1.1)*(1.-.94*texelFetch(M,ivec2(q+.5),0).b);ivec2 i=ivec2(floor(q));vec2 f=fract(q);
     float s=(mix(mix(texelFetch(M,i,0).g,texelFetch(M,i+ivec2(1,0),0).g,f.x),mix(texelFetch(M,i+ivec2(0,1),0).g,texelFetch(M,i+ivec2(1,1),0).g,f.x),f.y)*255.-128.)/16.;
     // berat B-spline 3x3 bagi setiap bahan, kemudian ditajamkan: sempadan licin tanpa gerigi petak
     ivec2 c=ivec2(floor(q+.5));vec2 g=q-vec2(c);vec3 wx=vec3(.5*(.5-g.x)*(.5-g.x),.75-g.x*g.x,.5*(.5+g.x)*(.5+g.x)),wy=vec3(.5*(.5-g.y)*(.5-g.y),.75-g.y*g.y,.5*(.5+g.y)*(.5+g.y));ivec3 e=ivec3(-1);vec3 w=vec3(0.);
     for(int y=0;y<3;y++)for(int x=0;x<3;x++){int b=int(texelFetch(M,c+ivec2(x-1,y-1),0).r*21.25+.5);float v=wx[x]*wy[y];if(e.x<0||e.x==b){e.x=b;w.x+=v;}else if(e.y<0||e.y==b){e.y=b;w.y+=v;}else if(e.z<0||e.z==b){e.z=b;w.z+=v;}}
     w*=w;w*=w;w*=w;w/=w.x+w.y+w.z;vec3 r=bah(e.x)*w.x;if(w.y>.004)r+=bah(e.y)*w.y;if(w.z>.004)r+=bah(e.z)*w.z;int m=w.x>w.y?(w.x>w.z?e.x:e.z):(w.y>w.z?e.y:e.z);
     if(m<2){float z=texture(H,p*.05+vec2(t*.02,0.)).r;r=mix(r*1.12+vec3(.07,.09,.05),r,smoothstep(.0,3.2,s));float v=s+z*1.3-.55;float n=smoothstep(.55,.0,abs(v-.35))*.62;n+=smoothstep(.3,.0,abs(v-1.5-sin(t*.8+k.x*9.)*.45))*.3*smoothstep(3.2,1.2,s);r=mix(r,vec3(.93,.98,.97),n*(m==1?.6:1.));}
     else if(m==2)r=r*1.2+vec3(.12,.03,0.)*(.5+.5*sin(t*1.7+k.x*20.));
     else if(s>-1.3&&s<1.)r*=mix(1.,.72,smoothstep(-1.3,-.1,s));
     o=vec4(r*texture(B,p/N).r*1.275*(.93+h.x*.14),1.);}`});
  const g=new T3.PlaneGeometry(n+80,n+80).rotateX(-Math.PI/2).translate(n/2,0,n/2),q=new T3.Mesh(g,m);q.renderOrder=-10;q.frustumCulled=false;G3.add(q);hidup.lantai=1})().catch(e=>console.warn('lantai',e));
 // ---------- Objek ----------
 const SP=new Int16Array(b64(p.s64).buffer),C30=Math.cos(CE),S30=Math.sin(CE),kep=new Map(),at=p.at.map(()=>({s:0,m:null,l:0}));
 const VS='attribute float g;uniform float t;varying vec2 v;void main(){v=uv;vec3 q=position;float a=sin(t*1.25+q.x*.35+q.z*.21)*.045+sin(t*2.7+q.z*.6)*.014;q.x+=a*g;q.z-=a*g;gl_Position=projectionMatrix*modelViewMatrix*vec4(q,1.);}',FS=d=>`uniform sampler2D m;varying vec2 v;void main(){vec4 c=texture2D(m,v);if(c.a<${d?'.4':'.02'})discard;gl_FragColor=c;}`;
 const bahan=(t,d)=>new T3.ShaderMaterial({uniforms:{m:{value:t},t:masa},vertexShader:VS,fragmentShader:FS(d),toneMapped:false,side:T3.DoubleSide,blending:T3.CustomBlending,blendSrc:T3.SrcAlphaFactor,blendDst:T3.OneMinusSrcAlphaFactor,depthWrite:!!d,depthTest:!!d});
 for(let i=0;i<SP.length;i+=4){const k=(SP[i+1]/16/KP|0)+','+(SP[i+2]/16/KP|0);let a=kep.get(k);if(!a)kep.set(k,a={i:[],x:+k.split(',')[0]*KP+KP/2,z:+k.split(',')[1]*KP+KP/2});a.i.push(i)}
 function bina(a){a.G=new T3.Group();a.at=new Set();const L=new Map();for(const i of a.i){const t=p.t[SP[i]],X=SP[i+1]/16,Z=SP[i+2]/16,c=SP[i+3]/100,f=c<0?-1:1,s=Math.abs(c)/t[7],j=t[8],K=t[0]+(j===4?200:j<2?100:0);let o=L.get(K);if(!o)L.set(K,o={p:[],u:[],g:[],i:[]});
   const H=p.at[t[0]],u0=t[1]/2048,u1=(t[1]+t[3])/2048,v0=t[2]/H,v1=(t[2]+t[4])/H,xl=-t[5]*s,xr=(t[3]-t[5])*s,yt=t[6]*s,yb=(t[6]-t[4])*s;
   const quad=(P,U,g)=>{const b=o.p.length/3;for(const q of P)o.p.push(...q);for(const q of U)o.u.push(...q);o.g.push(...(g||[0,0,0,0]));o.i.push(b,b+1,b+2,b,b+2,b+3)};
   if(j===0){const a=t[3]*s/2,b=t[4]*s/2;quad([[X-a,.01,Z-b],[X+a,.01,Z-b],[X+a,.01,Z+b],[X-a,.01,Z+b]],[[u0,v0],[u1,v0],[u1,v1],[u0,v1]])}
   else if(j===1||j===4){const T=(x,y)=>{x*=f;const q=y/S30*SQ;return[X+x*SQ-q,.01,Z-x*SQ-q]};quad([T(xl,yb),T(xr,yb),T(xr,yt),T(xl,yt)],[[u0,v1],[u1,v1],[u1,v0],[u0,v0]])}
   else if(j===2){const T=(x,y)=>[X+x*f*SQ,y/C30,Z-x*f*SQ],h=t[9]?yt*.9:0;quad([T(xl,yb),T(xr,yb),T(xr,yt),T(xl,yt)],[[u0,v1],[u1,v1],[u1,v0],[u0,v0]],[0,0,h/6,h/6])}
   else{const T=(x,y)=>{x*=f;const h=(y-Math.abs(x)*S30)/C30;return x>0?[X,h,Z-x/SQ]:[X+x/SQ,h,Z]},um=u0+(u1-u0)*t[5]/t[3];if(xl<-.02)quad([T(xl,yb),T(-1e-6*f,yb),T(-1e-6*f,yt),T(xl,yt)],[[u0,v1],[um,v1],[um,v0],[u0,v0]]);if(xr>.02){const e=xl<-.02?1e-6*f:1e-6*f;quad([T(e,yb),T(xr,yb),T(xr,yt),T(e,yt)],[[um,v1],[u1,v1],[u1,v0],[um,v0]])}}}
  for(const[K,o]of L){const g=new T3.BufferGeometry();g.setAttribute('position',new T3.Float32BufferAttribute(o.p,3));g.setAttribute('uv',new T3.Float32BufferAttribute(o.u,2));g.setAttribute('g',new T3.Float32BufferAttribute(o.g,1));g.setIndex(o.i);g.computeBoundingSphere();g.boundingSphere.radius+=1;const m=new T3.Mesh(g);m.at=K%100;m.d=K<100?1:0;m.visible=false;m.matrixAutoUpdate=false;m.renderOrder=K>=200?-6:K>=100?-9:-8+K*.02;a.at.add(m.at);a.G.add(m)}}
 const aktif=new Set();let lx=-1e9,lz=0,lt=0;
 function kemas(paksa){masa.value=T%3600;const x=cam3.x,z=cam3.z,R=(CAM.right+CAM.top*2)*SQ+KP/2+(FON?7:11);
  if(!paksa&&Math.abs(x-lx)+Math.abs(z-lz)<1.5&&T-lt<.5&&T>=lt)return;lx=x;lz=z;lt=T;
  for(const a of kep.values()){const u=(a.x-x)-(a.z-z),v=(a.x-x)+(a.z-z),hampir=paksa||Math.abs(u)*SQ<CAM.right+KP*.75+6&&v*SQ*.5<CAM.top+KP*.36+24*C30&&v*SQ*.5>-CAM.top-KP*.36-6,ada=aktif.has(a);if(hampir&&!ada){if(!a.G)bina(a);G3.add(a.G);aktif.add(a)}else if(!hampir&&ada){G3.remove(a.G);aktif.delete(a)}}
  const perlu=new Set();for(const a of aktif)for(const i of a.at)perlu.add(i);
  at.forEach((q,i)=>{if(perlu.has(i)){q.l=T;if(!q.s){q.s=1;gambar(V+'a'+i+'.webp').then(im=>{const t=tekstur(im);if(!FON){t.generateMipmaps=true;t.minFilter=T3.LinearMipmapLinearFilter}q.t=t;q.m=[bahan(t,0),bahan(t,1)];q.s=2;lt=-9},()=>{q.s=0})}}else if(q.s===2&&(T-q.l>25||T<q.l)){q.t.dispose();q.m.forEach(m=>m.dispose());q.m=q.t=null;q.s=0}});
  for(const a of aktif)for(const m of a.G.children){const q=at[m.at];m.visible=q.s===2;if(q.s===2)m.material=q.m[m.d]}}
 return{kemas,sedia:()=>!!hidup.lantai&&at.every(q=>q.s!==1),aktif}}
// lantai jambatan melengkung: [x, z, separuh x, separuh z, tinggi puncak, arah]
function tinggiJambatan(L,x,y){for(const q of L){const a=(x-q[0])/q[2],b=(y-q[1])/q[3];if(Math.abs(a)<1&&Math.abs(b)<1.15){const c=q[5]?a:b;return q[4]*(1-c*c)}}return 0}
