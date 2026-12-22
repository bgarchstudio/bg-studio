/* BG Studio: "Yapının Katmanları" bölümü. bg-exploded-architecture kodunun yerine geçer (v3).
   Bölüm etiketindeki ayarlar: data-kok (dosya klasörü), data-yazi (dev yazı). */
(function(){
'use strict';
const root=document.getElementById('exploded-architecture'); if(!root) return;
const $=s=>root.querySelector(s), space=$('.exploded-scroll-space'), stage=$('.exploded-stage'); let canvas=$('#explodedCanvas'); if(!space||!stage||!canvas) return;
const clamp=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)), mix=(a,b,t)=>a+(b-a)*t, ss=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x)}, pad=(n,k=3)=>String(n).padStart(k,'0');
const kucuk=matchMedia('(max-width: 900px)'), sakin=matchMedia('(prefers-reduced-motion: reduce)'), ince=matchMedia('(hover: hover) and (pointer: fine)');
const KOK=root.dataset.kok||'assets/exploded/sahne/', YAZI=root.dataset.yazi||'BG Studio';

/* ---- akış: ana dizi, gece beklemesi, içeri giriş, bitiş ---- */
const ANA=188, GIR=+(root.dataset.giris||63), KARE=ANA+GIR, KP=40;        // KP: yazı maskesi olan son poz
const VH=GIR?{ana:220,bek:26,gir:180,son:30}:{ana:220,bek:0,gir:0,son:0}, TOP=VH.ana+VH.bek+VH.gir+VH.son;
root.style.setProperty('--exploded-scrub-distance',TOP+'vh');
const kareOf=s=>{s*=TOP; if(s<=VH.ana) return s/VH.ana*(ANA-1); s-=VH.ana; if(s<=VH.bek||!GIR) return ANA-1; s-=VH.bek; const q=clamp(s/VH.gir),k=.3,m=1/(1-k/2); return ANA-1+(q<1-k?m*q:1-m*(1-q)*(1-q)/(2*k))*GIR};   // sonda yavaslayip durur
const pozOf=i=>i<ANA?(i<=4?0:i<=79?i-4:i<=112?75:ANA-1-i):76+i-ANA+1;

const EVRE={tr:[
  ['01','BÜTÜN','Yapı tek kompozisyon olarak okunur.','Mimari, peyzaj ve çevre ilişkisi başlangıçta tek bir bütün olarak görünür.'],
  ['02','KÜTLE','Ana hacimler birbirinden ayrışmaya başlar.','Kütle kurgusu, katların birbirleriyle kurduğu ilişkiyi daha okunur hâle getirir.'],
  ['03','EXPLODED VIEW','Mimari sistem bütün parçalarıyla görünür.','Çatı, üst kat kabuğu, döşeme ve zemin kat birbirinden bağımsız katmanlar olarak okunur.'],
  ['04','KURGU','Katmanlar yeniden yerine oturur.','Çatı ve kabuk, aynı strüktürel mantıkla taşıyıcı sistemin üzerine geri iner.'],
  ['05','YAPI','Katmanlar tek bir mimariye dönüşür.','Her tasarım kararı, tamamlanmış yapının bütününde yerini bulur.'],
  ['06','İÇERİ','İçeri buyurun.','Kemerin arkasında salon, sofra ve deniz aynı bakışta buluşur.']],
 en:[
  ['01','WHOLE','The building reads as one composition.','Architecture, landscape and context are initially perceived as a single whole.'],
  ['02','MASS','Primary volumes begin to separate.','The massing strategy and relationships between levels become easier to read.'],
  ['03','EXPLODED VIEW','The architectural system is visible in full.','Roof, upper envelope, slab and ground level read as independent layers.'],
  ['04','ASSEMBLY','The layers settle back into place.','Roof and envelope return onto the structure following the same structural logic.'],
  ['05','BUILDING','The layers become one architecture.','Every design decision finds its place in the completed whole.'],
  ['06','INSIDE','Come on in.','Behind the arch, the living room, the table and the sea share one view.']]};
