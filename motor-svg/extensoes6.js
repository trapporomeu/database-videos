/* =====================================================================
   EXTENSÕES 6 (v9) — peças de AÇÃO, para nenhum plano ficar parado.
   Medido nos vídeos de referência: em 4 s, 7–13 % da tela se mexe (mediana) e quase nenhum plano fica parado;
   as cenas mostram gente fazendo coisas, objetos que se transformam para explicar números, insetos, líquidos, portas.
   Peças: mosquito, enxame, jato (líquido escorrendo), bancadaLab (frascos borbulhando), pictograma (ícones que
   somem com contador), vassouraMarcha (caricatura: vassouras/seringas marchando), telaMosquiteiro, porta (abre),
   miasma (névoa que gira). Animações novas no motor.js: zumbir, fluir, bolha, sumir, contar, janela, abrir.
   ===================================================================== */
(function(){
'use strict';
const {U,ITENS}=BIB,S=U.shade;
const N=v=>typeof v==='number'?(Math.round(v*10)/10).toString():v;
const R=(x,y,w,h,c,o='')=>`<rect x="${N(x)}" y="${N(y)}" width="${N(w)}" height="${N(h)}" fill="${c}" ${o}/>`;
const C=(x,y,r,c,o='')=>`<circle cx="${N(x)}" cy="${N(y)}" r="${N(r)}" fill="${c}" ${o}/>`;
const E=(x,y,rx,ry,c,o='')=>`<ellipse cx="${N(x)}" cy="${N(y)}" rx="${N(rx)}" ry="${N(ry)}" fill="${c}" ${o}/>`;
const L=(x1,y1,x2,y2,c,w,o='')=>`<line x1="${N(x1)}" y1="${N(y1)}" x2="${N(x2)}" y2="${N(y2)}" stroke="${c}" stroke-width="${N(w)}" stroke-linecap="round" ${o}/>`;
const G=(e,s)=>`<g transform="translate(${e.x||0} ${e.y||0})${e.esc?` scale(${e.esc})`:''}${e.dir===-1?' scale(-1 1)':''}">${s}</g>`;

/* MOSQUITO (Aedes: corpo escuro com listras brancas, pernas longas, asas translúcidas que batem). Voa em oito: raio = amplitude (0 = pousado) */
const mosq=(ph)=>{let s='';
  for(const [a,b] of [[-34,46],[-6,54],[22,50]])s+=`<path d="M0,6 L${a*.7},${-4} L${a},${b}" fill="none" stroke="#2A2622" stroke-width="2.4" stroke-linejoin="round"/>`;
  s+=`<g data-a="passaro" data-ph="${ph.toFixed(2)}"><ellipse cx="-6" cy="-14" rx="30" ry="9" fill="#E9EEF0" opacity=".55" transform="rotate(-28 -6 -14)"/><ellipse cx="2" cy="-12" rx="26" ry="8" fill="#F4F7F8" opacity=".5" transform="rotate(-12 2 -12)"/></g>`;
  s+=E(-26,4,24,8,'#2A2622','transform="rotate(10 -26 4)"');for(const x of [-38,-28,-18])s+=R(x,-3,3,14,'#E9E4D8','opacity=".85" transform="rotate(10 -26 4)"');
  s+=E(4,0,12,9,'#3A342E')+C(17,-2,7,'#2A2622')+L(22,-1,44,8,'#2A2622',2.2)+C(19,-4,2.2,'#C9573A');
  return s};
ITENS.mosquito=e=>{const ph=(e.semente||1)*1.7,r=e.raio??40;return `<g transform="translate(${e.x||0} ${e.y||0}) scale(${(e.esc||1)*(e.dir===-1?-1:1)} ${e.esc||1})"><g${r?` data-a="zumbir" data-r="${r}" data-ph="${ph.toFixed(2)}"`:''}>${mosq(ph)}</g></g>`};
ITENS.enxame=e=>{const r=U.rng(e.semente||5),n=e.n||14,R0=e.raio||220;let s='';
  for(let i=0;i<n;i++){const a=r()*6.28,d=Math.sqrt(r())*R0;s+=ITENS.mosquito({x:(e.x||0)+Math.cos(a)*d,y:(e.y||0)+Math.sin(a)*d*.6,esc:(e.esc||.35)*(.7+r()*.5),raio:(e.voo||60)*(.6+r()*.8),semente:i+1,dir:r()<.5?1:-1})}
  return s};

/* JATO: líquido saindo de (x,y) e caindo em (x+dx, y+dy) — água de balde, petróleo na caixa d'água. Traço que corre + respingo */
ITENS.jato=e=>{const dx=e.dx??160,dy=e.dy??220,c=e.cor||'#8FB8C8',w=e.larg||14,d=`M0,0 Q${N(dx*.75)},${N(-dy*.12)} ${N(dx)},${N(dy)}`;
  let s=`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" opacity=".55"/>`;
  s+=`<path d="${d}" fill="none" stroke="${S(c,.25)}" stroke-width="${N(w*.45)}" stroke-linecap="round" stroke-dasharray="${N(w*2.2)} ${N(w*1.6)}" data-a="fluir" data-v="${e.vel||260}"/>`;
  for(let i=0;i<5;i++)s+=`<g data-a="bolha" data-sobe="${-24-i*5}" data-per="${(.55+i*.13).toFixed(2)}" data-ph="${(i*1.3).toFixed(2)}"><circle cx="${N(dx+(i-2)*9)}" cy="${N(dy)}" r="${N(w*.35)}" fill="${S(c,.2)}"/></g>`;
  return `<g transform="translate(${e.x||0} ${e.y||0})">${s}</g>`};

/* BANCADA DE LABORATÓRIO: frascos com líquido colorido que borbulha, microscópio, tubos. {x,y,w} (y = tampo) */
ITENS.bancadaLab=e=>{const w=e.w||700,r=U.rng(e.semente||3);let s=R(0,0,w,26,'#6B4E34')+R(0,26,w,8,'#4A3326')+R(20,34,16,200,'#4A3326')+R(w-36,34,16,200,'#4A3326');
  const cores=['#7FB069','#D9A441','#C9573A','#6FA3C9','#B58AC9'];let x=40;
  while(x<w-90){const tipo=r(),c=U.pick(r,cores);
    if(tipo<.45){const h=70+r()*40;s+=R(x+14,-h-30,16,32,'#DCE8EA','opacity=".8"')+`<path d="M${x},0 L${x+12},${-h+10} L${x+32},${-h+10} L${x+44},0Z" fill="#DCE8EA" opacity=".75"/><path d="M${x+4},0 L${x+10},-30 L${x+34},-30 L${x+40},0Z" fill="${c}"/>`;
      for(let i=0;i<3;i++)s+=`<g data-a="bolha" data-sobe="${-(h+20)}" data-per="${(1.1+r()*.9).toFixed(2)}" data-ph="${(r()*6).toFixed(2)}"><circle cx="${N(x+18+r()*10)}" cy="-14" r="${N(3+r()*3)}" fill="#FFFFFF" opacity=".75"/></g>`;x+=70}
    else if(tipo<.75){for(let i=0;i<4;i++){const cc=U.pick(r,cores);s+=R(x+i*16,-64,11,64,'#DCE8EA','opacity=".8" rx="5"')+R(x+i*16,-30,11,30,cc,'rx="5"')}s+=R(x-6,-40,70,8,'#8A8178');x+=90}
    else{s+=R(x,-14,70,14,'#3A3532')+R(x+26,-110,14,96,'#3A3532')+`<path d="M${x+33},-110 l30,-40 l12,8 l-28,40Z" fill="#4A4440"/>`+C(x+70,-152,9,'#6FA3C9');x+=110}}
  return `<g transform="translate(${e.x||0} ${e.y||0})${e.esc?` scale(${e.esc})`:''}">${s}</g>`};

/* PICTOGRAMA QUE SOME (número que cai, no estilo dos infográficos da referência): grade de bonecos; de 'de' a 'ate' (s do plano)
   os ícones vão apagando até sobrar 'fim' (fração). contador {v0,v1,x,y,tam,sufixo} conta junto; anos [[t,'1902'],[t,'1903'],...] */
ITENS.pictograma=e=>{const cols=e.cols||20,rows=e.rows||5,gx=e.gx||62,gy=e.gy||92,tam=e.tam||1,n=cols*rows,fica=Math.max(1,Math.round(n*(e.fim??.05))),r=U.rng(e.semente||9),
    de=e.de??1,ate=e.ate??6,cor=e.cor||'#E8B347',x0=e.x??(960-cols*gx/2+gx/2),y0=e.y??330;
  const ord=[...Array(n).keys()].sort(()=>r()-.5),q={};ord.slice(0,n-fica).forEach((k,j)=>{q[k]=de+(ate-de)*(j/(n-fica))+r()*.15});
  const ic=`<circle cx="0" cy="-58" r="11" fill="${cor}"/><path d="M-14,-42 Q0,-48 14,-42 L16,-12 L8,-12 L8,0 L-8,0 L-8,-12 L-16,-12Z" fill="${cor}"/>`;
  let s='';for(let k=0;k<n;k++){const cx=x0+(k%cols)*gx,cy=y0+Math.floor(k/cols)*gy;
    s+=`<g transform="translate(${N(cx)} ${N(cy)}) scale(${tam})"${k in q?` data-a="sumir" data-de="${q[k].toFixed(2)}"`:''}>${ic}</g>`}
  const c=e.contador;if(c)s+=`<text data-a="contar" data-v0="${c.v0}" data-v1="${c.v1}" data-de="${de}" data-ate="${ate}" data-suf="${c.sufixo||''}" x="${c.x??960}" y="${c.y??260}" text-anchor="middle" font-family="Bricolage Grotesque,sans-serif" font-weight="800" font-size="${c.tam||110}" fill="#FBF7EE" stroke="#2B2018" stroke-width="${N((c.tam||110)*.12)}" stroke-linejoin="round" paint-order="stroke">${c.v0}${c.sufixo||''}</text>`;
  (e.anos||[]).forEach(([t,txt],i,a)=>{const t1=i+1<a.length?a[i+1][0]:1e9;s+=`<text data-a="janela" data-de="${t}" data-ate="${t1}" opacity="0" x="${e.anosX??960}" y="${e.anosY??(y0+rows*gy+40)}" text-anchor="middle" font-family="Barlow Condensed,sans-serif" font-weight="800" font-size="${e.anosTam||58}" fill="#E8B347" letter-spacing="4">${txt}</text>`});
  return s};

/* CARICATURA: vassoura/seringa com perninhas e quepe marchando (exército da charge). {x,y,h,vel,tipo:'vassoura'|'seringa',fase} */
ITENS.vassouraMarcha=e=>{const h=e.h||220,u=h/100,ph=e.fase||0,v=e.vel??60;const tipo=e.tipo||'vassoura';
  const perna=k=>`<g transform="translate(${N((k?5:-5)*u)} ${N(-26*u)})"><g data-a="perna" data-ph="${(ph+(k?0:Math.PI)).toFixed(2)}">${R(-1.6*u,0,3.2*u,24*u,'#2A2622','rx="1"')}${R(-2*u,23*u,8*u,3*u,'#2A2622','rx="1"')}</g></g>`;
  let corpo;
  if(tipo==='seringa')corpo=R(-9*u,-96*u,18*u,62*u,'#E9EEF0','rx="2" stroke="#7A8488" stroke-width="'+N(u*1.2)+'"')+R(-7*u,-70*u,14*u,34*u,'#C9573A','opacity=".75"')+R(-12*u,-100*u,24*u,5*u,'#9AA4A8')+R(-2*u,-122*u,4*u,22*u,'#9AA4A8')+L(0,-34*u,0,-18*u,'#7A8488',u*1.2)+L(0,-18*u,0,-2*u,'#BFC7CA',u*.8);
  else corpo=R(-2.2*u,-120*u,4.4*u,80*u,'#A0784E','rx="2"')+`<path d="M${N(-14*u)},${N(-26*u)} L${N(-7*u)},${N(-42*u)} L${N(7*u)},${N(-42*u)} L${N(14*u)},${N(-26*u)}Z" fill="#D9BE84"/>`+R(-8*u,-44*u,16*u,4*u,'#8A5A3C');
  const olhos=C(-3*u,-62*u,1.6*u,'#2A2622')+C(4*u,-62*u,1.6*u,'#2A2622');
  const quepe=R(-7*u,(tipo==='seringa'?-108:-128)*u,14*u,8*u,'#2F3D55','rx="1"')+R(4*u,(tipo==='seringa'?-102:-122)*u,7*u,2*u,'#1F2838');
  return `<g transform="translate(${e.x||0} ${e.y||0})" data-b="translate(${e.x||0} ${e.y||0})" data-vel="${v}"><g data-a="passo" data-ph="${ph}" data-h="${h}">${E(0,1*u,12*u,2*u,'#2B1D12','opacity=".2"')}${perna(0)}${perna(1)}${corpo}${olhos}${quepe}</g></g>`};

/* TELA DE MOSQUITEIRO sobre a cama (isolamento dos doentes). {x,y,w,h} — y = chão; balança de leve */
ITENS.telaMosquiteiro=e=>{const w=e.w||360,h=e.h||330;let s=`<path d="M${-w*.1},0 L${w*.05},${-h} L${w*.95},${-h} L${w*1.1},0Z" fill="#F4F7F8" opacity=".32"/>`;
  for(let i=0;i<=12;i++){const t=i/12;s+=L(-w*.1+t*w*1.2,0,w*.05+t*w*.9,-h,'#FFFFFF',1.2,'opacity=".35"')}
  for(let j=1;j<8;j++){const t=j/8;s+=L(-w*.1+w*.15*t,-h*t,w*1.1-w*.15*t,-h*t,'#FFFFFF',1,'opacity=".25"')}
  s+=R(w*.05,-h-10,w*.9,10,'#C9C3B6');
  return `<g transform="translate(${e.x||0} ${e.y||0})"><g data-a="bandeira" data-ph="${e.fase||0}">${s}</g></g>`};

/* PORTA que abre em 'de' (s do plano): batente, folha que gira, interior escuro. {x,y(chão),w,h,cor,de,dur} */
ITENS.porta=e=>{const w=e.w||200,h=e.h||360,c=e.cor||'#6B4E34';
  let s=R(-12,-h-12,w+24,h+12,S(c,-.25))+R(0,-h,w,h,'#2A2420');
  // dentro: quem aparece quando a porta abre (uma peça qualquer, em coordenadas da cena), desenhada entre o vão escuro e a folha
  const dentro=e.dentro?(ITENS[e.dentro.t]||(()=>''))(e.dentro):'';
  const folha=`<g data-a="abrir" data-de="${e.de??1}" data-dur="${e.dur??.8}" data-ate="${e.ate??.25}">${R(0,-h,w,h,c)}${R(w*.12,-h*.9,w*.76,h*.36,S(c,-.1))}${R(w*.12,-h*.46,w*.76,h*.38,S(c,-.1))}${C(w*.84,-h*.48,6,'#D9BE84')}</g>`;
  const T=`translate(${e.x||0} ${e.y||0})`;
  return `<g transform="${T}">${s}</g>${dentro}<g transform="${T}">${folha}</g>`};

/* MIASMA ("ar podre"): névoa esverdeada que gira e se desloca rente ao chão. {x,y,n,larg,cor} */
ITENS.miasma=e=>{const r=U.rng(e.semente||4),n=e.n||9,larg=e.larg||1600,c=e.cor||'#9AA67A';let s='';
  for(let i=0;i<n;i++){const x=(e.x||960)-larg/2+larg*i/(n-1)+(r()-.5)*80,y=(e.y||860)-r()*120,rx=140+r()*120;
    s+=`<g transform="translate(${N(x)} ${N(y)})"><g data-a="zumbir" data-r="${N(50+r()*60)}" data-ph="${(r()*6).toFixed(2)}" data-lento="1">${E(0,0,rx,rx*.38,c,`opacity="${(.34+r()*.18).toFixed(2)}"`)}${E(rx*.3,-rx*.12,rx*.5,rx*.2,S(c,.15),'opacity=".3"')}</g></g>`}
  return s};

BIB.CATALOGO.v9=['mosquito','enxame','jato','bancadaLab','pictograma','vassouraMarcha','telaMosquiteiro','porta','miasma'];
})();
