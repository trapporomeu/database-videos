/* =====================================================================
   PEÇAS SOB MEDIDA — A Revolta da Vacina (Rio de Janeiro, 1903–1904)
   Cada vídeo ganha um arquivo pecas-<tema>.js com os lugares e objetos
   que só existem naquela história (ver PROMPT-ROTEIRO, seção "Peças sob medida").
   ===================================================================== */
(function(){
'use strict';
const {U,ITENS,FUNDOS,pessoa}=BIB,S=U.shade;
const N=v=>typeof v==='number'?(Math.round(v*10)/10).toString():v;
const R=(x,y,w,h,c,o='')=>`<rect x="${N(x)}" y="${N(y)}" width="${N(w)}" height="${N(h)}" fill="${c}" ${o}/>`;
const C=(x,y,r,c,o='')=>`<circle cx="${N(x)}" cy="${N(y)}" r="${N(r)}" fill="${c}" ${o}/>`;
const G=(e,inner)=>{const b=`translate(${e.x||0} ${e.y||0}) scale(${(e.esc||1)*(e.dir||1)} ${e.esc||1})`;return `<g transform="${b}" data-b="${b}">${inner}</g>`};
const arco=(x,y,w,h,c)=>`<path d="M${x},${y+h} L${x},${y+w/2} A${w/2},${w/2} 0 0 1 ${x+w},${y+w/2} L${x+w},${y+h}Z" fill="${c}"/>`;

/* Palácio do Catete — sede da Presidência: neoclássico, 3 andares, águias no telhado */
ITENS.palacioCatete=e=>{const w=1100,c=e.cor||'#EDE6D6',sh=S(c,-.12);let s=R(0,-460,w,460,c)+R(0,-480,w,26,S(c,.08))+R(0,-160,w,10,sh)+R(0,-310,w,10,sh)+R(0,-30,w,30,S(c,-.18));
  for(let k=0;k<11;k++){const x=40+k*96;s+=arco(x,-140,48,120,'#3A3E46')+R(x+6,-286,36,100,'#34433A')+R(x-4,-292,56,8,sh)+R(x+6,-440,36,100,'#34433A')+R(x-4,-446,56,8,sh)}
  for(let k=0;k<5;k++)s+=R(w/2-200+k*96,-470,14,440,S(c,.1));
  for(const x of [90,w/2,w-90]){s+=`<g transform="translate(${x} -480)"><path d="M0,0 L-14,-30 L-44,-46 L-18,-48 L0,-70 L18,-48 L44,-46 L14,-30Z" fill="#3A3532"/></g>`}
  s+=R(w/2-60,-24,120,24,'#8A7E6E');return G(e,s)};
/* Escola Militar da Praia Vermelha — prédio comprido e baixo ao pé do morro, com pátio */
ITENS.escolaMilitar=e=>{const w=1400,c=e.cor||'#E4D6B6';let s=R(0,-220,w,220,c)+R(0,-240,w,22,S(c,-.08))+R(w/2-140,-320,280,320,c)+`<path d="M${w/2-160},-320 L${w/2},-390 L${w/2+160},-320Z" fill="${S(c,-.1)}"/>`;
  for(let k=0;k<20;k++){const x=30+k*68;if(Math.abs(x+20-w/2)<150)continue;s+=R(x,-190,30,56,'#3A4A3E')+R(x,-100,30,60,'#3A4A3E')}
  s+=arco(w/2-50,-150,100,150,'#3A3532')+R(w/2-6,-470,6,90,'#3A3532')+ITENS.bandeira({x:w/2,y:-470,esc:.5});return G(e,s)};
/* Avenida Central (1904–1905): bulevar largo, fachadas ecléticas com mansarda, postes de ferro */
FUNDOS.avenidaCentral=o=>{const B=o.base??760;let s=ITENS.fundo({nome:'cidade',ceu:o.ceu,sol:o.sol,casas:false,mata:o.mata??true,semente:o.semente||12,base:B,chao:'#9C958A',corCalcada:'#CFC6B4'});
  const cores=['#E9DCC4','#DCCDB0','#E6D2C2','#D9D3C4','#EADFC8'],r=U.rng(o.semente||12);let x=-140;
  while(x<2060){const w=300+Math.floor(r()*120),h=380+Math.floor(r()*160);s+=ITENS['predioEcletico']({x,y:B,w,h,cor:cores[Math.floor(r()*cores.length)],andares:3+Math.floor(r()*2),cupula:r()<.25});x+=w+6}
  if(o.obras){for(let k=0;k<(o.obras.length||3);k++){const ox=o.obras[k]??(200+k*600);s+=ITENS.ruinaPredio?ITENS.ruinaPredio({x:ox,y:B,esc:.9}):''}}
  for(let px=120;px<2000;px+=420)s+=R(px,B-210,8,240,'#2E2A28')+C(px+4,B-214,14,o.acesos?'#F6D987':'#4A4440');
  return s};
/* Largo de São Francisco de Paula: igreja barroca ao fundo, casario e praça aberta */
FUNDOS.largoSaoFrancisco=o=>{const B=o.base??760;let s=ITENS.fundo({nome:'cidade',ceu:o.ceu,sol:o.sol,semente:o.semente||5,base:B,escCasas:.85,chao:'#B4A486'});
  s+=ITENS.igrejaBarroca({x:o.igrejaX??960,y:B,esc:o.igrejaEsc??1.1});return s};
BIB.CATALOGO.pecasRevolta=['palacioCatete','escolaMilitar'];BIB.CATALOGO.fundosRevolta=['avenidaCentral','largoSaoFrancisco'];
})();