/* etiketler: kare üzerindeki yer (0..1), belirme aralığı */
const ETIKET=[
  {x:.831,y:.139,a:.42,tr:['ÇATI SİSTEMİ','Yeşil çatı, yalıtım ve güneş panelleri ayrı katmanlar.'],en:['ROOF SYSTEM','Green roof, insulation and solar panels as separate layers.']},
  {x:.800,y:.333,a:.44,tr:['ÜST KAT KABUĞU','Yatak odaları, ahşap güneş kırıcıların ardında.'],en:['UPPER ENVELOPE','Bedrooms sit behind timber sun screens.']},
  {x:.825,y:.464,a:.46,tr:['DÖŞEME PLAĞI','İki kotu ayırır, terası taşır, yerden ısıtmayı saklar.'],en:['FLOOR SLAB','Divides the two levels, carries the terrace, hides the floor heating.']},
  {x:.809,y:.667,a:.48,tr:['ZEMİN KAT','Yedi taş kemer, salonla havuz arasında gölge kurar.'],en:['GROUND LEVEL','Seven stone arches cast shade between living room and pool.']}];
const IPUCU={tr:'Fareyi gezdirin, fener sizde.',en:'Move the mouse, the lantern is yours.'};
const lang=()=>window.bgStudioLanguage==='en'?'en':'tr';

/* ---- arayüz ekleri ---- */
const el=(t,c,p)=>{const e=document.createElement(t);e.className=c;p&&p.appendChild(e);return e};
const etk=ETIKET.map((e,i)=>{const d=el('div','bg-etiket',stage);d.setAttribute('aria-hidden','true');d.innerHTML='<i></i><b></b><div><span></span><p></p></div>';return d});
const ipucu=el('p','bg-ipucu',$('.exploded-bottom')||stage); ipucu.setAttribute('aria-hidden','true');
const PR=$('#explodedProgress'),PC=$('#explodedPercent'),FL=$('#explodedFrameLabel'),eN=$('#explodedPhaseNo'),eK=$('#explodedPhaseKicker'),eT=$('#explodedPhaseTitle'),eP=$('#explodedPhaseText'),evreEl=$('#explodedPhase');
let evre=-1;
function evreYaz(k,zor){ if(k===evre&&!zor) return; evre=k; root.dataset.phase=k; const d=EVRE[lang()][k]; const yaz=()=>{if(eN)eN.textContent=d[0];if(eK)eK.textContent=d[1];if(eT)eT.textContent=d[2];if(eP)eP.textContent=d[3]}; yaz(); if(evreEl&&!zor&&!sakin.matches&&evreEl.animate)evreEl.animate([{opacity:0,transform:'translateY(14px)'},{opacity:1,transform:'none'}],{duration:520,easing:'cubic-bezier(.2,.7,.2,1)'}); }
function dil(){ const l=lang(),en=l==='en'; root.querySelectorAll('[data-exploded-tr][data-exploded-en]').forEach(e=>{e.textContent=en?e.dataset.explodedEn:e.dataset.explodedTr}); ETIKET.forEach((e,i)=>{etk[i].querySelector('span').textContent='0'+(i+1)+'  '+e[l][0];etk[i].querySelector('p').textContent=e[l][1]}); ipucu.textContent=ince.matches?IPUCU[l]:''; if(evre>=0)evreYaz(evre,true); }

/* ---- dosyalar ---- */
const BUYUK=!kucuk.matches, es=i=>BUYUK?i:i&~1, pj=j=>j?j|1:0,   // telefon: 1600 px ve iki karede bir; fener verisi: iki pozda bir
   KD=root.dataset.kare||KOK+'kare/', B1=KD+(BUYUK?'2560/':'1600/'), V=KOK+'veri/';
