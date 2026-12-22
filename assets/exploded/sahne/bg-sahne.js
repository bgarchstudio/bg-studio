/* BG Studio: "Yapının Katmanları" sahnesi, WebGL2.
   Kareler Blender'da hesaplandı; çizgi modeli, dev yazı, fener, su halkaları ve ateş böcekleri tarayıcıda canlı çizilir. */
(function(){
'use strict';
const NL=15, POZ=76;
const clamp=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)), mix=(a,b,t)=>a+(b-a)*t, ss=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x)};


const VS=`#version 300 es
in vec2 p; out vec2 v; void main(){ v=p*.5+.5; gl_Position=vec4(p,0.,1.); }`;

/* ortak: kamera, derinlik, gürültü */
const ORTAK=`
uniform vec4 kutu;            // goruntunun ekrandaki yeri: x,y,w,h (0..1, sol ust)
uniform vec3 kP,kR,kU,kF; uniform vec2 kL; // kamera, (odak/36, kaydirma)
uniform vec2 fare; uniform float t,yk0;
uniform float bant; float perde(float x,float y){ float d=(x+(.5-y)*.10-bant)/.20; return smoothstep(-1.,-.88,d)*(1.-smoothstep(.94,1.,d)); }
float cozZ(float s){ s*=s; return 1./(s*(1./yk0-1./400.)+1./400.); }
float h1(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453); }
float n2(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y); }
float fb(vec2 p){ return n2(p)*.55+n2(p*2.1+7.)*.3+n2(p*4.3+3.)*.15; }
vec3 isin(vec2 u){ return kF+kR*((u.x-.5)/kL.x)+kU*(((.5-u.y)*.5625+kL.y)/kL.x); } // ileri bileseni 1
vec2 kay(float z){ return fare*(1./z-1./38.); }
uniform vec3 cE[4]; uniform vec2 lE;              // derinlik karesinin kamerasi: yer, sag, ust, ileri
vec2 izd(vec3 P,vec3 c[4],vec2 l){ vec3 w=P-c[0]; float z=max(dot(w,c[3]),.05); return vec2(.5+l.x*dot(w,c[1])/z,.5-(l.x*dot(w,c[2])/z-l.y)/.5625); }`;

