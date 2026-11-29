/* =====================================================================
   EXTENSÕES 2 — peças e movimentos de revolta urbana, saúde pública e mapas
   (criadas para o vídeo da Revolta da Vacina, reutilizáveis em qualquer tema)
   ===================================================================== */
(function(){
'use strict';
const {U,ITENS,FUNDOS,pessoa,uid}=BIB,S=U.shade;
const N=v=>typeof v==='number'?(Math.round(v*10)/10).toString():v;
const R=(x,y,w,h,c,o='')=>`<rect x="${N(x)}" y="${N(y)}" width="${N(w)}" height="${N(h)}" fill="${c}" ${o}/>`;
const C=(x,y,r,c,o='')=>`<circle cx="${N(x)}" cy="${N(y)}" r="${N(r)}" fill="${c}" ${o}/>`;
const E=(x,y,rx,ry,c,o='')=>`<ellipse cx="${N(x)}" cy="${N(y)}" rx="${N(rx)}" ry="${N(ry)}" fill="${c}" ${o}/>`;
const P=(pts,c,o='')=>`<polygon points="${pts}" fill="${c}" ${o}/>`;
const L=(x1,y1,x2,y2,c,w=2,o='')=>`<line x1="${N(x1)}" y1="${N(y1)}" x2="${N(x2)}" y2="${N(y2)}" stroke="${c}" stroke-width="${w}" ${o}/>`;
function G(e,inner){const m=e.vel||(e.mv?e.mv[0]:0),d=m?Math.sign(m)*(e.frente||1):(e.dir||1);const b=`translate(${e.x||0} ${e.y||0}) scale(${(e.esc||1)*d} ${e.esc||1})`;
  return `<g transform="${b}" data-b="${b}"${e.mv?` data-mv="${e.mv[0]},${e.mv[1]}"`:''}${e.vel?` data-vel="${e.vel}"`:''}>${inner}</g>`}
const X={
  /* rua */
  lampiaoQuebrado:e=>G(e,`<g transform="rotate(${e.inclina??-8})">${R(-3,-230,6,230,'#3A3532')}${R(-14,-262,28,6,'#3A3532')}<path d="M-12,-256 L12,-256 L8,-236 L-8,-236Z" fill="none" stroke="#3A3532" stroke-width="3"/></g>`+[[-30,-4],[-12,-2],[8,-5],[26,-3],[40,-1]].map(([x,y],i)=>P(`${x},${y} ${x+8},${y-6} ${x+12},${y}`,'#C9CFC6',`opacity=".8"`)).join('')),
  trilhos:e=>{const w=e.w||2400,y=0;let s='';for(let x=-200;x<w;x+=46)s+=R(x,y-4,26,14,'#6B5040');s+=R(-200,y-8,w+200,6,'#7E7A74')+R(-200,y+10,w+200,6,'#7E7A74');
    if(e.arrancado)s+=`<path d="M${e.arrancado},${y-8} Q${e.arrancado+120},${y-120} ${e.arrancado+260},${y-90}" stroke="#7E7A74" stroke-width="8" fill="none"/>`+R(e.arrancado-10,y-12,300,30,'#C9AF88');return G(e,s)},
  barricada:e=>{const r=U.rng(e.semente||3),w=e.w||420;let s='';
    for(let i=0;i<26;i++){const x=r()*w,y=-r()*90*(1-Math.abs(x/w-.5)*1.4),k=14+r()*16;s+=R(x,y-k,k*1.6,k,U.pick(r,['#8A8478','#9A948A','#7E7870','#A89F8E']),`transform="rotate(${(r()*30-15).toFixed(0)} ${x} ${y})"`)}
    s+=R(w*.1,-120,140,60,'#7A5A3C','transform="rotate(-18 120 -100)"')+C(w*.18,-60,30,'#4A3628')+C(w*.75,-80,34,'#4A3628','opacity=".9"')+R(w*.55,-130,120,16,'#8A6A4A','transform="rotate(24 300 -120)"')+E(w*.4,-20,60,22,'#C9B79A')+E(w*.62,-12,50,20,'#B8A68A');
    return G(e,`<ellipse cx="${w/2}" cy="4" rx="${w*.6}" ry="16" fill="#2B1D12" opacity=".2"/>`+s)},
  pedraVoando:e=>{/* pedra em arco que se repete: x0,y0 -> x1,y1 */const id=uid();return `<g data-a="arco" data-x0="${e.x0}" data-y0="${e.y0}" data-x1="${e.x1}" data-y1="${e.y1}" data-alt="${e.alt||160}" data-per="${e.per||1.6}" data-ph="${e.ph||0}">${R(-7,-6,14,12,'#8A8478','rx="3"')}</g>`},
  tiro:e=>`<g transform="translate(${e.x} ${e.y}) scale(${e.dir||1} 1)"><g data-a="clarao" data-ph="${e.ph||0}" data-per="${e.per||1.3}">${P('0,0 34,-10 22,0 34,10','#FFE7A8')}${C(10,0,9,'#FFF4C8')}${C(30,0,50,'url(#glow)')}</g></g>`,
  /* saúde pública */
  balde:e=>G(e,P('-20,0 -24,-40 24,-40 20,0',e.cor||'#8A9AA4')+`<path d="M-22,-40 Q0,-70 22,-40" stroke="#5A554E" stroke-width="3" fill="none"/>`),
  gaiola:e=>{let s=R(-60,-80,120,80,'#8A6A4A','opacity=".25"');for(let x=-60;x<=60;x+=12)s+=L(x,-80,x,0,'#5A4030',2);s+=R(-64,-84,128,6,'#5A4030')+R(-64,-4,128,6,'#5A4030');
    for(let i=0;i<(e.n||3);i++)s+=`<g transform="translate(${-36+i*30} -6) scale(.8)">${ITENS.rato({x:0,y:0})}</g>`;return G(e,s)},
  pacienteCama:e=>{const pe=e.pele||'#C68A62';return G(e,R(0,-70,320,40,'#C9C3B6')+R(0,-130,12,130,'#9AA4A8')+R(308,-100,12,100,'#9AA4A8')+R(10,-96,300,26,'#F4F1EA')+R(24,-110,74,24,'#FFFFFF','rx="10"')+
    C(56,-118,24,pe)+C(56,-124,24,e.cabelo||'#2A1E18','opacity=".95" clip-path="none"').replace(/r="24" fill="[^"]*" opacity/,'r="22" fill="'+(e.cabelo||'#2A1E18')+'" opacity')+C(74,-116,5,S(pe,-.05))+
    (e.marcas?[0,1,2,3,4].map(i=>C(44+i*7,-112+(i%2)*8,2.4,'#B05A4A')).join(''):'')+R(86,-104,224,34,e.cor||'#8FA9B8','rx="6"'))},
  bracoVacina:e=>{const pe=e.pele||'#C68A62';return G(e,`<rect x="-500" y="-70" width="760" height="140" rx="70" fill="${pe}"/><rect x="-900" y="-90" width="480" height="180" fill="${e.manga||'#E4D9C2'}"/>`+
    E(80,-10,30,22,S(pe,-.1))+[0,1,2].map(i=>L(60+i*14,-20,74+i*14,4,'#B05A4A',3)).join('')+
    `<g data-a="lanceta"><g transform="translate(150 -90) rotate(30)">${R(-6,-200,12,190,'#C9CFD4','rx="4"')}${P('-6,-10 6,-10 0,30','#E9EEF0')}${R(-14,-260,28,60,'#4A3326','rx="6"')}</g></g>`)},
  /* poder */
  palacio:e=>{const w=e.w||900,c=e.cor||'#E9DCC4';let s=R(0,-300,w,300,c)+R(0,-320,w,24,S(c,.1))+R(0,-26,w,26,S(c,-.12));
    for(let i=0;i<9;i++){const x=40+i*(w-80)/8;s+=R(x-14,-290,28,264,S(c,.12))+R(x-18,-296,36,10,S(c,.18))}
    for(let i=0;i<8;i++){const x=40+(i+.5)*(w-80)/8;s+=`<path d="M${x-22},-60 L${x-22},-150 A22,22 0 0 1 ${x+22},-150 L${x+22},-60Z" fill="#344731"/>`+R(x-22,-240,44,60,'#344731')}
    s+=P(`${w*.3},-320 ${w*.5},-400 ${w*.7},-320`,S(c,.06))+C(w*.5,-350,20,'#C9A63A');return G(e,s)},
  morroPao:e=>G(e,`<path d="M-260,0 Q-200,-240 -120,-330 Q-40,-420 30,-360 Q120,-240 180,0Z" fill="${e.cor||'#7E8E78'}"/><path d="M-120,-330 Q-40,-420 30,-360 Q-30,-300 -60,-200 Q-90,-260 -120,-330Z" fill="${S(e.cor||'#7E8E78',.1)}"/><path d="M-260,0 Q-220,-100 -150,-120 Q-60,-60 0,0Z" fill="#5E7E4F"/>`),
  ilhaForte:e=>G(e,E(0,0,420,60,'#7A7058')+E(0,-10,380,40,'#8A8068')+R(-260,-150,520,140,'#B8AE96')+R(-260,-150,520,14,'#A89E86')+
    Array.from({length:14},(_,i)=>R(-250+i*37,-170,22,22,'#B8AE96')).join('')+R(-60,-230,120,80,'#C9BFA6')+Array.from({length:6},(_,i)=>R(-230+i*80,-110,26,40,'#3A3A38')).join('')+`<g transform="translate(140 -150)">${ITENS.mastro({x:0,y:0,esc:.45})}</g>`),
  /* mapa do Brasil estilizado (lon/lat aproximados) */
  mapaBrasil:e=>{const k=e.k||26,ox=e.x||0,oy=e.y||0,pj=([lo,la])=>[(ox+(lo+75)*k).toFixed(0),(oy+(6-la)*k).toFixed(0)];
    const CONT=[[-51.6,4.2],[-50,1.7],[-48.5,-1.4],[-44.3,-2.5],[-41.8,-2.9],[-38.5,-3.7],[-35.2,-5.8],[-34.8,-7.1],[-35.1,-9],[-37,-11],[-38.5,-13],[-39,-17],[-40.3,-20.3],[-41,-22],[-43.2,-22.9],[-46.3,-24],[-48.5,-26.5],[-48.6,-28.5],[-50.5,-30.5],[-52.1,-32],[-53.4,-33.7],[-55,-31],[-57.6,-30.2],[-53.8,-27.2],[-54.6,-25.5],[-55.5,-23.9],[-57.9,-22.1],[-57.6,-19],[-58.2,-16.3],[-60.2,-15.1],[-60,-13.5],[-65.3,-10.9],[-68.6,-11.1],[-72.9,-9],[-73.9,-7.3],[-72.9,-5.2],[-70,-4.3],[-69.5,-1],[-69.8,1],[-67,1.8],[-64,2],[-62.8,3.9],[-60.7,5.2],[-59.9,4],[-58,2],[-56,2],[-54,2.3]];
    const ACRE=[[-73.9,-7.3],[-72.9,-9],[-68.6,-11.1],[-66.6,-9.9],[-70.5,-8],[-72.9,-7.6]];
    let s=`<path d="M${CONT.map(pj).join(' L')}Z" fill="${e.cor||'#E3A866'}" stroke="${S(e.cor||'#E3A866',-.3)}" stroke-width="3"/>`;
    if(e.acre!==false)s+=`<path d="M${ACRE.map(pj).join(' L')}Z" fill="#C9573A" opacity=".85"/>`;
    const AM=[[-50,-0.5],[-54,-2],[-58,-3.1],[-60,-3.2],[-63,-3.6],[-65.5,-3.5],[-67,-4],[-69.9,-4.2]];s+=`<path d="M${AM.map(pj).join(' L')}" stroke="#5F8AB0" stroke-width="5" fill="none"/>`;
    s+=`<path d="M${[[-63,-3.6],[-64.5,-6],[-66.5,-8.5],[-67.8,-10]].map(pj).join(' L')}" stroke="#5F8AB0" stroke-width="3" fill="none"/>`;
    if(e.rota){const R2=[[-43.2,-22.9],[-38,-21.5],[-36,-15],[-34,-9],[-34.5,-4.5],[-41,-1.6],[-47.5,0.2],[-50,-0.5],[-54,-2],[-58,-3.1],[-63,-3.6],[-64.5,-6],[-66.5,-8.5],[-67.8,-10]];
      s+=`<path d="M${R2.map(pj).join(' L')}" stroke="#F4F1EA" stroke-width="5" stroke-dasharray="14 10" fill="none" data-a="tracejado"/>`}
    for(const m of (e.marcadores||[])){const [x,y]=pj(m.ll);s+=ITENS.marcador({x:+x,y:+y,texto:m.texto,lado:m.lado,tam:m.tam})}
    return s}
};
Object.assign(ITENS,X);
/* fundos novos */
FUNDOS.hospital=o=>{let s=ITENS.fundo({nome:'interior',parede:'#DDE3D6',lambri:'#8FA99A',piso:'#B8B2A6',lambriY:520,lambriH:220});
  for(let i=0;i<4;i++)s+=ITENS.janela({x:120+i*480,y:150,w:180,h:260});return s};
FUNDOS.baia=o=>{let s=ITENS.fundo({nome:'porto',horizonte:o.horizonte??560,ceu:o.ceu,sol:o.sol,semente:o.semente||21});
  s+=ITENS.morroPao({x:o.paoX??1500,y:(o.horizonte??560)+20,esc:o.paoEsc??1})+ITENS.morroPao({x:(o.paoX??1500)-330,y:(o.horizonte??560)+20,esc:.45,cor:'#6F8466'});return s};
BIB.CATALOGO.revolta=Object.keys(X);BIB.CATALOGO.fundos=Object.keys(FUNDOS);
})();