const inen=new Map(), indir=u=>{ if(!inen.has(u)) inen.set(u,fetch(u).then(r=>{if(!r.ok)throw new Error(r.status+' '+u);return r.blob()}).catch(e=>{inen.delete(u);throw e})); return inen.get(u) };
let TB=null; const tablo=()=>TB||(TB=fetch(V+'tablo.json').then(r=>{if(!r.ok)throw new Error('tablo yok');return r.json()}).catch(e=>{TB=null;throw e}));
const kareU=i=>B1+'f_'+pad(i+1)+'.webp', al={ k:i=>indir(kareU(i)).then(b=>createImageBitmap(b,{premultiplyAlpha:'none'}).catch(()=>createImageBitmap(b))),   // BG: fotograf kareleri: ayni pikseller, ~3 kat hizli cozulur
  m:j=>indir(V+'m_'+pad(j>>1,2)+'.webp').then(b=>coz(b,j&1)), p:j=>indir(V+'p_'+pad(j)+'.webp').then(coz),
  z:j=>{const q=j-76; return indir(V+'z_'+pad(q>>2,2)+'.webp').then(b=>createImageBitmap(b,(q&1)*960,(q>>1&1)*540,960,540,{colorSpaceConversion:'none',premultiplyAlpha:'none'}))} };   // z: ara kareler icin derinlik, dosya basina dort poz
const coz=(b,y)=>y!==undefined?createImageBitmap(b,0,y*1008,2560,1008):createImageBitmap(b,{colorSpaceConversion:'none',premultiplyAlpha:'none'}).catch(()=>createImageBitmap(b));
const havuz={k:new Map(),m:new Map(),p:new Map(),z:new Map()}, yolda=new Set(), hata=new Map();
const at=(h,i)=>{const b=h.get(i);h.delete(i);[].concat(b&&b.im||b||[]).forEach(x=>x&&x.close&&x.close())};
function yukle(tur,i){ const h=havuz[tur],a=tur+i; if(h.has(i)||yolda.has(a)||(hata.get(a)||0)>2) return; yolda.add(a);
  const is=tur==='p'?al.p(i).then(im=>({im,z:derinlikOku(im)})):al[tur](i);
  is.then(x=>{yolda.delete(a);h.set(i,x);uyan()}).catch(()=>{yolda.delete(a);hata.set(a,(hata.get(a)||0)+1)}); }
const DW=192,DH=108,dcv=document.createElement('canvas');dcv.width=DW;dcv.height=DH;const dcx=dcv.getContext('2d',{willReadFrequently:true});
function derinlikOku(im){ const w=im.width*.3,h=im.height/2; dcx.drawImage(im,w,h,w,h,0,0,DW,DH); const q=dcx.getImageData(0,0,DW,DH).data,o=new Uint8Array(DW*DH); for(let i=0;i<o.length;i++)o[i]=q[i*4]; return o }
const maskeli=i=>i<ANA&&pozOf(i)<=KP&&(i<60||i>140);
const hazir=i=>havuz.k.has(i)&&(!maskeli(i)||!S||havuz.m.has(pozOf(i)));
function pencere(c,yon,hizli,ileri){ const A=ileri||(kucuk.matches?6:10),B=kucuk.matches?3:5,a=yon>=0?A:B,b=yon>=0?B:A,lo=Math.max(0,Math.floor(c)-b),hi=Math.min(KARE-1,Math.ceil(c)+a),L=[]; for(let i=lo;i<=hi;i++)L.push(i); L.sort((x,y)=>Math.abs(x-c)-Math.abs(y-c)); [...new Set(L.map(es))].forEach(i=>{yukle('k',i);if(maskeli(i)&&S)yukle('m',pozOf(i)); if(i>=ANA&&S&&S.araOlur())yukle('z',pozOf(i))}); havuz.z.forEach((_,j)=>{if(j<pozOf(lo)-3||j>pozOf(hi)+3)at(havuz.z,j)});
  havuz.k.forEach((_,i)=>{if((i<lo-3||i>hi+3)&&i!==S?.S.kare)at(havuz.k,i)}); const j=pozOf(Math.round(c)); havuz.m.forEach((_,i)=>{if(Math.abs(i-j)>14)at(havuz.m,i)});
  if(S&&!hizli) (j>75?[0,2,4,-2]:[0,2,-2]).forEach(q=>yukle('p',pj(pozOf(clamp(Math.round(c)+q*yon,0,KARE-1))))); havuz.p.forEach((_,i)=>{if(Math.abs(i-j)>5)at(havuz.p,i)}); }