const FS=`#version 300 es
precision highp float; precision highp sampler2D;
in vec2 v; out vec4 o; ${ORTAK}
uniform sampler2D kare,kare2,ek,mat,yazi,cizgi,isilti; uniform float araV,araK,karK; uniform vec3 cA[4],cB[4]; uniform vec2 lA,lB; uniform sampler2D zA,zB; // ara kare: iki komsu kare yeni bakis noktasina tasinir
uniform float acil,kos,yaziO,yaziY,yaziK,gece,fenerI,ekVar,matVar,cizI,sol,suVar; uniform vec3 fener; uniform vec4 yaziB; uniform vec4 halka[6]; uniform vec3 yaziR; uniform vec2 pxl;
vec4 katman(vec2 u){ u=clamp(u,.001,.999); vec2 a=u*vec2(.3,.5); return vec4(texture(ek,a).r,texture(ek,a+vec2(.3,0.)).r,texture(ek,a+vec2(0.,.5)).r,texture(ek,a+vec2(.3,.5)).r); }
float dz(vec2 u){ return cozZ(texture(ek,clamp(u,.001,.999)*vec2(.3,.5)+vec2(.3,.5)).r); }
void main(){
  vec2 s=vec2(v.x,1.-v.y), u0=(s-kutu.xy)/kutu.zw;
  float ic=step(0.,u0.x)*step(u0.x,1.)*step(0.,u0.y)*step(u0.y,1.);
  if(kutu.w<.98) ic*=smoothstep(0.,.09,u0.y)*smoothstep(1.,.88,u0.y);
  vec2 u=u0; vec3 P=vec3(0.,500.,0.); vec3 N=vec3(0,0,1); float z=400.;
  vec2 ue=u;                    // veri dokusundaki yer
  float w=araK; vec2 a2=u0,b2=u0;
  if(araV>.5){                  // iki agdan hangisi: ikisi de goruyorsa karisir, biri goruyorsa o, celisirse ondeki
    vec2 a=texelFetch(zA,ivec2(gl_FragCoord.xy),0).rg,b=texelFetch(zB,ivec2(gl_FragCoord.xy),0).rg; bool A1=a.g>.5,B1=b.g>.5;
    if(A1&&B1){ float r=b.r/a.r; w=mix(w,r<1.?smoothstep(0.,.3,w):smoothstep(.7,1.,w),smoothstep(.04,.10,abs(1.-r))); }
    else if(A1) w=0.; else if(B1) w=1.; else w=a.r<=0.?1.:b.r<=0.?0.:a.r>b.r?0.:1.;
    float za=a.r>0.?a.r:b.r>0.?b.r:30.,zb=b.r>0.?b.r:za; a2=izd(kP+isin(u0-kay(za)*ekVar)*za,cA,lA); b2=izd(kP+isin(u0-kay(zb)*ekVar)*zb,cB,lB);
    z=w<.5?za:zb; u=u0-kay(z)*ekVar; P=kP+isin(u)*z; ue=izd(P,cE,lE); N=normalize(katman(ue).rgb*2.-1.+1e-4);
  } else if(ekVar>.01){
    for(int i=0;i<2;i++) u=u0-kay(dz(u))*ekVar;
    vec4 q=katman(u); z=cozZ(q.a); N=normalize(q.rgb*2.-1.+1e-4); P=kP+isin(u)*z; ue=u;
  }
  // havuz: isin su duzlemiyle kesisir, halkalar kareyi kirar
  vec3 I=isin(u); float ks=(-.09-kP.z)/I.z; vec2 S=kP.xy+I.xy*ks; float su=0.; vec2 kir=vec2(0.);
  if(suVar>.5&&ks>0.){ su=step(-9.9,S.x)*step(S.x,HX1)*step(HY0,S.y)*step(S.y,HY1)*step(abs(z-ks),1.6+ks*.03);
    if(su>0.) for(int i=0;i<6;i++){ float a=t-halka[i].z; if(a<0.||a>3.2) continue; vec2 d=S-halka[i].xy; float r=length(d); float w=sin(r*13.-a*17.)*exp(-pow((r-a*1.25)*2.6,2.))*exp(-a*1.1)*halka[i].w; kir+=d/max(r,.05)*w; } }
  vec2 kr=vec2(kir.x,kir.y*.45)*.0075; vec3 c;
  if(araV>.5) c=mix(texture(kare,clamp(a2+kr,.0005,.9995)).rgb,texture(kare2,clamp(b2+kr,.0005,.9995)).rgb,w);
  else { vec2 q=clamp(u+kr,.0005,.9995); c=texture(kare,q).rgb; if(karK>.001) c=mix(c,texture(kare2,q).rgb,karK); }   // BG: komsu kareler arasi yumusak gecis
  c+=su*clamp(kir.x*.7+kir.y*.9,-.15,.6)*vec3(.55,.62,.66);
  // dev yazi: gok ile bina arasinda, kendi derinliginde
  if(yaziO>.001&&matVar>.5){
    vec2 y=(u0-fare*(-1./38.)*2.6-yaziB.xy)/yaziB.zw; y.y-=yaziY;
    if(y.x>0.&&y.x<1.&&y.y>0.&&y.y<1.){
      float w=texture(yazi,vec2(y.x,y.y)).r; float m=u.y<.70?texture(mat,vec2(u.x,u.y/.70)).r:1.; m=smoothstep(.02,.98,m);
      float e=y.x*.45+(1.-y.y)*.55+(fb(y*vec2(26.,9.))-.5)*.10; float a=smoothstep(yaziK-.012,yaziK-.05,e); float kz=smoothstep(yaziK-.17,yaziK-.03,e)*step(yaziK,1.25);
      vec3 yc=yaziR+vec3(1.,.42,.12)*kz*1.3; float k=w*a*(1.-m)*yaziO; c=mix(c,yc,k); }
  }
  // fener: farenin degdigi yerden cevresini aydinlatir
  if(fenerI>.002&&ekVar>.5&&z<140.){ vec3 l=fener-P; float d2=dot(l,l); float nl=max(dot(N,l)/sqrt(d2+1e-3),0.); vec3 A=texture(ek,clamp(ue,.001,.999)*vec2(.4,.66667)+vec2(.6,0.)).rgb; A*=A; vec3 L=vec3(1.,.60,.30)*fenerI*(.30+.70*nl)*10.5/(1.+d2*.24); vec3 b=c*c; b+=(A+.012)*L*(1.-.45*b); b=b/(1.+max(b-.72,0.)*.9); c=sqrt(clamp(b,0.,1.4)); }
  // isik dalgasi: cizgi modelden fotografa
  float r=1.;
  if(acil<.999){
    float uz=ekVar>.01?smoothstep(42.,75.,z):1.; float g=mix(min(length((P-vec3(2.,-9.,0.))*vec3(1.,1.,2.1)),46.)+(fb(P.xy*.55+P.z)-.5)*2.6,19.+max(0.,.52-u0.y)*40.+(fb(s*vec2(7.,5.))-.5)*7.,uz);
    float f=acil*50.-1.5-g; r=smoothstep(0.,mix(1.6,9.,uz),f); float k=smoothstep(-2.2,0.,f)*(1.-smoothstep(0.,3.4,f));
    vec3 koyu=mix(vec3(.016,.030,.040),vec3(.0,.002,.004),smoothstep(.16,.52,s.y)); float pr=dot(c,vec3(.33)); c=mix(koyu,c,r); c+=(1.-uz)*vec3(1.,.52,.22)*(k*k*(.10+pr*.95)+exp(-pow((f-.7)*1.5,2.))*(.35+pr*.8));
  }
  // rontgen perdesi: gectigi yerde yapi cizgiye doner
  if(bant>-.4&&bant<1.4){ float q=perde(s.x,s.y), e=(s.x+(.5-s.y)*.10-bant)/.20; vec3 k0=mix(vec3(.018,.034,.046),vec3(.002,.005,.008),smoothstep(.1,.6,s.y)); c=mix(c,k0+c*vec3(.05,.045,.04),q); c+=vec3(1.,.66,.36)*(exp(-pow((e-.97)*26.,2.))*.85+exp(-pow((e-.97)*5.,2.))*.12+exp(-pow((e+.94)*18.,2.))*.10); }
  c=mix(vec3(.012),c,ic);
  if(cizI>.001){ vec3 q=texture(cizgi,v).rgb, b=texture(isilti,v).rgb; vec3 e=(1.-exp(-q*.95))*vec3(.98,.95,.92)+(1.-exp(-b*b*1.5))*vec3(.42,.36,.31); e*=cizI; c=c+e*(1.-.55*clamp(c,0.,1.)); }
  c*=sol; c+=(h1(gl_FragCoord.xy+fract(t)*61.)-.5)/255.; o=vec4(c,1.);
}`;

