/* EXTENSÕES 3 — achados da 2ª revisão dos vídeos: mata com névoa, plantação em perspectiva,
   escritório de tábuas com mapa na parede, mapa de papel sobre a mesa, névoa/fumaça de batalha no chão. */
(function(){
'use strict';
const {U,ITENS,FUNDOS,uid}=BIB,S=U.shade;
const N=v=>typeof v==='number'?(Math.round(v*10)/10).toString():v;
const R=(x,y,w,h,c,o='')=>`<rect x="${N(x)}" y="${N(y)}" width="${N(w)}" height="${N(h)}" fill="${c}" ${o}/>`;
const C=(x,y,r,c,o='')=>`<circle cx="${N(x)}" cy="${N(y)}" r="${N(r)}" fill="${c}" ${o}/>`;
FUNDOS.mata=o=>{const r=U.rng(o.semente||9);let s=R(-400,-300,2720,1700,'#C9D3C6');
  for(const [k,cor,op] of [[0,'#9FB29A',.9],[1,'#7E9A78',.95],[2,'#5E7E56',1]]){const y=420+k*140;
    for(let x=-300;x<2300;x+=120+r()*80){const w=14+k*10;s+=R(x,y-600,w,1000,S(cor,-.25),`opacity="${op}"`);s+=C(x+w/2,y-560+r()*120,90+k*30+r()*40,cor,`opacity="${op}"`)}
    s+=R(-400,y-80,2720,700,'#DDE5D8',`opacity="${.35-k*.1}"`)}
  s+=R(-400,880,2720,600,'#5E6E46');for(let i=0;i<30;i++)s+=`<path d="M${(r()*2000).toFixed(0)},${(900+r()*150).toFixed(0)} q-20,-60 -60,-90 m60,90 q20,-70 70,-100" stroke="#4E6E46" stroke-width="10" fill="none" opacity=".8"/>`;
  return s};
FUNDOS.plantacao=o=>{let s=ITENS.fundo({nome:'campo',horizonte:o.horizonte??380,ceu:o.ceu,sol:o.sol,semente:o.semente,chao:o.chao||'#4E7444'});const H=o.horizonte??380;
  for(let i=0;i<26;i++){const y=H+40+Math.pow(i/25,1.8)*700,k=.25+i/25*1.4;for(let x=-100;x<2100;x+=70*k)s+=C(x+(i%2)*35*k,y,22*k,i%2?'#5E8A52':'#557E4A')+C(x+(i%2)*35*k-6*k,y-6*k,8*k,'#7EA86E','opacity=".7"')}
  return s};
FUNDOS.escritorio=o=>{let s=R(-400,-300,2720,1700,o.parede||'#8A6446');for(let x=-400;x<2400;x+=60)s+=R(x,-300,3,1100,S(o.parede||'#8A6446',-.18));
  s+=R(-400,640,2720,24,'#5A3F2A')+R(-400,664,2720,800,o.piso||'#6B4A30');for(let i=0;i<10;i++)s+=R(-400,664+i*i*5+i*16,2720,3,'#5A3F2A','opacity=".6"');
  if(o.mapa!==false)s+=R(700,150,520,330,'#9C7A3E')+R(714,164,492,302,'#E9E2C8')+`<path d="M714,250 Q900,230 960,300 T1206,280" stroke="#5F8AB0" stroke-width="16" fill="none"/><path d="M960,300 Q980,380 940,466" stroke="#5F8AB0" stroke-width="10" fill="none"/>`+C(1000,340,9,'#B33A3A');
  return s};
const X={
  mapaPapel:e=>{const w=e.w||900,h=e.h||560;let s=`<g transform="translate(${e.x||0} ${e.y||0}) rotate(${e.rot??-2})">${R(8,10,w,h,'#000','opacity=".2"')}${R(0,0,w,h,'#EFE7D2')}`;
    for(let x=0;x<=w;x+=w/8)s+=R(x,0,1.5,h,'#CFC5AA');for(let y=0;y<=h;y+=h/5)s+=R(0,y,w,1.5,'#CFC5AA');
    s+=`<path d="M0,${h*.12} Q${w*.4},${h*.05} ${w*.55},${h*.3} T${w},${h*.15}" stroke="#5F8AB0" stroke-width="${w*.04}" fill="none"/><path d="M${w*.55},${h*.3} Q${w*.45},${h*.7} ${w*.2},${h}" stroke="#5F8AB0" stroke-width="${w*.025}" fill="none"/>`;
    s+=R(w*.6,h*.45,w*.2,h*.25,'#C9573A','opacity=".25"')+`<rect x="${w*.6}" y="${h*.45}" width="${w*.2}" height="${h*.25}" fill="none" stroke="#B33A3A" stroke-width="4" stroke-dasharray="12 8"/>`+C(w*.72,h*.2,10,'#B33A3A');
    if(e.rotulo)s+=`<text x="${w*.76}" y="${h*.22}" font-family="Fraunces,serif" font-size="${w*.035}" fill="#2B2420">${e.rotulo}</text>`;
    s+=C(10,10,12,'#C9A63A')+C(w-10,h-10,12,'#C9A63A');if(e.mao)s+=`<g data-a="aperto"><rect x="${w*.6}" y="${h*.3}" width="${w*.5}" height="${h*.12}" rx="${h*.06}" fill="#F4F1EA"/><circle cx="${w*.62}" cy="${h*.36}" r="${h*.07}" fill="${e.pele||'#E1B38A'}"/></g>`;
    return s+'</g>'},
  nevoaChao:e=>{let s='';const r=U.rng(e.semente||2);for(let i=0;i<(e.n||8);i++)s+=`<g transform="translate(${(r()*2000).toFixed(0)} ${(e.y||900)+r()*40})"><g data-a="balancoAgua" data-ph="${i}"><ellipse rx="${260+r()*200}" ry="${40+r()*30}" fill="${e.cor||'#E9E6DC'}" opacity="${e.op??.45}"/></g></g>`;return s},
  neblina:e=>`<rect x="-400" y="-300" width="2720" height="1700" fill="${e.cor||'#DDE5E0'}" opacity="${e.op??.35}"/>`
};
Object.assign(ITENS,X);BIB.CATALOGO.revisao2=Object.keys(X);BIB.CATALOGO.fundos=Object.keys(FUNDOS);
})();