function onden(){ if(navigator.connection&&navigator.connection.saveData) return; const s=[]; for(const k of [8,4,2,1]) for(let i=0;i<KARE;i+=k) if(!s.includes(es(i))) s.push(es(i)); const sonra=()=>{const i=s.shift(); if(i!==undefined) indir(kareU(i)).catch(()=>{}).then(sonra)}; for(let k=0;k<4;k++) sonra(); }

/* ---- sahne ---- */
let S=null,c2=null,yaziH=.2,yaziHazir=false,kayip=false;
function kur(){ S=window.BGSahne?BGSahne(canvas,{havuz:[-7.7,6.7,-10.7,-7.1],az:kucuk.matches}):null;
  if(!S){ const y=canvas.cloneNode(); canvas.replaceWith(y); canvas=y; c2=canvas.getContext('2d',{alpha:false}); root.classList.add('bg-2b'); return }
  canvas.addEventListener('webglcontextlost',e=>{e.preventDefault();kayip=true}); canvas.addEventListener('webglcontextrestored',()=>{kayip=false;kur();boyut();uyan()});
  tablo().then(t=>S.cizgiYukle({...t})).then(uyan).catch(()=>{ilk.bitti=true;uyan()});
  const f='"Archivo BG"'; (document.fonts?document.fonts.load('800 100px '+f,YAZI):Promise.resolve()).catch(()=>{}).then(()=>{yaziH=S.yazi(YAZI,f+',Archivo,"Space Grotesk",Arial,sans-serif');yaziHazir=true;uyan()}); }
let W=1,H=1,dpr=1,kutu=[0,0,1,1],kalite=1;
function boyut(){ const r=stage.getBoundingClientRect(); dpr=Math.min(devicePixelRatio||1,2)*kalite; const w=Math.max(2,Math.round(r.width*dpr)),h=Math.max(2,Math.round(r.height*dpr)); W=r.width;H=r.height; if(S)S.boyut(w,h);else if(canvas.width!==w||canvas.height!==h){canvas.width=w;canvas.height=h}
  const dik=W/H<1.05,k=dik?Math.min(H/9*16,W*1.62):Math.max(W,H/9*16),kh=k*9/16; kutu=[(W-k)*(dik?.62:.5)/W,(H-kh)*(dik?.44:.5)/H,k/W,kh/H]; root.classList.toggle('bg-dik',dik); cizilen=''; uyan(); }