/* ara kare: komşu karenin derinliği ağ olur, yeni bakış noktasından çizilir; çıktı: o noktadaki derinlik ve geçerlilik */
const ZV=`#version 300 es
precision highp float; precision highp sampler2D; ${ORTAK}
uniform sampler2D zk; uniform float zy,ekVar; uniform int adim; uniform vec3 cS[4]; uniform vec2 lS; out float g,zt; out vec2 tx;
void main(){ ivec2 n=textureSize(zk,0),q=min(ivec2(gl_VertexID>>1,gl_InstanceID+(gl_VertexID&1))*adim,n-1); vec2 h=texelFetch(zk,q,0).rg; float s=(h.r*65280.+h.g*255.)/65535.; s*=s; g=1./(s*(1./zy-1./400.)+1./400.); tx=vec2(q);
  vec2 k=(tx+.5)/vec2(n); if(q.x==0)k.x=0.; if(q.y==0)k.y=0.; if(q.x==n.x-1)k.x=1.; if(q.y==n.y-1)k.y=1.;
  vec3 w=cS[0]+(cS[3]+cS[1]*((k.x-.5)/lS.x)+cS[2]*(((.5-k.y)*.5625+lS.y)/lS.x))*g-kP; zt=dot(w,kF); vec2 f=fare*(1.-zt/38.)*ekVar;
  gl_Position=vec4(zt*(2.*kutu.x+kutu.z-1.)+2.*kutu.z*(kL.x*dot(w,kR)+f.x), zt*(1.-2.*(kutu.y+kutu.w*(.5+kL.y/.5625)))+2.*kutu.w*(kL.x*dot(w,kU)/.5625-f.y), zt*1.00005-.08, zt); }`;
const ZF=`#version 300 es
precision highp float; in float g,zt; in vec2 tx; out vec4 o;
void main(){ vec2 a=dFdx(tx),b=dFdy(tx); float p=dFdx(g),q=dFdy(g),D=a.x*b.y-a.y*b.x; vec2 e=abs(vec2(p*b.y-q*a.y,q*a.x-p*b.x))/max(abs(D),1e-9); o=vec4(zt,max(e.x,e.y)<.06*g?1.:0.,0.,1.); }`;

