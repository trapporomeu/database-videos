/* =====================================================================
   EXTENSÕES 5 (v8) — efeitos visuais e câmera medidos na referência:
   chuva em camadas, fogo com brilho e faíscas, explosão, fumaça de canhão,
   halo em anéis (luz/sirene), cone de luz, vinheta forte (inserts/documentos),
   plateia em perspectiva (fileiras que diminuem com a distância), panorama
   (cenário mais largo que a tela para travelling) e mapa no estilo de referência.
   ===================================================================== */
(function(){
'use strict';
const {U,ITENS,FUNDOS,uid,lingua,brasas,FOGO}=BIB,S=U.shade;
const N=v=>typeof v==='number'?(Math.round(v*10)/10).toString():v;
const R=(x,y,w,h,c,o='')=>`<rect x="${N(x)}" y="${N(y)}" width="${N(w)}" height="${N(h)}" fill="${c}" ${o}/>`;
const C=(x,y,r,c,o='')=>`<circle cx="${N(x)}" cy="${N(y)}" r="${N(r)}" fill="${c}" ${o}/>`;
const E=(x,y,rx,ry,c,o='')=>`<ellipse cx="${N(x)}" cy="${N(y)}" rx="${N(rx)}" ry="${N(ry)}" fill="${c}" ${o}/>`;
const tw=(o,inner)=>`<g data-a="tween" data-de="${o.de??0}" data-dur="${o.dur??1}"${o.per?` data-per="${o.per}"`:''} data-tx="${o.tx||0}" data-ty="${o.ty||0}" data-s0="${o.s0??1}" data-s1="${o.s1??1}" data-o0="${o.o0??1}" data-o1="${o.o1??1}" data-ox="${o.ox||0}" data-oy="${o.oy||0}" opacity="0">${inner}</g>`;

/* CHUVA (referência: riscos finos brancos semitransparentes, quase verticais ~6°, densos, 3 profundidades, céu e cena acinzentados) */
ITENS.chuva2=e=>{const r=U.rng(e.semente||5),ang=(e.ang??6)*Math.PI/180,n=e.n||220,tan=Math.tan(ang);
  const cam=[{v:900,l:26,w:1.4,o:.22},{v:1350,l:42,w:1.9,o:.32},{v:1900,l:62,w:2.5,o:.42}];let s='';
  if(e.tom!==false)s+=R(-400,-300,2720,1700,e.corTom||'#2B3440',`opacity="${e.escuro??.28}"`);
  cam.forEach((c,k)=>{let d='';for(let i=0;i<n/3;i++){const x=r()*2600-340,y=r()*1200-1200;d+=`M${x.toFixed(0)},${y.toFixed(0)} l${(-c.l*tan).toFixed(1)},${c.l}`}
    const g=`<path d="${d}" stroke="#E9EEF2" stroke-width="${c.w}" stroke-linecap="round" opacity="${(c.o*(e.forca??1)).toFixed(2)}"/>`;
    s+=`<g data-a="cair" data-v="${c.v}" data-h="1200" data-dx="${(1200*tan).toFixed(0)}" data-y0="${k*300}">${g}<g transform="translate(${(1200*tan).toFixed(0)} 1200)">${g}</g></g>`});
  if(e.respingos!==false){for(let i=0;i<(e.respingos||26);i++){const x=r()*1920,y=(e.chao||960)+r()*110;s+=tw({de:r()*.6,dur:.6,per:.6,s0:.2,s1:1.4,o0:.6,o1:0,ox:x,oy:y},E(0,0,10,2.4,'#E9EEF2'))}}
  return s};

/* FOGO (chamas em 3 cores + brilho no chão + faíscas + fumaça escura opcional) */
ITENS.fogo2=e=>{const k=e.esc||1,n=e.n||5,larg=e.largura||300,r=U.rng(e.semente||7),P=FOGO;
  // brilho: elipses quentes e baixas (como na referência) + halo radial suave que pulsa devagar
  let s=`<g data-a="pulsar" data-amp=".05" data-per="1.3"><circle cx="0" cy="-80" r="${(larg*.75+180).toFixed(0)}" fill="url(#fireglow)" opacity=".5"/></g>`;
  // discos de brilho/fumaça baixos e sobrepostos ao longo do fogo (marrom-âmbar translúcido, como na referência)
  for(let i=0;i<Math.max(3,Math.round(n*.7));i++){const ex=(r()-.5)*larg,rx=larg*(.22+r()*.2)+60;s+=`<ellipse cx="${ex.toFixed(0)}" cy="${(-6-r()*30).toFixed(0)}" rx="${rx.toFixed(0)}" ry="${(rx*.22).toFixed(0)}" fill="${r()<.5?'#A8703C':'#8A5E3E'}" opacity=".32"/>`}
  // toras/vigas: metade atrás das línguas, metade na frente (as chamas saem de dentro do monte, como na referência)
  const cs=['#6C4824','#5C4438','#7A5536','#4E3A32'],tora=()=>{const tx=(r()-.5)*larg*1.15,ty=-4-r()*30,w=80+r()*70,a=((r()-.5)*18).toFixed(1);
    return `<rect x="${(tx-w/2).toFixed(0)}" y="${(ty-12).toFixed(0)}" width="${w.toFixed(0)}" height="24" rx="12" fill="${cs[Math.floor(r()*4)]}" transform="rotate(${a} ${tx.toFixed(0)} ${ty.toFixed(0)})"/>`};
  const nt=e.toras===false?0:Math.round(n*2.2);let atras='',frente='';for(let i=0;i<nt;i++){if(i%2)frente+=tora();else atras+=tora()}
  s+=atras;
  const ordem=[...Array(n).keys()].sort(()=>r()-.5);
  ordem.forEach(i=>{const x=n>1?-larg/2+larg*i/(n-1):0,h=(100+r()*80)*(e.altura||1),w=h*(.29+r()*.05);s+=`<g transform="translate(0 ${(-14-r()*14).toFixed(0)})">${lingua(x+(r()-.5)*20,w,h,r()*6.28,1,P)}</g>`});
  s+=frente;
  s+=brasas(e.brasas??Math.round(n*1.6),larg+120,220,(e.semente||7)+3);
  return `<g data-luz="1" transform="translate(${e.x||0} ${e.y||0}) scale(${k})">${s}</g>`+(e.fumaca!==false?ITENS.fumaca({x:e.x||0,y:(e.y||0)-200*k,n:e.nFumaca||6,cor:e.corFumaca||'#45424A',esc:k*1.2}):'')};

/* EXPLOSÃO (one-shot: clarão, anel, bolas de fumaça que crescem e sobem, estilhaços). de = segundo do plano */
ITENS.explosao=e=>{const de=e.de??.4,k=e.esc||1,r=U.rng(e.semente||3);let s='';
  s+=tw({de,dur:.35,s0:.2,s1:3.2,o0:1,o1:0},C(0,0,90,'#FFF3C4'));
  s+=tw({de,dur:.6,s0:.3,s1:4,o0:.8,o1:0},`<circle r="90" fill="none" stroke="#FFE2A0" stroke-width="10"/>`);
  for(let i=0;i<10;i++){const a=r()*Math.PI-Math.PI,d=120+r()*180;s+=tw({de:de+.05+r()*.15,dur:2.6+r(),s0:.3,s1:1.6+r()*.8,o0:.95,o1:0,tx:Math.cos(a)*d,ty:Math.sin(a)*d-120},C(0,0,60+r()*30,['#5E5854','#6E6862','#4A4644'][i%3]))}
  for(let i=0;i<4;i++)s+=tw({de,dur:.5,s0:.4,s1:1.3,o0:1,o1:0,ty:-20},C(0,0,70-i*12,['#D8432A','#F08A2C','#FFD15A','#FFF3C4'][i]));
  for(let i=0;i<8;i++){const a=r()*Math.PI*2;s+=tw({de,dur:1.1,o0:1,o1:0,tx:Math.cos(a)*(260+r()*200),ty:Math.sin(a)*200-140},R(-6,-6,12,12,'#3A3532'))}
  return `<g transform="translate(${e.x||0} ${e.y||0}) scale(${k})">${s}</g>`};

/* FUMAÇA DE CANHÃO (bolas cinzas que saem da boca do cano e se espalham; repete a cada 'per' s) */
ITENS.fumacaCanhao=e=>{const r=U.rng(e.semente||4),dir=e.dir||1;let s='';
  for(let i=0;i<7;i++)s+=tw({de:(e.de??0)+i*.05,dur:2.4,per:e.per||0,s0:.25,s1:1.3+r()*.6,o0:.9,o1:0,tx:dir*(60+i*35+r()*30),ty:-30-r()*80},C(0,0,38+r()*16,['#B9B6B0','#A8A49E','#C9C6C0'][i%3]));
  s+=tw({de:e.de??0,dur:.18,per:e.per||0,s0:.5,s1:1.4,o0:1,o1:0},C(dir*20,0,26,'#FFE7A8'));
  return `<g transform="translate(${e.x||0} ${e.y||0}) scale(${e.esc||1})">${s}</g>`};

/* HALO EM ANÉIS (luz forte, poste, sirene ao fundo): faixas concêntricas, como na referência */
ITENS.halo=e=>{let s='';const n=e.aneis||6,r=e.r||260,cor=e.cor||'#E8504A';for(let i=n;i>=1;i--)s+=C(0,0,r*i/n,cor,`opacity="${((e.op??.5)*(1-(i-1)/n)*.45).toFixed(3)}"`);
  return `<g transform="translate(${e.x||0} ${e.y||0})"><g data-a="pulsar" data-amp="${e.amp??.03}" data-per="${e.per??1.8}">${s}</g></g>`};
ITENS.sirene=e=>`<g data-a="alternar" data-per="${e.per||.9}" data-ph="0">${ITENS.halo({x:e.x,y:e.y,r:e.r||300,cor:'#E8504A',op:.6,amp:0})}</g><g data-a="alternar" data-per="${e.per||.9}" data-ph=".5">${ITENS.halo({x:(e.x||0)+(e.dx??260),y:e.y,r:e.r||300,cor:'#4A7AE8',op:.6,amp:0})}</g>`;
ITENS.coneLuz=e=>{const id=uid(),l=e.comp||600,w=e.larg||420;return `<defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${e.cor||'#FFE9B0'}" stop-opacity="${e.op??.45}"/><stop offset="1" stop-color="${e.cor||'#FFE9B0'}" stop-opacity="0"/></linearGradient></defs><g transform="translate(${e.x||0} ${e.y||0}) rotate(${e.ang||0})"><polygon points="-18,0 18,0 ${w/2},${l} ${-w/2},${l}" fill="url(#${id})"/>${E(0,l,w/2,w/9,e.cor||'#FFE9B0',`opacity="${((e.op??.45)*.35).toFixed(2)}"`)}</g>`};
/* VINHETA FORTE (inserts de documento, mãos, objetos em close — cantos bem escuros na referência) */
ITENS.vinheta=e=>{const id=uid();return `<defs><radialGradient id="${id}" cx=".5" cy=".5" r=".75"><stop offset=".45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="${e.forca??.55}"/></radialGradient></defs>${R(-400,-300,2720,1700,`url(#${id})`)}`};

/* PLATEIA EM PERSPECTIVA: fileiras de multidão que diminuem com a distância (profundidade real, não tudo na mesma linha) */
ITENS.plateia=e=>{const H=e.horizonte??560,y0=e.yLonge??680,y1=e.yPerto??1040,h1=e.hPerto??300,nf=e.fileiras||5;let s='';
  for(let i=0;i<nf;i++){const k=nf===1?1:i/(nf-1),y=y0+(y1-y0)*k,h=h1*(y-H)/(y1-H);
    s+=ITENS.multidao(Object.assign({},e,{t:'multidao',y,h,n:Math.round((e.n||10)*(1.6-.6*k)),semente:(e.semente||1)+i*7,x0:e.x0??-60,x1:e.x1??1980,jx:e.jx??h*.3,yv:e.yv??h*.04}))}
  return s};

/* PANORAMA: cenário mais largo que a tela (travelling lateral longo). No plano, defina "largura": 1920*n.
   {t:'panorama', partes:[{nome:'cidade',semente:3},{nome:'vila'},...]} — cada parte ocupa 1920 px */
ITENS.panorama=e=>{const base=e.base||{};let s='';(e.partes||[]).forEach((f,i)=>{const id=uid();
    s+=`<defs><clipPath id="${id}"><rect x="${i===0?-400:0}" y="-300" width="${i===0?2320:(i===e.partes.length-1?2320:1920)}" height="1700"/></clipPath></defs><g transform="translate(${i*1920} 0)"><g clip-path="url(#${id})">${ITENS.fundo(Object.assign({},base,f,{sol:i===0?(f.sol??base.sol):false}))}</g></g>`});
  /* costura: árvore/poste na emenda de duas partes para esconder a junção */
  if(e.costura!==false)for(let i=1;i<(e.partes||[]).length;i++){const x=i*1920,y=(base.base??720)+10;s+=(e.costura==='poste'?ITENS.svg({d:`<rect x="${x-6}" y="${y-260}" width="12" height="270" fill="#4A4440"/>`}):ITENS.arvore({x,y,r:70}))}
  return s};
/* MAPA NO ESTILO DA REFERÊNCIA (Natural Earth): terra cinza-azulada clara, fronteiras brancas finas, mar azul-noite com vinheta,
   país em destaque laranja chapado; textura leve de relevo (aproximação procedural do "shaded relief") */
ITENS.mapaRef=e=>{const id=uid(),ex=Object.assign({_relevo:e.relevo===false?null:id+'r'},{estilo:'escuro',cores:Object.assign({mar:'#1D2A45',terra:'#A9B1BE',borda:'#E9ECF1',grade:'#1D2A45',texto:'#FFFFFF',rio:'#6F8FB5',outros:'#9AA3B1'},e.cores||{}),bordaLarg:1.4},e,{t:'mapaReal'});
  if(ex.destaques)for(const k in ex.destaques)if(ex.destaques[k]===true)ex.destaques[k]='#E8A33A';
  let s=ITENS.mapaReal(ex);
  if(e.relevo!==false)s=`<defs><filter id="${id}r" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".012" numOctaves="4" seed="${e.semente||7}"/><feDiffuseLighting lighting-color="#fff" surfaceScale="2.2"><feDistantLight azimuth="315" elevation="45"/></feDiffuseLighting><feComposite in2="SourceGraphic" operator="in"/></filter></defs>`+s;
  const v=uid();s+=`<defs><radialGradient id="${v}" cx=".5" cy=".5" r=".8"><stop offset=".55" stop-color="#0B1222" stop-opacity="0"/><stop offset="1" stop-color="#0B1222" stop-opacity=".55"/></radialGradient></defs>${R(-400,-300,2720,1700,`url(#${v})`)}`;
  return s};
BIB.CATALOGO.v8=['chuva2','fogo2','explosao','fumacaCanhao','halo','sirene','coneLuz','vinheta','plateia','panorama','mapaRef'];
})();