/* ---- fare ve fener ---- */
let mx=0,my=0,tx=0,ty=0,ust=false,pI=0; const fener=[2,-9,1.5]; let fenerIlk=true;
stage.addEventListener('pointermove',e=>{ if(e.pointerType==='touch')return; const r=stage.getBoundingClientRect(); mx=(e.clientX-r.left)/r.width*2-1; my=(e.clientY-r.top)/r.height*2-1; ust=true; uyan() },{passive:true});
document.documentElement.addEventListener('pointerleave',()=>{ust=false;mx=my=0});
const halka=Array.from({length:6},()=>[0,0,-99,0]); let hS=0,hZ=0;
function vur(sx,sy,j,z8,K){ K=K||S.kamera(j); if(!K) return null; const u=clamp((sx-kutu[0])/kutu[2],0,.999),v=clamp((sy-kutu[1])/kutu[3],0,.999); const I=[0,1,2].map(q=>K.F[q]+K.R[q]*(u-.5)/K.f+K.U[q]*((.5-v)*.5625+K.s)/K.f); let s=z8[((v*DH)|0)*DW+((u*DW)|0)]/255; s*=s; const y=S.yakin(j); let z=1/(s*(1/y-1/400)+1/400); if(z>70)z=j<76?36:8; const P=q=>K.P.map((p,n)=>p+I[n]*q), ks=(-.09-K.P[2])/I[2], h=ks>0?P(ks):null; const g=j<76?1.5:Math.min(1.1,z*.3); return {p:P(Math.max(z-g,.6)),su:h&&h[0]>-7.6&&h[0]<6.6&&h[1]>-10.6&&h[1]<-7.2&&Math.abs(z-ks)<1.6+ks*.03?h:null} }

/* ---- açılış ---- */
const ilk={t:0,bas:false,bitti:sakin.matches,dal:0,yk:0,ciz:0};
function acilis(dt,p){ if(ilk.bitti){ilk.ciz=ilk.dal=1;ilk.yk=1.4;return} if(!ilk.bas) return; const hz=p>.015?3.2:1; ilk.t+=dt*hz; ilk.ciz=clamp(ilk.t/2.5); const foto=S.S.kare>=0&&yaziHazir&&(uygun||ilk.t>9); if(ilk.t>2.35&&foto) ilk.dal=Math.min(1,ilk.dal+dt*hz/3.1); if(ilk.dal>.62) ilk.yk=Math.min(1.4,ilk.yk+dt*hz/1.35); if(ilk.dal>=1&&ilk.yk>=1.4) ilk.bitti=true; }

/* ---- döngü ---- */
let raf=0,son=0,kay=0,cur=0,hedef=0,ilerleme=0,acik=false,gorunur=false,hizD=0,iz=0,ekV=0,cizilen='',uygun=false,T0=performance.now(),yavas=0,sayi=0;
const hizK=new Float32Array(15), HV=[0,1.6,1.2,1.2,1,1,1,1,1,1,.9,.8,.7,.8,.9];
function olc(){ const y=scrollY,t=root.getBoundingClientRect().top+y,sh=Math.max(1,stage.offsetHeight||innerHeight),d=Math.max(1,space.offsetHeight-sh); if(y<t)root.classList.remove('is-exploded-pinned','is-exploded-pinned-end');else if(y<=t+d){root.classList.add('is-exploded-pinned');root.classList.remove('is-exploded-pinned-end')}else{root.classList.remove('is-exploded-pinned');root.classList.add('is-exploded-pinned-end')} return {p:clamp((y-t)/d),yakin:clamp(1-(t-y)/sh)} }
function tick(now){ raf=0; if(!acik) return; const dt=clamp((now-(son||now))/1000,.001,.1); son=now; const o=olc(); ilerleme=o.p; hedef=kareOf(o.p); if(hedef>ANA&&now-kay>150){ const n=BUYUK?1:2; hedef=Math.min(KARE-1,Math.round(hedef/n)*n) }   // durunca en yakin tam kareye oturur
  if(!ilk.bas&&o.yakin>.45&&S&&S.S.hazirCizgi) ilk.bas=true;
  const fark=hedef-cur, on=cur; if(sakin.matches||Math.abs(fark)<.004) cur=hedef; else cur+=fark*(1-Math.exp(-10*dt)); const v=(cur-on)/dt; hizD+=(v-hizD)*(1-Math.exp(-9*dt));
  acilis(dt,o.p); const gk=S&&S.S.kare>=0?S.S.kare:-1, geri=gk>=0&&Math.abs(cur-gk)>2;   // BG: sahne geride kaldiysa ekrandaki kareden ileriye dogru yukle
  pencere(geri?clamp(gk+Math.sign(cur-gk)*2,0,KARE-1):cur,geri?Math.sign(cur-gk):(fark>=0?1:-1),Math.abs(hizD)>26,geri&&!kucuk.matches?18:0); ciz(now,dt); arayuz(now);
  if(S?gorunur&&!sakin.matches||cur!==hedef||yolda.size||!ilk.bitti:cur!==hedef||yolda.size) uyan(); else son=0; }