/* çizgiler: ekranda sabit kalınlıkta, uçtan uca büyüyen parçalar */
const CV=`#version 300 es
precision highp float; ${ORTAK}
in vec2 p; in vec3 a,b; in vec2 m; uniform vec2 kat[15]; uniform float hiz[15]; uniform vec2 ekr; uniform float kal,ciz,dalga,iz,fenerI,oran; uniform vec3 fener; out float g; out vec3 renk; out float kn; out vec3 rb;
void main(){
  int k=int(m.x+.5); vec3 q=vec3(0.,kat[k]); vec3 A=a/400.+q,B=b/400.+q; float s=h1(a.xy*.013+b.yz*.017+m.y);
  float yuk=clamp((A.z+B.z)*.5/9.,0.,1.); float bas=m.y>3.5?length((A.xy+B.xy)*.5-vec2(1.,-6.))/95.*.55:.10+yuk*.52+s*.16;
  float bu=clamp((ciz-bas)/.20,0.,1.); bu=bu*bu*(3.-2.*bu); B=mix(A,B,bu);
  vec3 va=A-kP,vb=B-kP; float za=dot(va,kF),zb=dot(vb,kF); float yk=.6; if(za<yk&&zb<yk){ gl_Position=vec4(2.,2.,2.,1.); return; }
  if(za<yk){ A=mix(B,A,(zb-yk)/(zb-za)); va=A-kP; za=yk; } if(zb<yk){ B=mix(A,B,(za-yk)/(za-zb)); vb=B-kP; zb=yk; }
  vec2 ua=vec2(.5+kL.x*dot(va,kR)/za,.5-(kL.x*dot(va,kU)/za-kL.y)/.5625), ub=vec2(.5+kL.x*dot(vb,kR)/zb,.5-(kL.x*dot(vb,kU)/zb-kL.y)/.5625);
  ua+=kay(za); ub+=kay(zb);
  vec2 sa=(kutu.xy+ua*kutu.zw)*2.-1., sb=(kutu.xy+ub*kutu.zw)*2.-1.; sa.y=-sa.y; sb.y=-sb.y;
  vec2 d=(sb-sa)*ekr; float L=length(d); d=L>1e-4?d/L:vec2(1.,0.); vec2 n=vec2(-d.y,d.x); float z=mix(za,zb,p.x);
  kn=max(kal*mix(1.15,.8,smoothstep(20.,60.,z)),1.); float w=kn+1.5; vec2 c=mix(sa,sb,p.x)+(d*(p.x*2.-1.)*.5*w+n*p.y*w)/ekr; g=p.y*w; gl_Position=vec4(c,0.,1.);
  vec3 O=mix(A,B,p.x); float D=length((O-vec3(2.,-9.,0.))*vec3(1.,1.,2.1)); float on=1.-smoothstep(-1.,5.,dalga-min(D,46.));
  float uc=smoothstep(.0,.25,bu)*(1.+2.2*(1.-smoothstep(.75,1.,bu))*p.x); float I=on*uc*(m.y>3.5?.20:m.y>.5&&m.y<1.5?.36:m.y>2.5?.85:.72)*(m.y>3.5?mix(1.,.3,smoothstep(35.,95.,z)):mix(1.,.30,smoothstep(29.,46.,z)));
  I=max(I,iz*hiz[k]*(m.y>3.5?0.:.75)*(.55+.45*s)); 
  rb=vec3(1.,.86,.76)*(m.y>3.5?.20:m.y>.5&&m.y<1.5?.36:.74)*(m.y>3.5?mix(1.,.3,smoothstep(35.,95.,z)):mix(1.,.42,smoothstep(34.,56.,z)));
  float fd=dot(fener-O,fener-O); float fi=fenerI*exp(-fd*.11)*(m.y>3.5?.25:.8); I=max(I,fi*.55);
  renk=mix(vec3(1.,.86,.76),vec3(1.,.70,.42),clamp(fi*1.5+iz*hiz[k],0.,1.))*I; g=I<.004&&(bant<-.4||bant>1.4)?99.:g;
}`;
const CF=`#version 300 es
precision highp float; ${ORTAK} in float g,kn; in vec3 renk,rb; uniform vec2 ekr; out vec4 o; void main(){ float a=clamp((kn*.5+.75-abs(g)),0.,1.); if(a<=0.) discard; vec2 s=gl_FragCoord.xy/ekr*.5; if(kutu.w<.98){ float y=1.-s.y; a*=smoothstep(kutu.y-.05,kutu.y+.02,y)*(1.-smoothstep(kutu.y+kutu.w-.03,kutu.y+kutu.w+.045,y)); } float q=bant>-.4&&bant<1.4?perde(s.x,1.-s.y):0.; o=vec4(max(renk,rb*q)*a,1.); }`;
const BF=`#version 300 es
precision highp float; in vec2 v; out vec4 o; uniform sampler2D k; uniform vec2 d; uniform float ilk; void main(){ vec3 c=vec3(0.); float w=0.; for(int i=-6;i<=6;i++){ float f=float(i),q=exp(-f*f/11.); c+=texture(k,v+d*f).rgb*q; w+=q; } o=vec4(c/w*(ilk>.5?1.35:1.),1.); }`;
/* ateş böcekleri */
const AV=`#version 300 es
precision highp float; precision highp sampler2D; ${ORTAK}
in vec3 a; in vec2 m; uniform sampler2D ek; uniform float gece,nb,ekVar,fenerI; uniform vec3 fener; out float b;
void main(){ vec3 P=a+vec3(sin(t*.5+m.x),cos(t*.42+m.x*1.7),sin(t*.7+m.x*2.3)*.45)*.9; vec3 d=fener-P; P+=d*min(fenerI,1.)*.7*exp(-dot(d,d)*.05)*(.6+.4*m.y); vec3 w=P-kP; float z=dot(w,kF); b=0.; gl_PointSize=1.; gl_Position=vec4(2.,2.,2.,1.); if(z<2.) return;
  vec2 u=vec2(.5+kL.x*dot(w,kR)/z,.5-(kL.x*dot(w,kU)/z-kL.y)/.5625); vec2 ue=izd(P,cE,lE); float dz=cozZ(texture(ek,clamp(ue,.001,.999)*vec2(.3,.5)+vec2(.3,.5)).r); if(dz<dot(P-cE[0],cE[3])-.8) return; u+=kay(z); vec2 s=(kutu.xy+u*kutu.zw)*2.-1.; gl_Position=vec4(s.x,-s.y,0.,1.); b=gece*pow(.5+.5*sin(t*(1.1+m.y*1.8)+m.x*3.),3.); gl_PointSize=clamp(nb/z,3.,44.); }`;
