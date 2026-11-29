/* =====================================================================
   EXTENSÕES DA BIBLIOTECA — veículos, construções, natureza, interiores,
   objetos, infográficos e mapas, cobrindo os tipos catalogados nos vídeos
   de referência (objetos.json, cenarios.json, personagens.json).
   Todos os desenhos são genéricos, no mesmo vocabulário plano.
   Cada peça: {t:'nome', x, y(base/chão), esc, ...}. Animadas usam data-a.
   ===================================================================== */
(function(){
'use strict';
const {U,ITENS,FUNDOS,pessoa,uid}=BIB, S=U.shade;
const N=v=>typeof v==='number'?(Math.round(v*10)/10).toString():v;
const R=(x,y,w,h,c,o='')=>`<rect x="${N(x)}" y="${N(y)}" width="${N(w)}" height="${N(h)}" fill="${c}" ${o}/>`;
const C=(x,y,r,c,o='')=>`<circle cx="${N(x)}" cy="${N(y)}" r="${N(r)}" fill="${c}" ${o}/>`;
const E=(x,y,rx,ry,c,o='')=>`<ellipse cx="${N(x)}" cy="${N(y)}" rx="${N(rx)}" ry="${N(ry)}" fill="${c}" ${o}/>`;
const P=(pts,c,o='')=>`<polygon points="${pts}" fill="${c}" ${o}/>`;
const L=(x1,y1,x2,y2,c,w=2,o='')=>`<line x1="${N(x1)}" y1="${N(y1)}" x2="${N(x2)}" y2="${N(y2)}" stroke="${c}" stroke-width="${w}" ${o}/>`;
const sombra=(cx,w)=>E(cx,4,w,w*.06,'#2B1D12','opacity=".2"');
/* envoltório: posição, escala, espelho, movimento (mv) ou velocidade (vel) */
function G(e,inner){/* veículos/animais desenhados de frente para a direita: o sentido do movimento define o lado */
  const m=e.vel||(e.mv?e.mv[0]:0),d=m?Math.sign(m)*(e.frente||1):(e.dir||1);
  const b=`translate(${e.x||0} ${e.y||0}) scale(${(e.esc||1)*d} ${e.esc||1})`;
  return `<g transform="${b}" data-b="${b}"${e.mv?` data-mv="${e.mv[0]},${e.mv[1]}"`:''}${e.vel?` data-vel="${e.vel}"`:''}>${inner}</g>`}
const roda=(x,y,r,ph=0,an=false)=>`<g transform="translate(${x} ${y})"><g${an?` data-a="giro" data-ph="${ph}"`:''}>${C(0,0,r,'#2E2A28')}${C(0,0,r*.55,'#8A8278')}${L(-r*.5,0,r*.5,0,'#5A554E',r*.12)}${L(0,-r*.5,0,r*.5,'#5A554E',r*.12)}</g></g>`;

/* ----------------------------- VEÍCULOS ------------------------------ */
const V={
  carro:e=>{const c=e.cor||'#F0ECE4',d=S(c,-.15);return G(e,sombra(130,150)+`<path d="M0,-30 L0,-62 Q2,-70 12,-72 L60,-74 L96,-112 Q100,-116 108,-116 L206,-116 Q216,-116 222,-108 L246,-74 Q262,-72 262,-58 L262,-30Z" fill="${c}"/>`+R(0,-44,262,14,d)+
    `<path d="M104,-108 L150,-108 L150,-78 L80,-78Z" fill="#9DB0B8"/><path d="M158,-108 L214,-108 L238,-78 L158,-78Z" fill="#9DB0B8"/>`+R(150,-110,8,34,c)+R(246,-64,16,8,'#E8C56A')+R(0,-58,10,8,'#B33A3A')+roda(56,-24,24,0,!!e.vel||!!e.mv)+roda(206,-24,24,1,!!e.vel||!!e.mv))},
  jipe:e=>{const c=e.cor||'#4F6B44',d=S(c,-.18);return G(e,sombra(110,130)+R(0,-96,220,60,c,'rx="6"')+R(120,-150,10,56,d)+R(130,-140,70,44,'#9DB0B8')+R(0,-60,220,16,d)+R(-10,-70,14,40,'#2E2A28')+C(-4,-78,20,'#2E2A28')+R(214,-72,12,10,'#E8C56A')+roda(50,-26,26)+roda(176,-26,26))},
  caminhao:e=>{const c=e.cor||'#3F5F8A',d=S(c,-.18);let s=sombra(170,200)+R(0,-150,230,104,'#7A5A3C')+R(0,-60,230,12,'#5A4030');for(let i=0;i<6;i++)s+=R(4+i*44,-150,8,94,'#5A4030');for(let k=0;k<3;k++)s+=R(0,-146+k*30,230,7,'#5A4030');
    s+=`<path d="M236,-46 L236,-140 Q236,-150 246,-150 L300,-150 Q318,-150 326,-130 L340,-100 Q362,-98 362,-80 L362,-46Z" fill="${c}"/>`+R(250,-138,52,40,'#9DB0B8')+R(236,-60,126,14,d)+R(352,-84,10,10,'#E8C56A')+roda(60,-26,28)+roda(150,-26,28)+roda(300,-26,28);
    if(e.gente){for(let i=0;i<5;i++)s+=pessoa({x:24+i*44,y:-60,h:110,dir:1,pele:U.pick(U.rng(i+7),BIB.PAL.pele),camisa:BIB.PAL.camisa[i%7],chapeu:i%2?'palha':null,cabelo:'#2A1E18'})}
    return G(e,s)},
  bicicleta:e=>G(e,`<g fill="none" stroke="${e.cor||'#3F63A8'}" stroke-width="5">`+C(0,-36,34,'none',`stroke="#2E2A28" stroke-width="5"`)+C(130,-36,34,'none',`stroke="#2E2A28" stroke-width="5"`)+`<path d="M0,-36 L48,-36 L100,-96 L40,-96 Z M48,-36 L40,-104 M100,-96 L130,-36 M96,-108 L112,-108"/></g>`+R(28,-110,26,6,'#2E2A28')),
  onibus:e=>{const c=e.cor||'#D9A43A',d=S(c,-.18);let s=sombra(250,280)+R(0,-200,500,160,c,'rx="14"')+R(0,-70,500,30,d);for(let i=0;i<6;i++)s+=R(40+i*70,-180,56,60,'#9DB0B8');return G(e,s+R(456,-180,34,90,'#9DB0B8')+roda(90,-34,34)+roda(410,-34,34))},
  locomotiva:e=>{const c=e.cor||'#2E2C2B';let s=sombra(200,260)+R(0,-170,150,124,c)+R(10,-160,110,60,'#8A6A4A')+R(20,-150,44,40,'#E8C56A','opacity=".8"')+R(150,-130,210,84,c,'rx="40"')+R(300,-200,40,74,c)+R(290,-210,60,14,c)+R(360,-90,40,40,'#6E2E2A')+P('360,-50 410,-50 400,-30 360,-30','#3A3532');
    for(const x of [60,140,230,320])s+=roda(x,-30,x<200?30:38,x,!!e.mv||!!e.vel);
    if(e.vagoes)for(let k=0;k<e.vagoes;k++){const vx=-20-(k+1)*270;s+=R(vx,-150,250,104,k%2?'#7A3A2E':'#5A6B4C')+R(vx+20,-134,60,40,'#E9DCC4','opacity=".7"')+R(vx+100,-134,60,40,'#E9DCC4','opacity=".7"')+R(vx+250,-80,20,8,'#2E2A28')+roda(vx+50,-30,26,k,!!e.mv||!!e.vel)+roda(vx+200,-30,26,k+1,!!e.mv||!!e.vel)}
    return G(e,s)},
  barco:e=>{const c=e.cor||'#E9E4D8';let s=`<g data-a="balancoAgua" data-ph="${e.x||0}">`+`<path d="M0,-40 L420,-40 L390,0 L30,0Z" fill="${c}"/>`+R(0,-44,420,8,'#6E3A2E')+R(60,-110,240,70,S(c,-.05))+R(40,-120,280,14,'#6B4E34');for(let i=0;i<5;i++)s+=R(80+i*44,-100,26,26,'#3F4A55');
    if(e.gente)for(let i=0;i<4;i++)s+=pessoa({x:80+i*50,y:-40,h:70,dir:1,pele:BIB.PAL.pele[i+1],camisa:BIB.PAL.camisa[i],chapeu:'palha'});return G(e,s+'</g>')},
  vapor:e=>{let s=`<g data-a="balancoAgua" data-ph="${e.x||0}">`+`<path d="M0,-50 L600,-50 L660,-90 L640,-50 L600,0 L40,0Z" fill="#26241F"/>`+R(20,-56,560,8,'#E9E4D8')+R(80,-120,380,64,'#EFE9DD')+R(80,-128,380,10,'#6B4E34');for(let i=0;i<7;i++)s+=R(100+i*50,-110,28,26,'#3F4A55');
    s+=`<g transform="translate(330 -60)">${C(0,0,74,'#E9E4D8')}<g data-a="giro" data-ph="1">${Array.from({length:10},(_,i)=>L(0,0,Math.cos(i*.628)*70,Math.sin(i*.628)*70,'#C9A63A',6)).join('')}</g>${R(-80,0,160,60,'#26241F')}</g>`+R(380,-260,30,140,'#26241F')+R(380,-250,30,12,'#B33A3A')+L(150,-120,150,-300,'#3A3532',5)+L(520,-120,520,-280,'#3A3532',5)+L(150,-300,380,-130,'#3A3532',1.5)+L(520,-280,410,-130,'#3A3532',1.5);
    if(e.bandeira!==false)s+=`<g transform="translate(560 -120)">${ITENS.bandeira({x:0,y:-60,esc:.5})}</g>`;return G(e,s+'</g>')},
  canoa:e=>{let s=`<g data-a="balancoAgua" data-ph="${e.x||0}"><path d="M0,-20 Q120,-6 240,-20 L220,0 Q120,10 20,0Z" fill="#6B4E34"/>`;
    for(let i=0;i<(e.n||2);i++){const x=60+i*90;s+=pessoa({x,y:-14,h:90,dir:1,pele:BIB.PAL.pele[i+2],camisa:BIB.PAL.camisa[i+1],chapeu:'palha',sentado:true,braco:30})+`<g transform="translate(${x+8} -60)"><g data-a="remo" data-ph="${i}">${R(-2,0,4,90,'#8A6A4A')}${E(0,92,6,14,'#8A6A4A')}</g></g>`}
    return G(e,s+'</g>')},
  cavalo:e=>{const c=e.cor||'#8A5A3A',d=S(c,-.2),an=!!(e.mv||e.vel||e.anda);let s=sombra(0,120);
    const perna=(x,ph,cor)=>`<g transform="translate(${x} -110)"><g${an?` data-a="cavalo" data-ph="${ph}"`:''}>${R(-7,0,14,104,cor,'rx="5"')}${R(-8,98,16,10,'#2E2A28')}</g></g>`;
    s+=perna(-60,3.14,d)+perna(50,0,d)+E(0,-140,92,44,c)+`<path d="M60,-160 L104,-250 Q112,-262 126,-256 L152,-236 Q160,-226 150,-220 L118,-214 L92,-150Z" fill="${c}"/>`+P('100,-250 92,-268 110,-256',d)+`<path d="M98,-250 Q70,-230 64,-170" stroke="${S(c,-.45)}" stroke-width="12" fill="none"/>`+C(128,-240,3,'#1B1210')+`<path d="M-90,-160 Q-130,-150 -128,-90" stroke="${S(c,-.45)}" stroke-width="12" fill="none"/>`+perna(-40,0,c)+perna(70,3.14,c);
    if(e.cavaleiro){const cv=Object.assign({x:-6,y:-120,h:200,dir:1,sentado:true,braco:30},e.cavaleiro);s+=pessoa(cv)}
    return G(e,s)},
  aviao:e=>G(e,`<path d="M0,0 L300,0 Q340,0 340,20 Q340,40 300,40 L40,40 L0,10Z" fill="${e.cor||'#D9D4C8'}"/>${P('120,0 180,-90 210,-90 190,0',S(e.cor||'#D9D4C8',-.12))}${P('20,10 0,-50 30,-50 60,10',S(e.cor||'#D9D4C8',-.12))}${Array.from({length:6},(_,i)=>C(120+i*30,18,6,'#3F4A55')).join('')}`)
};
/* ---------------------------- CONSTRUÇÕES ---------------------------- */
const B={
  casaMadeira:e=>{const c=e.cor||'#D9B23A',d=S(c,-.15),w=e.w||300,h=e.h||170;let s=R(0,-h,w,h,c);for(let x=12;x<w;x+=16)s+=R(x,-h,2.5,h,d,'opacity=".55"');
    s+=P(`-24,${-h} ${w/2},${-h-90} ${w+24},${-h}`,e.telhado||'#A9ADB0')+P(`${w/2},${-h-90} ${w+24},${-h} ${w/2},${-h}`,S(e.telhado||'#A9ADB0',-.12))+R(w*.12,-h*.72,w*.2,h*.72,e.porta||S(c,-.4))+R(w*.55,-h*.7,w*.28,h*.36,'#EFE9DD')+R(w*.58,-h*.66,w*.22,h*.28,'#2A2420')+R(-4,0,w+8,14,'#6B4E34');
    if(e.palafita)for(let x=10;x<w;x+=w/5)s+=R(x,0,10,e.palafita,'#5A3F2A');return G(e,s)},
  casaVaranda:e=>{const c=e.cor||'#E9E4D8',w=e.w||460,h=e.h||200;let s=R(0,-h,w,h,c);for(let y=-h+14;y<0;y+=14)s+=R(0,y,w,2,S(c,-.08));
    s+=P(`-30,${-h} ${w*.5},${-h-110} ${w+30},${-h}`,e.telhado||'#9AA0A6')+R(-20,-h*.62,w+40,12,S(c,-.05));for(let x=0;x<=w;x+=w/6)s+=R(x-5,-h*.62,10,h*.62,'#F4F1EA');
    for(let x=10;x<w;x+=18)s+=R(x,-48,5,40,'#F4F1EA');s+=R(-20,-52,w+40,8,'#F4F1EA')+R(w*.42,-h*.55,w*.14,h*.55,'#3F5F4A');for(const x of [.12,.68])s+=R(w*x,-h*.5,w*.18,h*.3,'#2E3A36')+R(w*x-10,-h*.5,8,h*.3,'#3F5F4A')+R(w*x+w*.18+2,-h*.5,8,h*.3,'#3F5F4A');
    return G(e,s+R(-30,0,w+60,26,'#D9D4C8')+R(w*.4,0,w*.2,40,'#CFC9BC'))},
  cabana:e=>G(e,R(0,-120,200,120,'#B89463')+`<path d="M-30,-110 L100,-220 L230,-110Z" fill="#C9A462"/>${Array.from({length:12},(_,i)=>L(-20+i*20,-110,100,-218,'#A88443',2,'opacity=".6"')).join('')}`+R(80,-80,40,80,'#4A3326')),
  barraca:e=>{const c=e.cor||'#EDE6D6';return G(e,sombra(0,80)+P('-80,0 0,-130 80,0',c)+P('0,-130 80,0 0,0',S(c,-.1))+P('-16,0 0,-60 16,0','#6B5E52')+L(0,-130,0,-150,'#5A3F2A',3))},
  tenda:e=>{const c=e.cor||'#D9CBAE',w=e.w||260;return G(e,sombra(w/2,w*.6)+P(`0,0 ${w*.18},-120 ${w*.82},-120 ${w},0`,c)+P(`${w*.5},-120 ${w*.82},-120 ${w},0 ${w*.5},0`,S(c,-.1))+P(`${w*.4},0 ${w*.5},-80 ${w*.6},0`,'#4A3F33'))},
  galpao:e=>{const w=e.w||700,c=e.cor||'#B8B2A6';let s=R(0,-220,w,220,c);for(let x=0;x<w;x+=w/7)s+=P(`${x},-220 ${x+w/7*.7},-300 ${x+w/7*.7},-220`,'#8E9296')+R(x+w/7*.7,-300,6,80,'#6E7276');
    for(let x=40;x<w-60;x+=120)s+=R(x,-170,80,70,'#5A6B78');return G(e,s+R(w*.4,-130,140,130,'#4A4A48'))},
  fabrica:e=>{let s=B.galpao({w:560,cor:e.cor||'#A8A196'}).replace(/^<g[^>]*>|<\/g>$/g,'');s+=R(600,-420,60,420,'#8A6A5A')+R(596,-430,68,16,'#6E5244');for(const x of [700,820])s+=R(x,-170,100,170,'#C9C3B6','rx="30"')+R(x,-150,100,8,'#9A958A');
    return G(e,s+`<g transform="translate(630 -440)">${ITENS.fumaca({x:0,y:0,n:6,cor:'#8A8682',esc:.8})}</g>`)},
  caixaDagua:e=>{let s='';for(const x of [-40,40])s+=L(x*.5,-320,x,0,'#6E7276',6);for(let y=-280;y<-20;y+=60)s+=L(-30,y,30,y+50,'#6E7276',3)+L(30,y,-30,y+50,'#6E7276',3);
    return G(e,s+R(-70,-460,140,140,e.cor||'#5F86A8','rx="8"')+R(-70,-460,140,20,S(e.cor||'#5F86A8',.15))+P('-80,-460 0,-500 80,-460',S(e.cor||'#5F86A8',-.15)))},
  palanque:e=>{let s=R(-200,-120,400,120,'#8A6A4A');for(let x=-190;x<200;x+=40)s+=R(x,-120,4,120,'#6B4E34');s+=R(-210,-130,420,14,'#6B4E34')+L(80,-130,80,-230,'#2E2A28',4)+C(80,-232,8,'#2E2A28');
    if(e.faixa)s+=R(-180,-110,360,50,'#EFE3C8')+`<text x="0" y="-77" text-anchor="middle" font-family="Barlow Condensed,sans-serif" font-weight="800" font-size="30" fill="#8C2F2F">${e.faixa}</text>`;return G(e,s)},
  ponte:e=>{const w=e.w||900;let s=R(0,-40,w,24,'#5A554E');for(let x=0;x<w;x+=90)s+=L(x,-40,x+45,-140,'#6E6A62',8)+L(x+45,-140,x+90,-40,'#6E6A62',8);s+=R(0,-146,w,12,'#6E6A62');for(const x of [w*.25,w*.75])s+=R(x-30,-16,60,300,'#7A7268');return G(e,s)},
  forte:e=>{const w=e.w||800;let s='';for(let x=0;x<w;x+=26)s+=P(`${x},0 ${x},-150 ${x+13},-172 ${x+26},-150 ${x+26},0`,x%52?'#8A6A4A':'#7A5A3C');return G(e,s+R(w*.45,-110,w*.1,110,'#3A2A20')+R(-10,-60,w+20,10,'#5A3F2A','opacity=".6"'))},
  cerca:e=>{const w=e.w||600;let s='';for(let x=0;x<=w;x+=60)s+=R(x-5,-90,10,90,'#7A5A3C');for(const y of [-76,-40])s+=R(0,y,w,8,'#8A6A4A');return G(e,s)},
  porteira:e=>{let s=R(-10,-140,20,140,'#5A3F2A')+R(250,-140,20,140,'#5A3F2A');for(const y of [-120,-90,-60,-30])s+=R(10,y,240,10,'#8A6A4A');return G(e,s+L(10,-30,250,-120,'#8A6A4A',10))},
  mastro:e=>G(e,R(-4,-400,8,400,'#C9C3B6')+C(0,-404,8,'#C9A63A')+`<g transform="translate(4 -396)"><g data-a="bandeira">${R(0,0,130,88,'#3E8A4A')}${P('65,8 122,44 65,80 8,44','#E8C34A')}${C(65,44,18,'#2F4A8A')}</g></g>`),
  cruzes:e=>{let s='';const r=U.rng(e.semente||4);for(let i=0;i<(e.n||8);i++){const x=i*(e.esp||90)+r()*20,k=.8+r()*.4;s+=R(x-4*k,-110*k,8*k,110*k,'#8A6A4A')+R(x-24*k,-88*k,48*k,8*k,'#8A6A4A')}return G(e,s)},
  mina:e=>G(e,`<path d="M-120,0 L-60,-300 L60,-300 L120,0" stroke="#5A3F2A" stroke-width="12" fill="none"/>${L(-90,-150,90,-150,'#5A3F2A',10)}${C(0,-310,36,'none','stroke="#3A3532" stroke-width="8"')}${R(-80,-10,160,60,'#2A1E18')}`),
  predio:e=>{const w=e.w||260,h=e.h||420,c=e.cor||'#C9C3B6';let s=R(0,-h,w,h,c)+R(w-14,-h,14,h,S(c,-.1));for(let y=-h+30;y<-60;y+=56)for(let x=24;x<w-40;x+=58)s+=R(x,y,36,36,e.janelaLuz&&((x*y)%7<2)?'#E7C77A':'#4E5A66');return G(e,s+R(w*.38,-60,w*.24,60,'#3A3A38'))},
  loja:e=>{const w=e.w||320,c=e.cor||'#E4D6BD';let s=R(0,-240,w,240,c)+R(-6,-252,w+12,16,S(c,.1));const tc=e.toldo||'#6E9A9A';for(let x=0;x<w;x+=40)s+=P(`${x},-160 ${x+40},-160 ${x+40},-120 ${x+20},-110 ${x},-120`,x%80?tc:'#F0ECE4');
    s+=R(w*.1,-100,w*.5,100,'#3F4A55')+R(w*.68,-110,w*.22,110,'#4A3326');if(e.texto)s+=`<text x="${w/2}" y="-196" text-anchor="middle" font-family="Barlow Condensed,sans-serif" font-weight="800" font-size="34" letter-spacing="3" fill="#F4F1EA">${e.texto}</text>`;return G(e,s)},
  ruinaPredio:e=>{const w=e.w||700;let s=R(0,-300,w,300,'#D9D0BC');const r=U.rng(9);let d='M0,-300';for(let x=0;x<=w;x+=w/10)d+=` L${x},${-300+r()*120}`;s+=`<path d="${d} L${w},-420 L0,-420Z" fill="#000" opacity="0"/>`;
    for(let x=30;x<w-80;x+=150)s+=R(x,-220,110,70,'#6E6A62')+R(x,-110,110,70,'#6E6A62');for(let i=0;i<20;i++)s+=R(r()*w,-20+r()*20,10+r()*20,6,U.pick(r,['#B05A3A','#8A8278','#D9D0BC']));
    for(let i=0;i<10;i++)s+=`<path d="M${(r()*w).toFixed(0)},0 l-6,-18 m6,18 l0,-22 m0,22 l6,-16" stroke="#6E8A4A" stroke-width="3"/>`;return G(e,s)}
};
/* ------------------------------ NATUREZA ------------------------------ */
const NT={
  arvoreSeca:e=>G(e,`<path d="M0,0 L0,-140 M0,-90 L-40,-150 M0,-110 L36,-170 M-40,-150 L-56,-176 M36,-170 L60,-186" stroke="#5A4232" stroke-width="10" stroke-linecap="round" fill="none"/>`),
  arbusto:e=>{const c=e.cor||'#5E7E4F';return G(e,C(-30,-24,32,c)+C(10,-36,40,S(c,.08))+C(46,-22,28,c)+C(0,-50,16,S(c,.2),'opacity=".6"'))},
  seringueira:e=>G(e,R(-14,-380,28,380,'#8A7A62')+R(-14,-380,10,380,'#9C8C74')+(e.corte?`<path d="M-14,-150 L14,-170 M-14,-130 L14,-150" stroke="#F0ECE4" stroke-width="3"/>`+R(10,-128,18,20,'#C9C3B6'):'')+C(-60,-420,90,'#4C6B40')+C(60,-440,100,'#557548')+C(0,-500,90,'#5E7E4F')+C(-20,-520,36,'#6E8E5E','opacity=".7"')),
  pedras:e=>{let s='';const r=U.rng(e.semente||2);for(let i=0;i<(e.n||5);i++){const x=r()*(e.w||200),w=20+r()*40;s+=E(x,-w*.3,w,w*.5,U.pick(r,['#9A948A','#8A8478','#AAA498']))}return G(e,s)},
  grama:e=>{let s='';const r=U.rng(e.semente||3);for(let i=0;i<(e.n||30);i++){const x=r()*(e.w||1800),y=r()*(e.prof||300),k=.6+y/300;s+=`<path d="M${x.toFixed(0)},${y.toFixed(0)} l${-4*k},${-14*k} M${x+5*k},${y} l0,${-18*k} M${x+10*k},${y} l${4*k},${-13*k}" stroke="${e.cor||'#6E8A4A'}" stroke-width="${2*k}"/>`}return G(e,s)},
  passaros:e=>{let s='';const r=U.rng(e.semente||5);for(let i=0;i<(e.n||5);i++)s+=`<g transform="translate(${(r()*160).toFixed(0)} ${(r()*60).toFixed(0)})"><g data-a="passaro" data-ph="${i}"><path d="M-10,0 Q-5,-6 0,0 Q5,-6 10,0" stroke="#3A3532" stroke-width="2.5" fill="none"/></g></g>`;return G(e,s)},
  fogueira:e=>G(e,`<circle cx="0" cy="-40" r="140" fill="url(#fireglow)" opacity=".7"/>`+L(-40,0,40,-14,'#5A3F2A',10)+L(40,0,-40,-14,'#5A3F2A',10)+`<g transform="scale(.35)">${ITENS.fogo({x:0,y:-10})}</g>`+(e.panela?R(-30,-90,60,40,'#3A3532','rx="6"')+L(-60,-100,-60,0,'#3A3532',4)+L(60,-100,60,0,'#3A3532',4)+L(-60,-100,60,-100,'#3A3532',4):'')),
  lua:e=>{const id=uid();return `<defs><radialGradient id="${id}"><stop offset="0" stop-color="#E9E6D8" stop-opacity=".5"/><stop offset="1" stop-color="#E9E6D8" stop-opacity="0"/></radialGradient></defs>`+C(e.x,e.y,(e.r||36)*5,`url(#${id})`)+C(e.x,e.y,e.r||36,'#EEEBDD')},
  estrelas:e=>{let s='';const r=U.rng(e.semente||8);for(let i=0;i<(e.n||60);i++)s+=C(r()*1920,r()*(e.h||500),1+r()*1.6,'#F4F1EA',`opacity="${(.4+r()*.5).toFixed(2)}"`);return s},
  rioFaixa:e=>{const y=e.y||700,h=e.h||160,c=e.cor||'#5F8A90';const id=uid();return `<path d="M-400,${y} Q300,${y-30} 960,${y} T2320,${y} L2320,${y+h} Q1600,${y+h+30} 960,${y+h} T-400,${y+h}Z" fill="${S(c,-.15)}"/><path d="M-400,${y+8} Q300,${y-22} 960,${y+8} T2320,${y+8} L2320,${y+h-8} Q1600,${y+h+22} 960,${y+h-8} T-400,${y+h-8}Z" fill="${c}"/>`+Array.from({length:12},(_,i)=>R(-200+i*190,y+30+(i%3)*30,60+(i%2)*40,3,S(c,.25),'opacity=".6"')).join('')},
  juncos:e=>{let s='';const r=U.rng(e.semente||6);for(let i=0;i<(e.n||40);i++){const x=r()*(e.w||1900),hh=40+r()*70;s+=`<path d="M${x.toFixed(0)},0 Q${(x+r()*10-5).toFixed(0)},${(-hh*.6).toFixed(0)} ${(x+r()*16-8).toFixed(0)},${(-hh).toFixed(0)}" stroke="${e.cor||'#7A7A4A'}" stroke-width="3" fill="none" opacity=".8"/>`}return G(e,s)}
};
/* --------------------------- INTERIORES/OBJETOS ------------------------ */
const OB={
  cama:e=>G(e,R(0,-70,320,40,'#6B4E34')+R(0,-120,20,120,'#5A3F2A')+R(300,-90,20,90,'#5A3F2A')+R(20,-90,280,26,'#E9E4D8')+R(30,-104,70,20,'#F4F1EA','rx="8"')+R(110,-96,190,30,e.cor||'#4F6E9A','rx="4"')),
  rede:e=>{let s=L(-20,-200,0,-120,'#8A6A4A',3)+L(320,-200,300,-120,'#8A6A4A',3)+`<path d="M0,-120 Q150,-40 300,-120 Q150,-70 0,-120Z" fill="${e.cor||'#C9573A'}"/>`;for(let i=1;i<6;i++)s+=`<path d="M${i*50},${-120+Math.sin(i/6*Math.PI)*70} l0,8" stroke="#F0ECE4" stroke-width="6"/>`;return G(e,s)},
  cadeira:e=>G(e,R(0,-60,60,10,'#6B4E34')+R(0,-130,10,130,'#5A3F2A')+R(52,-60,8,60,'#5A3F2A')+R(0,-130,10,70,'#6B4E34')),
  sofa:e=>{const c=e.cor||'#8A5A3A';return G(e,R(0,-110,300,70,c,'rx="12"')+R(-10,-80,50,80,S(c,-.1),'rx="12"')+R(260,-80,50,80,S(c,-.1),'rx="12"')+R(20,-60,260,30,S(c,.08),'rx="8"')+R(10,-6,10,6,'#3A2A20')+R(280,-6,10,6,'#3A2A20'))},
  escrivaninha:e=>G(e,R(0,-120,360,24,'#6B4E34')+R(10,-96,100,96,'#5A3F2A')+R(330,-96,20,96,'#5A3F2A')+(e.telefone!==false?R(220,-150,60,30,'#2E2A28','rx="8"')+R(214,-160,72,14,'#2E2A28','rx="7"'):'')+R(40,-136,100,16,'#EFE3C8')+(e.lampada?L(320,-120,300,-200,'#3A3532',4)+P('280,-200 330,-200 318,-224 292,-224','#3F5F4A'):'')),
  lousa:e=>{const w=e.w||520;let s=R(-14,-14,w+28,328,'#7A5A3C')+R(0,0,w,300,'#2F4A3A');if(e.texto)s+=`<text x="${w/2}" y="160" text-anchor="middle" font-family="Fraunces,serif" font-size="44" fill="#E9E4D8" opacity=".85">${e.texto}</text>`;else s+=`<path d="M60,200 Q160,80 260,180 T460,120" stroke="#E9E4D8" stroke-width="5" fill="none" opacity=".75"/>`;return G(e,s+R(-14,300,w+28,14,'#8A6A4A'))},
  retrato:e=>G(e,E(0,0,70,90,'#B08A3E')+E(0,0,58,78,'#C9B79A')+pessoa({x:0,y:140,h:220,dir:1,camisa:'#2E2A28',paleto:'#2E2A28',bigode:true,pele:'#D6A57C',cabelo:'#3A2A20'}).replace(/<ellipse[^>]*opacity="0.22"\/>/,'')),
  estante:e=>{const w=e.w||300,h=e.h||420;let s=R(0,-h,w,h,'#4A3326');const r=U.rng(w+h);for(let y=-h+20;y<-30;y+=(h-40)/4){s+=R(10,y+(h-40)/4-10,w-20,10,'#3A2418');let x=14;while(x<w-30){const bw=12+r()*14,bh=40+r()*30;s+=R(x,y+(h-40)/4-10-bh,bw,bh,U.pick(r,['#8C2F2F','#3F5F4A','#2F4A6A','#B08A3E','#6E5A86']));x+=bw+2}}return G(e,s)},
  tv:e=>G(e,R(0,-150,200,150,'#5A3F2A','rx="10"')+R(16,-136,130,110,'#2A2E30','rx="16"')+C(172,-110,10,'#C9C3B6')+C(172,-76,10,'#C9C3B6')+L(80,-150,40,-210,'#3A3532',3)+L(100,-150,140,-210,'#3A3532',3)),
  radio:e=>G(e,R(0,-70,120,70,'#6B4E34','rx="10"')+C(40,-35,22,'#C9B79A')+R(80,-52,28,8,'#3A3532')+R(80,-34,28,8,'#3A3532')),
  geladeira:e=>G(e,R(0,-300,140,300,'#E9E4D8','rx="14"')+R(0,-200,140,4,'#B8B2A6')+R(116,-260,8,40,'#B8B2A6')+R(116,-170,8,60,'#B8B2A6')),
  fogao:e=>G(e,R(0,-140,160,140,'#F0ECE4','rx="6"')+R(10,-110,140,80,'#2E2A28','rx="6"')+C(40,-140,14,'#3A3532')+C(120,-140,14,'#3A3532')+R(-2,-150,164,10,'#D9D4C8')),
  vaso:e=>G(e,P('-30,0 -40,-60 40,-60 30,0','#B05A3A')+C(0,-90,40,'#557548')+C(-30,-110,26,'#5E7E4F')+C(28,-114,24,'#4C6B40')),
  ventilador:e=>G(e,L(0,-200,0,-40,'#3A3532',4)+`<g transform="translate(0 -40)"><g data-a="giro">${E(-70,0,70,10,'#8A8278')}${E(70,0,70,10,'#8A8278')}</g></g>`+C(0,-40,12,'#3A3532')),
  jornal:e=>G(e,`<g transform="rotate(${e.rot??-4})">${R(0,0,300,380,'#EFE9DA')}<text x="150" y="44" text-anchor="middle" font-family="Fraunces,serif" font-weight="700" font-size="34" fill="#2A2420">${e.nome||'O DIÁRIO'}</text>${R(14,56,272,3,'#2A2420')}<text x="150" y="98" text-anchor="middle" font-family="Barlow Condensed,sans-serif" font-weight="800" font-size="30" fill="#2A2420">${e.manchete||'MANCHETE'}</text>${R(20,116,120,90,'#B8B2A6')}${[0,1,2,3,4,5,6,7,8,9].map(i=>R(i<5?150:20,i<5?120+i*18:220+(i-5)*18,i<5?130:260,6,'#8E8678')).join('')}</g>`),
  livro:e=>G(e,`<path d="M0,0 Q-140,-30 -280,0 L-280,-200 Q-140,-230 0,-200Z" fill="#F4EEDD"/><path d="M0,0 Q140,-30 280,0 L280,-200 Q140,-230 0,-200Z" fill="#EFE7D4"/>${Array.from({length:8},(_,i)=>R(-250,-180+i*20,200,4,'#B8AE98')+R(40,-180+i*20,200,4,'#B8AE98')).join('')}`),
  pergaminho:e=>G(e,R(-220,-140,440,280,'#EFE3C8')+R(-220,-140,440,280,'none','stroke="#C9B48E" stroke-width="6"')+`<text x="0" y="-70" text-anchor="middle" font-family="Barlow Condensed,sans-serif" font-weight="600" font-size="26" letter-spacing="4" fill="#6B5E52">${e.sup||''}</text><text x="0" y="10" text-anchor="middle" font-family="Fraunces,serif" font-weight="700" font-size="${e.tam||72}" fill="#2B2420">${e.titulo||''}</text><text x="0" y="70" text-anchor="middle" font-family="Barlow Condensed,sans-serif" font-weight="800" font-size="28" letter-spacing="2" fill="#2B2420">${e.sub||''}</text>`),
  cavalete:e=>{let s=L(-60,0,0,-300,'#6B4E34',8)+L(60,0,0,-300,'#6B4E34',8)+R(-120,-300,240,180,'#F4F1EA');const v=e.valores||[.3,.5,.4,.8,.6];v.forEach((k,i)=>s+=R(-100+i*44,-130-k*150,30,k*150,i==v.length-1?'#B33A3A':'#4F6E9A'));return G(e,s)},
  balanca:e=>G(e,R(-10,-200,20,200,'#B08A3E')+R(-120,-200,240,10,'#B08A3E')+L(-100,-190,-130,-110,'#B08A3E',3)+L(-100,-190,-70,-110,'#B08A3E',3)+L(100,-190,70,-110,'#B08A3E',3)+L(100,-190,130,-110,'#B08A3E',3)+E(-100,-110,40,8,'#B08A3E')+E(100,-110,40,8,'#B08A3E')+E(-100,-124,18,12,'#E8C56A')+R(-50,0,100,12,'#8A6A2E')),
  ouro:e=>{let s='';for(let i=0;i<(e.n||6);i++){const x=(i%3)*70+(Math.floor(i/3)%2)*35,y=-Math.floor(i/3)*34;s+=P(`${x},${y} ${x+60},${y} ${x+52},${y-30} ${x+8},${y-30}`,'#E8C04A')+P(`${x+8},${y-30} ${x+52},${y-30} ${x+46},${y-34} ${x+14},${y-34}`,'#F4DA7A')}return G(e,s)},
  dinheiro:e=>{let s='';const r=U.rng(3);for(let i=0;i<(e.n||30);i++){const lv=Math.floor(Math.sqrt(i*2));s+=R(-lv*30+r()*20-90+((i*61)%(lv*60+1)),-i*6-10,60,26,i%2?'#6E9A6A':'#5E8A5A')}return G(e,s)},
  barril:e=>{const c=e.cor||'#E8C04A';let s=R(0,-130,90,130,c,'rx="8"')+R(0,-110,90,6,S(c,-.2))+R(0,-30,90,6,S(c,-.2))+E(45,-130,45,10,S(c,.1));if(e.radio)s+=C(45,-70,22,'#2A2420')+C(45,-70,6,c)+P('45,-70 34,-90 56,-90',c)+P('45,-70 26,-60 36,-52',c)+P('45,-70 64,-60 54,-52',c);return G(e,s)},
  pneus:e=>{let s='';for(let k=0;k<(e.n||6);k++)s+=E(0,-k*22-12,70,20,'#2E2A28')+E(0,-k*22-14,36,9,'#4A4642');return G(e,s)},
  saco:e=>G(e,`<path d="M-30,0 Q-40,-50 -16,-70 L16,-70 Q40,-50 30,0Z" fill="${e.cor||'#C9B79A'}"/>${R(-16,-76,32,8,S(e.cor||'#C9B79A',-.2))}`),
  escada:e=>{const h=e.h||300;let s=R(-30,-h,8,h,'#7A5A3C')+R(22,-h,8,h,'#7A5A3C');for(let y=-h+20;y<0;y+=34)s+=R(-30,y,60,6,'#7A5A3C');return G(e,s)},
  lupa:e=>G(e,C(0,0,60,'#C9DDE0','opacity=".5" stroke="#3A3532" stroke-width="12"')+L(42,42,110,110,'#3A3532',18)),
  telefone:e=>G(e,R(0,-40,80,40,'#2E2A28','rx="10"')+R(-6,-56,92,18,'#2E2A28','rx="9"')),
  guardaSol:e=>G(e,L(0,0,0,-200,'#6B4E34',6)+`<path d="M-140,-180 Q0,-280 140,-180Z" fill="${e.cor||'#E9E4D8'}"/>`+R(-80,-90,160,12,'#F4F1EA')+R(-70,-78,8,78,'#C9C3B6')+R(62,-78,8,78,'#C9C3B6')),
  detector:e=>G(e,R(0,-60,100,60,'#E8C04A','rx="8"')+R(14,-50,50,28,'#2E3A36')+`<path d="M100,-30 Q160,-10 140,60" stroke="#2E2A28" stroke-width="6" fill="none"/>`+R(128,56,26,60,'#5A554E','rx="6"')),
  capsula:e=>G(e,R(0,-60,140,60,'#9AA4A8','rx="30"')+R(10,-56,120,10,'#C9D3D6','rx="5"'))
};
/* --------------------------- INFOGRÁFICOS / MAPAS -------------------- */
const IG={
  boneco:(x,y,c,s=1)=>`<g transform="translate(${x} ${y}) scale(${s})">${C(0,-44,9,c)}${R(-11,-33,22,22,c,'rx="5"')}${R(-11,-14,9,16,c)}${R(2,-14,9,16,c)}${R(-16,-32,5,18,c,'rx="2.5"')}${R(11,-32,5,18,c,'rx="2.5"')}</g>`,
  grade:e=>{const cols=e.cols||24,rows=e.rows||7,gx=e.gx||74,gy=e.gy||86,dest=new Set(e.destaques||[]);let s='';
    for(let r=0;r<rows;r++)for(let c=0;c<cols;c++){const i=r*cols+c,d=dest.has(i);
      if(d)s+=`<g data-a="piscar" data-ph="${i}">${C(c*gx,r*gy-22,40,'#E8B347','opacity=".25"')}</g>`;s+=IG.boneco(c*gx,r*gy,d?'#E8B347':'#8A929E')}
    return G(e,s)},
  degraus:e=>{let s='';for(let i=0;i<(e.n||7);i++)s+=R(i*120,-(i+1)*60,120,(i+1)*60,S('#C9C3B6',-i*.04))+`<text x="${i*120+60}" y="${-(i+1)*60+40}" text-anchor="middle" font-family="Fraunces,serif" font-weight="700" font-size="36" fill="#2B2420">${i+1}</text>`;return G(e,s)},
  rota:e=>{const p=e.pontos||[[0,0],[400,-200]];let d=`M${p[0][0]},${p[0][1]}`;for(let i=1;i<p.length;i++){const a=p[i-1],b=p[i];d+=` Q${(a[0]+b[0])/2},${Math.min(a[1],b[1])-(e.curva??80)} ${b[0]},${b[1]}`}
    return `<path d="${d}" stroke="${e.cor||'#F4F1EA'}" stroke-width="${e.larg||5}" stroke-dasharray="16 12" fill="none"${e.anima!==false?' data-a="tracejado"':''}/>`},
  marcador:e=>`<g transform="translate(${e.x} ${e.y})">${C(0,0,9,'#F4F1EA')}${C(0,0,4,'#2B2420')}<text x="${e.lado==='esq'?-18:18}" y="10" text-anchor="${e.lado==='esq'?'end':'start'}" font-family="Barlow Condensed,sans-serif" font-weight="800" font-size="${e.tam||34}" fill="#F4F1EA" stroke="#2B2018" stroke-width="5" paint-order="stroke">${e.texto||''}</text></g>`,
  terra:e=>{/* massa de terra genérica a partir de pontos ou semente */const c=e.cor||'#E3A866';let pts=e.pts;if(!pts){const r=U.rng(e.semente||1),n=26,cx=e.cx||960,cy=e.cy||540,rad=e.r||320;pts=[];for(let i=0;i<n;i++){const a=i/n*Math.PI*2,k=rad*(.75+r()*.4);pts.push([cx+Math.cos(a)*k*1.1,cy+Math.sin(a)*k])}}
    let d='M'+pts.map(p=>p.map(v=>v.toFixed(0)).join(',')).join(' L')+'Z';return `<path d="${d}" fill="${c}" stroke="${S(c,-.25)}" stroke-width="3"/>`}
};
FUNDOS.mapa=o=>{let s=R(-400,-300,2720,1700,o.mar||'#1E2C48');const r=U.rng(o.semente||3);for(let i=0;i<40;i++)s+=R(-300+r()*2400,-200+r()*1400,30+r()*60,2,'#2A3A5A','opacity=".6"');return s};
FUNDOS.floresta=o=>{const H=o.horizonte??520;let s=ITENS.fundo({nome:'campo',horizonte:H,ceu:o.ceu,sol:o.sol,semente:o.semente,chao:o.chao||'#6F8A4C'});
  s+=ITENS.matas({y:H+120,semente:(o.semente||1)+9,r:60,palmeiras:o.palmeiras??4,cores:['#3F5E36','#4C6B40','#557548']});if(o.rio)s+=NT.rioFaixa({y:H+170,h:o.rio,cor:o.corRio});return s};
FUNDOS.vila=o=>{const BB=o.base??700;let s=ITENS.fundo({nome:'campo',horizonte:BB-160,ceu:o.ceu,sol:o.sol,semente:o.semente,chao:o.chao||'#B98A5A'});const r=U.rng(o.semente||7);let x=-60;
  while(x<2000){const w=240+r()*80;s+=B.casaMadeira({x,y:BB,w,h:150+r()*40,cor:U.pick(r,['#D9B23A','#4F7DC0','#5FA05A','#D98AB0','#E09A4A','#E9E4D8'])});x+=w+60+r()*60;if(r()<.5)s+=ITENS.arvore({x:x-40,y:BB,r:44})}
  s+=R(-400,BB+10,2720,30,'#B98A5A');if(o.asfalto!==false)s+=R(-400,BB+60,2720,140,'#3A3A3C')+Array.from({length:14},(_,i)=>R(-300+i*170,BB+126,80,8,'#E8C34A')).join('')+R(-400,BB+200,2720,300,o.chao||'#B98A5A');return s};
FUNDOS.acampamento=o=>{let s=ITENS.fundo({nome:'campo',horizonte:o.horizonte??600,ceu:o.ceu,sol:o.sol,semente:o.semente,chao:o.chao||'#A9AE6C',palmeiras:6});const r=U.rng(o.semente||5);
  for(let i=0;i<(o.n||14);i++){const y=(o.horizonte??600)+50+r()*200,k=.4+(y-600)/300;s+=B.barraca({x:-100+r()*2100,y,esc:k})}return s};
FUNDOS.cava=o=>{let s=ITENS.fundo({nome:'campo',horizonte:300,ceu:o.ceu,semente:o.semente,chao:'#B9643A'});
  for(let i=0;i<9;i++){const y=360+i*80;s+=R(-400,y,2720,80,S('#C26E40',-i*.04))+R(-400,y,2720,8,S('#C26E40',.12));}
  if(o.gente!==false){const r=U.rng(5);for(let i=0;i<180;i++){const y=380+Math.floor(r()*8)*80+70,x=r()*1920;s+=`<g transform="translate(${x.toFixed(0)} ${y})">${R(-3,-26,6,14,U.pick(r,['#C7D1D9','#E4D9C2','#8A5438','#B66B4E']))}${C(0,-30,4,U.pick(r,['#8A5438','#C68A62','#6E4029']))}${R(-3,-12,2.5,12,'#3A3632')}${R(.5,-12,2.5,12,'#3A3632')}</g>`}}
  return s};
FUNDOS.tribunal=o=>{let s=ITENS.fundo({nome:'interior',parede:'#C9A982',lambri:'#5A3A26',piso:'#4A3020',lambriY:520,lambriH:260});for(let x=-200;x<2200;x+=160)s+=R(x,520,8,260,'#4A2E1E');
  return s+R(560,420,800,360,'#5A3A26')+R(540,400,840,24,'#6B4A35')+ITENS.bandeira({x:1500,y:300,esc:1.2})};
FUNDOS.salaAula=o=>ITENS.fundo({nome:'interior',parede:'#E4DCC4',lambri:'#7A8F84',piso:'#8A6A4A'})+OB.lousa({x:700,y:180,w:560,texto:o.texto});
FUNDOS.cozinha=o=>{let s=ITENS.fundo({nome:'interior',parede:'#E9E4D8',lambri:'#E9E4D8',piso:'#B05A3A',lambriY:420,lambriH:440});for(let x=-400;x<2400;x+=46)s+=R(x,420,2,440,'#C9C3B6');for(let y=420;y<860;y+=46)s+=R(-400,y,2800,2,'#C9C3B6');
  return s+R(-400,560,2800,20,'#8FB0C8')+OB.geladeira({x:300,y:860})+OB.fogao({x:520,y:860})+R(720,720,500,140,'#D9D4C8')};
FUNDOS.noite=o=>{const nb=o.tipo||(typeof o.base==='string'?o.base:'cidade');o=Object.assign({},o);if(typeof o.base==='string')delete o.base;let s=ITENS.fundo(Object.assign({ceu:'noite',sol:false,corNuvem:'#3A4050',morro1:'#2E3A40',morro2:'#2A3438',coresMata:['#24302C','#2A3630'],acesos:true,lampioes:[300,960,1620]},o,{nome:nb}));return s+NT.estrelas({h:400})+NT.lua({x:o.lua?o.lua[0]:400,y:o.lua?o.lua[1]:160,r:34})+R(-400,-300,2720,1700,'#101318','opacity="'+(o.escuro??.22)+'"')};

Object.assign(ITENS,V,B,NT,OB,{grade:IG.grade,degraus:IG.degraus,rota:IG.rota,marcador:IG.marcador,terra:IG.terra});
BIB.CATALOGO={veiculos:Object.keys(V),construcoes:Object.keys(B),natureza:Object.keys(NT),objetos:Object.keys(OB),infograficos:['grade','degraus','rota','marcador','terra'],fundos:Object.keys(FUNDOS)};
})();