function uyan(){ if(!raf&&acik) raf=requestAnimationFrame(tick) }
function enYakin(i){ if(hazir(i)) return i; let b=-1,d=1e9; havuz.k.forEach((_,k)=>{const q=Math.abs(k-i);if(q<d&&hazir(k)){d=q;b=k}}); return b }
function ciz(now,dt){ const n=BUYUK?1:2, ia=Math.min(es(clamp(Math.floor(cur),0,KARE-1)),KARE-1-n), ara=S&&!kayip&&ia>=ANA&&!(S.S.kare>=0&&Math.abs(ia-S.S.kare)>2*n)&&S.araOlur()&&havuz.z.has(pozOf(ia))&&havuz.z.has(pozOf(ia+n))&&havuz.k.has(ia)&&havuz.k.has(ia+n)&&(havuz.p.has(pj(pozOf(ia)))||S.S.ek===pj(pozOf(ia)));   // ara: içeri girişte iki kare arası hesaplanır
  const i0=es(clamp(Math.round(cur),0,KARE-1)); let i;
  { const sk=S&&S.S.kare>=0?S.S.kare:-1, g=sk<0?0:i0-sk, ag=Math.abs(g);   // BG: film gibi: kare atlamadan sirayla ilerler, sonraki hazir degilse bekler; cok geride kalinca kucuk adimla yetisir
    if(ara) i=ia; else if(sk>=0&&ag>n&&ag<=160){ const st=ag<=40?n:Math.ceil(ag/40)*n; i=sk; for(let q=Math.min(st,ag);q>=n;q-=n){ const c=es(sk+Math.sign(g)*q); if(hazir(c)){i=c;break} } } else i=enYakin(i0); }
  const t=(now-T0)/1000, ak=clamp((cur-ia)/n);
  if(!S){ if(i<0)return; const a=i+':'+canvas.width+'x'+canvas.height; if(a===cizilen)return; cizilen=a; c2.fillStyle='#030303';c2.fillRect(0,0,canvas.width,canvas.height);c2.imageSmoothingQuality='high';c2.drawImage(havuz.k.get(i),kutu[0]*canvas.width,kutu[1]*canvas.height,kutu[2]*canvas.width,kutu[3]*canvas.height);return }
  if(kayip) return; S.S.n=0;   // BG: kare basina tek buyuk doku yuklemesi; maske ve fener verisi bir poz geriden gelebilir
  if(ara) S.cift(ia,havuz.k.get(ia),havuz.z.get(pozOf(ia)),ia+n,havuz.k.get(ia+n),havuz.z.get(pozOf(ia+n)));
  else if(i>=0&&S.S.kare!==i) S.koy('kare',havuz.k.get(i),i); const ik=S.S.kare<0?0:S.S.kare, j=pozOf(ik); const yak=(x)=>x>=0&&Math.abs(x-j)<=1; if(i>=0&&maskeli(ik)&&S.S.mat!==j&&havuz.m.has(j)&&(S.S.n<1||!yak(S.S.mat))) S.koy('mat',havuz.m.get(j),j);
  const jp=pj(j);
  const pv=havuz.p.get(jp); if(pv&&S.S.ek!==jp&&(S.S.n<1||S.S.ek<0)){ S.koy('ek',pv.im,jp) } const uy=S.S.ek>=0&&Math.abs(S.S.ek-j)<=1&&(S.S.ek<76)===(j<76); uygun=uy; if(!uy) ekV=0; else ekV+=(1-ekV)*(1-Math.exp(-7*dt));
  const K=ara?S.arasi(j,pozOf(ia+n),ak):null;
  const bant=ilk.bitti&&ik<100?mix(-.42,1.42,clamp((cur/(ANA-1)-.30)/.17)):-9; const p=ik/(ANA-1), gece=ik>=ANA?1:ss(.40,.82,p), ic=j>=76;
  // fare: yavaşça izler; dokunmatikte fener kendi dolaşır
  tx+=((sakin.matches?0:mx+Math.sin(t*.33)*.10)-tx)*(1-Math.exp(-3.4*dt)); ty+=((sakin.matches?0:my+Math.cos(t*.27)*.08)-ty)*(1-Math.exp(-3.4*dt));
  let sx=(mx+1)/2,sy=(my+1)/2,yan=ust; if(!ince.matches&&!sakin.matches){ yan=gece>.25; sx=.5+.34*Math.sin(t*.42); sy=kutu[1]+kutu[3]*(.62+.13*Math.sin(t*.67+1)) }
  if(uy&&havuz.p.has(S.S.ek)){ const h=vur(sx,sy,S.S.ek,havuz.p.get(S.S.ek).z,K); if(h){ const k=fenerIlk?1:1-Math.exp(-9*dt); fenerIlk=false; for(let q=0;q<3;q++) fener[q]+=(h.p[q]-fener[q])*k; if(now-hZ>(h.su&&yan?190:2300)&&ilk.bitti&&!ic){ hZ=now; const w=h.su&&yan; halka[hS++%6]=w?[h.su[0],h.su[1],t,1]:[mix(-7,6,Math.random()),mix(-10.2,-7.6,Math.random()),t,.45] } } }
  pI+=((yan&&ilk.bitti?(ic?.16:.55+.22*gece):0)-pI)*(1-Math.exp(-4*dt)); 
  // çizgi izi: hareket eden katman tel kafesini yakar
  const g=Math.min(1,Math.abs(hizD)/34); iz+=(g-iz)*(1-Math.exp(-(g>iz?14:2.6)*dt)); if(iz<.004) iz=0; for(let k=0;k<15;k++){ let q=0; if(j<76){ const a=S.kaydir(Math.max(0,j-1),k),b=S.kaydir(Math.min(75,j+1),k); q=clamp(Math.hypot(a[0]-b[0],a[1]-b[1])/.30)*HV[k] } hizK[k]+=(q-hizK[k])*(1-Math.exp(-5*dt)) }
  // dev yazı: kendi yeri, batışı, gece yeniden doğuşu
  const vl=clamp(-kutu[0]/kutu[2]),vr=clamp((1-kutu[0])/kutu[2]),vw=vr-vl,vt=clamp(-kutu[1]/kutu[3]); const yw=vw*(root.classList.contains('bg-dik')?.94:.90),yh=yw*yaziH*16/9; const ub=Math.max(.365,vt+(66+18)/H/kutu[3]+yh), yB=[vl+(vw-yw)/2,ub-yh,yw,yh];
  let yo=0,yy=0,yr=[.955,.925,.885]; if(ik<60){ const b=ss(5,34,ik); yo=1-ss(22,37,ik); yy=b*1.15 } else if(ik>140){ const n=ik-ANA+1, b=1-ss(158,186,ik); yo=ss(150,168,ik)*(n>0?0:1); yy=b*1.05; yr=[1.0,.90,.77]; if(GIR){ const s=(ilerleme*TOP-VH.ana)/VH.bek; const c=ss(.55,1,s); yo*=1-c; yy+=c*.5 } }
  if(!(S.S.mat===j||(S.S.mat>=0&&Math.abs(S.S.mat-j)<=1))) yo=0; root.classList.toggle('bg-yazi',ik<60?yo>.04:p>.70);
  const fK=.10*(ic?S.yakin(j)/11*.62:1)*(ilk.dal>0||S.S.ek>=0?ekV:1);
  S.ciz({j,K,kaba:kalite<.9,ara:ara?{a:j,b:pozOf(ia+n),k:ss(.25,.75,ak)}:null,t,kutu,bant,fare:[tx*fK,ty*fK*.55],acil:S.S.kare<0?0:ilk.dal**1.5,ciz:ilk.ciz<1?ilk.ciz:1,dalga:ilk.bitti?70:ilk.dal**1.5*50-1.5,iz:ilk.bitti?iz*(ic?1-ss(76,88,j):1):0,hiz:hizK,kal:Math.max(1,1.15*dpr),fener,fenerI:pI*ekV*(ilk.bitti?1:0),yaziO:yaziHazir?yo:0,yaziY:yy,yaziK:ilk.bitti?1.4:ilk.yk,yaziB:yB,yaziR:yr,gece:gece*ekV*(ilk.bitti?1:0)*(ic?1-ss(76,96,j):1),ekVar:uy?1:0,matVar:yak(S.S.mat)?1:0,sol:1,suVar:ic&&j>112?0:1,halka:halka.flat()});
  // yavaş ekran kartında çözünürlük bir kademe iner
  if(document.hasFocus()&&dt<.05&&++sayi>30){ yavas+=((dt>.030?1:0)-yavas)*.02; if(yavas>.85&&kalite>.62){ kalite*=.8; yavas=0; sayi=0; boyut() } } }