const AF=`#version 300 es
precision highp float; in float b; out vec4 o; void main(){ vec2 q=gl_PointCoord*2.-1.; float r=dot(q,q); if(r>1.) discard; float g=exp(-r*22.)*1.5+exp(-r*4.2)*.26*(1.-r); o=vec4(vec3(1.,.76,.36)*g*b,1.); }`;

window.BGSahne=function(cv,ayar){
  const gl=cv.getContext('webgl2',{alpha:false,antialias:false,powerPreference:'high-performance',desynchronized:false});
  if(!gl) return null;
  const HX0=ayar.havuz[0],HX1=ayar.havuz[1],HY0=ayar.havuz[2],HY1=ayar.havuz[3];
  const F=s=>s.replace(/-9\.9,S\.x/g,HX0.toFixed(2)+',S.x').replace(/HX1/g,HX1.toFixed(2)).replace(/HY0/g,HY0.toFixed(2)).replace(/HY1/g,HY1.toFixed(2));
  const prog=(v,f)=>{const p=gl.createProgram();for(const [t,s] of [[gl.VERTEX_SHADER,v],[gl.FRAGMENT_SHADER,F(f)]]){const h=gl.createShader(t);gl.shaderSource(h,s);gl.compileShader(h);if(!gl.getShaderParameter(h,gl.COMPILE_STATUS))throw new Error(gl.getShaderInfoLog(h));gl.attachShader(p,h)}gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw new Error(gl.getProgramInfoLog(p));
    const u={};for(let i=0;i<gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);i++){const n=gl.getActiveUniform(p,i).name.replace('[0]','');u[n]=gl.getUniformLocation(p,n)}return{p,u,a:n=>gl.getAttribLocation(p,n)}};
  let ana,ciz,bul,ab,ag,hdr=false; try{ana=prog(VS,FS);ciz=prog(CV,CF);bul=prog(VS,BF);ab=prog(AV,AF);ag=prog(ZV,ZF)}catch(e){console.error('BG sahne',e);return null}
  hdr=!!gl.getExtension('EXT_color_buffer_float')||!!gl.getExtension('EXT_color_buffer_half_float'); gl.getExtension('OES_texture_float_linear');
  const buf=(d,t=gl.ARRAY_BUFFER)=>{const b=gl.createBuffer();gl.bindBuffer(t,b);gl.bufferData(t,d,gl.STATIC_DRAW);return b};
  const dik=buf(new Float32Array([-1,-1,3,-1,-1,3])), vaoT=gl.createVertexArray(); gl.bindVertexArray(vaoT); gl.enableVertexAttribArray(ana.a('p')); gl.vertexAttribPointer(ana.a('p'),2,gl.FLOAT,false,0,0);
  const vaoB=gl.createVertexArray(); gl.bindVertexArray(vaoB); gl.bindBuffer(gl.ARRAY_BUFFER,dik); gl.enableVertexAttribArray(bul.a('p')); gl.vertexAttribPointer(bul.a('p'),2,gl.FLOAT,false,0,0);
  const tex=(f=gl.LINEAR)=>{const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,f);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array([0,0,0,255]));return t};
  const T={kare:tex(),kare2:tex(),zA:tex(gl.NEAREST),zB:tex(gl.NEAREST),ek:tex(),mat:tex(),yazi:tex(gl.LINEAR_MIPMAP_LINEAR),bos:tex()};
  const yuk=(t,im,mip)=>{gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE);const w=im.width,h=im.height;if(t._w===w&&t._h===h)gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,gl.RGBA,gl.UNSIGNED_BYTE,im);else{gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,im);t._w=w;t._h=h}if(mip)gl.generateMipmap(gl.TEXTURE_2D)};   // ayni boyutta yeniden ayirmadan yaz (BG: akicilik)
  const fbo=()=>({t:tex(),f:gl.createFramebuffer(),w:0,h:0}); const Fc=fbo(),F1=fbo(),F2=fbo(),ZA=fbo(),ZB=fbo(),vaoZ=gl.createVertexArray(),rbZ=gl.createRenderbuffer();
  const boyZ=(w,h)=>{ if(ZA.w===w&&ZA.h===h) return; gl.bindRenderbuffer(gl.RENDERBUFFER,rbZ); gl.renderbufferStorage(gl.RENDERBUFFER,gl.DEPTH_COMPONENT24,w,h); for(const f of [ZA,ZB]){ f.w=w;f.h=h; gl.bindTexture(gl.TEXTURE_2D,f.t); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.NEAREST); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.NEAREST); gl.texImage2D(gl.TEXTURE_2D,0,gl.RG16F,w,h,0,gl.RG,gl.HALF_FLOAT,null); gl.bindFramebuffer(gl.FRAMEBUFFER,f.f); gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,f.t,0); gl.framebufferRenderbuffer(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.RENDERBUFFER,rbZ) } };
  const boy=(f,w,h)=>{if(f.w===w&&f.h===h)return;f.w=w;f.h=h;gl.bindTexture(gl.TEXTURE_2D,f.t);if(hdr)gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA16F,w,h,0,gl.RGBA,gl.HALF_FLOAT,null);else gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,w,h,0,gl.RGBA,gl.UNSIGNED_BYTE,null);gl.bindFramebuffer(gl.FRAMEBUFFER,f.f);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,f.t,0)};
  // atesbocekleri
  const NA=ayar.az?60:150; {let s=21;const r=()=>(s=(s*16807)%2147483647)/2147483647;const d=new Float32Array(NA*5);for(let i=0;i<NA;i++)d.set([mix(-20,16,r()),mix(-20,-5.5,r()),mix(.25,3.4,r()*r()),r()*50,r()],i*5);T.va=gl.createVertexArray();gl.bindVertexArray(T.va);buf(d);const A=ab.a('a'),M=ab.a('m');gl.enableVertexAttribArray(A);gl.vertexAttribPointer(A,3,gl.FLOAT,false,20,0);gl.enableVertexAttribArray(M);gl.vertexAttribPointer(M,2,gl.FLOAT,false,20,12)}
  let zyak=null,NC=0,vaoC=null,cam=null,off=null,yakin=null,yaziOran=.2;
  const S={hazirCizgi:false,kare:-1,kare2:-1,ek:-1,mat:-1,W:1,H:1};
  const api={gl,S,
    async cizgiYukle(J){ if(!J.cizgi) throw new Error('çizgi verisi yok'); const B=Uint8Array.from(atob(J.cizgi),c=>c.charCodeAt(0)).buffer; J.cizgi=''; cam=J.cam;off=J.off;yakin=J.yakin; zyak=J.zyak||null; NC=B.byteLength/14; vaoC=gl.createVertexArray(); gl.bindVertexArray(vaoC);
      buf(new Float32Array([0,-1,1,-1,0,1,1,1])); let l=ciz.a('p'); gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0); buf(B); const at=(n,s,t,st,o)=>{const l=ciz.a(n);gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,s,t,false,st,o);gl.vertexAttribDivisor(l,1)}; at('a',3,gl.SHORT,12,0);at('b',3,gl.SHORT,12,6);at('m',2,gl.UNSIGNED_BYTE,2,NC*12); gl.bindVertexArray(null); S.hazirCizgi=true; },
    yazi(metin,font){ const c=document.createElement('canvas'),x=c.getContext('2d'),W=Math.min(ayar.az?2048:4096,gl.getParameter(gl.MAX_TEXTURE_SIZE)),s=1000; const hz=(x,s)=>{x.font='800 '+s+'px '+font;try{x.fontStretch='expanded'}catch(e){}try{x.letterSpacing=(-.045*s)+'px'}catch(e){}}; hz(x,s); const m=x.measureText(metin),w=m.actualBoundingBoxRight+m.actualBoundingBoxLeft,h=m.actualBoundingBoxAscent+m.actualBoundingBoxDescent,k=(W-16)/w; c.width=W;c.height=Math.ceil(h*k+16); hz(x,s*k); x.fillStyle='#000';x.fillRect(0,0,c.width,c.height);x.fillStyle='#fff';x.fillText(metin,8+m.actualBoundingBoxLeft*k,8+m.actualBoundingBoxAscent*k); yuk(T.yazi,c,true); yaziOran=c.height/c.width; return yaziOran; },
    koy(ad,im,i){ yuk(T[ad],im); S[ad]=i; S.n=(S.n||0)+1; },   // BG: bu karedeki yukleme sayisi
    araOlur(){ return hdr&&!!zyak },
    ikili(a,A,b,B){ if(S.kare!==a&&S.kare2===a||S.kare2!==b&&S.kare===b){ [T.kare,T.kare2]=[T.kare2,T.kare]; [T.zA,T.zB]=[T.zB,T.zA]; [S.kare,S.kare2]=[S.kare2,S.kare]; [S.zA,S.zB]=[S.zB,S.zA] } if(S.kare!==a)api.koy('kare',A,a); if(S.kare2!==b)api.koy('kare2',B,b); },   // BG: ana dizide iki komsu kare
    cift(a,A,zA,b,B,zB){ if(S.kare!==a&&S.kare2===a||S.kare2!==b&&S.kare===b){ [T.kare,T.kare2]=[T.kare2,T.kare]; [T.zA,T.zB]=[T.zB,T.zA]; [S.kare,S.kare2]=[S.kare2,S.kare]; [S.zA,S.zB]=[S.zB,S.zA] } if(S.kare!==a)api.koy('kare',A,a); if(S.kare2!==b)api.koy('kare2',B,b); if(S.zA!==a)api.koy('zA',zA,a); if(S.zB!==b)api.koy('zB',zB,b); },
    arasi(a,b,k){ const A=api.kamera(a),B=api.kamera(b),v=q=>A[q].map((x,i)=>mix(x,B[q][i],k)),n=v=>{const l=Math.hypot(...v);return v.map(x=>x/l)}; return {P:v('P'),R:n(v('R')),U:n(v('U')),F:n(v('F')),f:mix(A.f,B.f,k),s:mix(A.s,B.s,k)} },
    kamera(j){ const c=cam&&cam.slice(j*14,j*14+14); return c&&c.length?{P:c.slice(0,3),R:c.slice(3,6),U:c.slice(6,9),F:c.slice(9,12),f:c[12]/36,s:c[13]}:null },
    yakin(j){return yakin?yakin[j]:11}, kaydir(j,k){return off?[off[(j*NL+k)*2],off[(j*NL+k)*2+1]]:[0,0]}, poz(){return cam?cam.length/14:0},
    boyut(w,h){ if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h} S.W=w;S.H=h; },
    /* d: tek karelik durum */
    ciz(d){
      const K=d.K||api.kamera(d.j)||{P:[0,-30,2],R:[1,0,0],U:[0,0,1],F:[0,1,0],f:1,s:0}, W=S.W,H=S.H, ortak=p=>{const u=p.u;gl.uniform4fv(u.kutu,d.kutu);gl.uniform3fv(u.kP,K.P);gl.uniform3fv(u.kR,K.R);gl.uniform3fv(u.kU,K.U);gl.uniform3fv(u.kF,K.F);gl.uniform2f(u.kL,K.f,K.s);gl.uniform2f(u.fare,d.fare[0],d.fare[1]);gl.uniform1f(u.t,d.t);gl.uniform1f(u.bant,d.bant);gl.uniform1f(u.yk0,yakin?yakin[E]:11);kam(u.cE,u.lE,api.kamera(E)||K)}, E=S.ek<0?d.j:S.ek, kam=(c,l,k)=>{gl.uniform3fv(c,[...k.P,...k.R,...k.U,...k.F]);gl.uniform2f(l,k.f,k.s)};
      const cz=S.hazirCizgi&&(d.dalga<66||d.iz>.004||d.fenerI>.01||d.bant>-.4&&d.bant<1.4); gl.disable(gl.DEPTH_TEST);
      if(cz){ boy(Fc,W,H);const bw=Math.max(2,W>>2),bh=Math.max(2,H>>2);boy(F1,bw,bh);boy(F2,bw,bh);
        gl.bindFramebuffer(gl.FRAMEBUFFER,Fc.f);gl.viewport(0,0,W,H);gl.clearColor(0,0,0,1);gl.clear(gl.COLOR_BUFFER_BIT);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE);
        gl.useProgram(ciz.p);ortak(ciz);const u=ciz.u,o=[];for(let k=0;k<NL;k++)o.push(off[(d.j*NL+k)*2],off[(d.j*NL+k)*2+1]);gl.uniform2fv(u.kat,o);gl.uniform1fv(u.hiz,d.hiz);gl.uniform2f(u.ekr,W/2,H/2);gl.uniform1f(u.kal,d.kal);gl.uniform1f(u.ciz,d.ciz);gl.uniform1f(u.dalga,d.dalga);gl.uniform1f(u.iz,d.iz);gl.uniform1f(u.fenerI,d.fenerI);gl.uniform3fv(u.fener,d.fener);
        gl.bindVertexArray(vaoC);gl.drawArraysInstanced(gl.TRIANGLE_STRIP,0,4,NC);gl.disable(gl.BLEND);
        gl.useProgram(bul.p);gl.bindVertexArray(vaoB);gl.activeTexture(gl.TEXTURE0);gl.uniform1i(bul.u.k,0);gl.viewport(0,0,bw,bh);
        [[Fc,F1,1.6/bw,0,1],[F1,F2,0,1.6/bh,0],[F2,F1,3.4/bw,0,0],[F1,F2,0,3.4/bh,0]].forEach(([a,b,x,y,i])=>{gl.bindFramebuffer(gl.FRAMEBUFFER,b.f);gl.bindTexture(gl.TEXTURE_2D,a.t);gl.uniform2f(bul.u.d,x,y);gl.uniform1f(bul.u.ilk,i);gl.drawArrays(gl.TRIANGLES,0,3)}); }
      if(d.ara){ const kaba=ayar.az||d.kaba; boyZ(W,H); gl.useProgram(ag.p); ortak(ag); gl.uniform1f(ag.u.ekVar,d.ekVar); gl.uniform1i(ag.u.adim,kaba?2:1); gl.uniform1i(ag.u.zk,0); gl.activeTexture(gl.TEXTURE0); gl.bindVertexArray(vaoZ); gl.viewport(0,0,W,H); gl.enable(gl.DEPTH_TEST); gl.depthFunc(gl.LEQUAL); gl.clearColor(0,0,0,0); const nx=kaba?481:960,ny=kaba?271:540;
        for(const [f,t,j] of [[ZA,T.zA,d.ara.a],[ZB,T.zB,d.ara.b]]){ gl.bindFramebuffer(gl.FRAMEBUFFER,f.f); gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT); gl.bindTexture(gl.TEXTURE_2D,t); kam(ag.u.cS,ag.u.lS,api.kamera(j)); gl.uniform1f(ag.u.zy,zyak[j-POZ]); gl.drawArraysInstanced(gl.TRIANGLE_STRIP,0,nx*2,ny-1) } gl.disable(gl.DEPTH_TEST); }
      gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.viewport(0,0,W,H);gl.useProgram(ana.p);ortak(ana);const u=ana.u;
      [['kare',T.kare],['kare2',T.kare2],['zA',d.ara?ZA.t:T.bos],['zB',d.ara?ZB.t:T.bos],['ek',T.ek],['mat',T.mat],['yazi',T.yazi],['cizgi',cz?Fc.t:T.bos],['isilti',cz?F2.t:T.bos]].forEach(([n,t],i)=>{gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,t);gl.uniform1i(u[n],i)});
      gl.uniform1f(u.araV,d.ara?1:0);gl.uniform1f(u.araK,d.ara?d.ara.k:0);gl.uniform1f(u.karK,d.ara?0:(d.karK||0));if(d.ara){kam(u.cA,u.lA,api.kamera(d.ara.a));kam(u.cB,u.lB,api.kamera(d.ara.b))} gl.uniform1f(u.acil,d.acil);gl.uniform1f(u.yaziO,d.yaziO);gl.uniform1f(u.yaziY,d.yaziY);gl.uniform1f(u.yaziK,d.yaziK);gl.uniform4fv(u.yaziB,d.yaziB);gl.uniform3fv(u.yaziR,d.yaziR);gl.uniform1f(u.fenerI,d.fenerI);gl.uniform3fv(u.fener,d.fener);gl.uniform1f(u.ekVar,d.ekVar);gl.uniform1f(u.matVar,d.matVar);gl.uniform1f(u.cizI,cz?1:0);gl.uniform1f(u.sol,d.sol);gl.uniform1f(u.suVar,d.suVar);gl.uniform4fv(u.halka,d.halka);
      gl.bindVertexArray(vaoT);gl.drawArrays(gl.TRIANGLES,0,3);
      if(d.gece>.01&&d.ekVar>.5&&d.j<POZ+22){gl.useProgram(ab.p);ortak(ab);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,T.ek);gl.uniform1i(ab.u.ek,0);gl.uniform1f(ab.u.gece,d.gece);gl.uniform1f(ab.u.nb,W*.36);gl.uniform1f(ab.u.fenerI,d.fenerI);gl.uniform3fv(ab.u.fener,d.fener);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE);gl.bindVertexArray(T.va);gl.drawArrays(gl.POINTS,0,NA);gl.disable(gl.BLEND)}
    }};
  return api;
};
})();