function arayuz(){ const p=clamp(cur/(ANA-1)), n=cur-ANA+1, q=clamp(ilerleme); if(PR)PR.style.transform='scaleX('+q.toFixed(4)+')'; if(PC)PC.textContent=String(Math.round(q*100)).padStart(2,'0')+'%'; if(FL)FL.textContent=pad(Math.round(cur)+1)+' / '+KARE; evreYaz(n>GIR*.42&&GIR?5:Math.min(4,Math.floor(clamp(p,0,.9999)*5)),false);
  root.classList.toggle('bg-basladi',ilk.bitti||ilk.dal>.72); root.classList.toggle('bg-kaydi',cur>3); const gen=W/H>=1.05;
  ETIKET.forEach((e,i)=>{ const k=gen?ss(e.a,e.a+.07,p)*(1-ss(.59,.65,p))*(n>0?0:1):0,d=etk[i]; if(k<=0){ if(d.style.visibility!=='hidden') d.style.visibility='hidden'; return } const x=(kutu[0]+e.x*kutu[2])*W,y=(kutu[1]+e.y*kutu[3])*H,sag=W-Math.max(24,(W-Math.min(1380,W*.9))/2); d.style.cssText=`visibility:${y<84||y>H-70?'hidden':'visible'};left:${x.toFixed(1)}px;top:${y.toFixed(1)}px;width:${Math.max(150,sag-x).toFixed(1)}px;--k:${k.toFixed(3)}`; }); }

/* ---- başlat ---- */
function baslat(){ if(acik) return; acik=true; kur(); boyut(); yukle('k',0); if(S){yukle('m',0);yukle('p',0)} setTimeout(onden,1800); uyan() }
new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){baslat();uyan()}}),{rootMargin:'1400px 0px'}).observe(root);
new IntersectionObserver(es=>es.forEach(e=>{gorunur=e.isIntersecting;uyan()})).observe(stage);
addEventListener('scroll',()=>{kay=performance.now();uyan()},{passive:true}); addEventListener('resize',()=>acik&&boyut(),{passive:true}); addEventListener('bg:languagechange',dil); document.addEventListener('visibilitychange',()=>{son=0;if(!document.hidden)uyan()});
root.bgDurum=()=>({cur,ara:S&&S.S.kare2,kare:S&&S.S.kare,ek:S&&S.S.ek,ilk:{...ilk},dpr,kalite}); dil(); evreYaz(0,true);
})();
