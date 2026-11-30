/* =====================================================================
   EXTENSÕES 4 — (1) mapas com geografia real (Natural Earth, domínio público)
   (2) profundidade: camadas com paralaxe e primeiro plano
   (3) atuação: sentar e conversar, banco, mesa de bar, multidão de reação
   (4) construções sob medida reutilizáveis (prédio eclético com mansarda,
       igreja barroca, quiosque, bonde de burro, tílburi)
   ===================================================================== */
(function(){
'use strict';
const {U,ITENS,FUNDOS,pessoa,uid}=BIB,S=U.shade;
const N=v=>typeof v==='number'?(Math.round(v*10)/10).toString():v;
const R=(x,y,w,h,c,o='')=>`<rect x="${N(x)}" y="${N(y)}" width="${N(w)}" height="${N(h)}" fill="${c}" ${o}/>`;
const C=(x,y,r,c,o='')=>`<circle cx="${N(x)}" cy="${N(y)}" r="${N(r)}" fill="${c}" ${o}/>`;
const E=(x,y,rx,ry,c,o='')=>`<ellipse cx="${N(x)}" cy="${N(y)}" rx="${N(rx)}" ry="${N(ry)}" fill="${c}" ${o}/>`;
const P=(pts,c,o='')=>`<polygon points="${pts}" fill="${c}" ${o}/>`;
function G(e,inner){const m=e.vel||(e.mv?e.mv[0]:0),d=m?Math.sign(m)*(e.frente||1):(e.dir||1);const b=`translate(${e.x||0} ${e.y||0}) scale(${(e.esc||1)*d} ${e.esc||1})`;
  return `<g transform="${b}" data-b="${b}"${e.mv?` data-mv="${e.mv[0]},${e.mv[1]}"`:''}${e.vel?` data-vel="${e.vel}"`:''}>${inner}</g>`}

/* ---------------------------- MAPA REAL ----------------------------------
   {t:'mapaReal', bbox:[lonMin,latMin,lonMax,latMax], estilo:'escuro'|'claro',
    destaques:{BRA:'#E8A33A'}, estados:{RJ:'#C9573A'}, rios:true|nível(0-9),
    rotulos:['BRA','ARG'] ou true, marcadores:[{ll:[lon,lat],texto,lado}],
    rotas:[{pts:[[lon,lat],...],cor,de:1,ate:4}]  (desenha a rota entre os segundos de..ate do plano) } */
const ESTILOS={escuro:{mar:'#1F2D4A',terra:'#8E98A8',borda:'#C9D0DA',grade:'#2A3A5A',texto:'#F4F1EA',rio:'#5F8AB0',outros:'#7E889A'},
               claro:{mar:'#7FA6C4',terra:'#C9D7A8',borda:'#F4F1EA',grade:'#8FB2CC',texto:'#2B2420',rio:'#5F8AB0',outros:'#B9C79A'},
               papel:{mar:'#C9D3D0',terra:'#EFE3C8',borda:'#B8A888',grade:'#D6DCD8',texto:'#2B2420',rio:'#7FA0B8',outros:'#E4D6B8'}};
function projetor(b){const merc=la=>Math.log(Math.tan(Math.PI/4+la*Math.PI/360));const x0=b[0],x1=b[2],y0=merc(b[1]),y1=merc(b[3]);
  const sx=1920/(x1-x0),sy=1080/((y1-y0)*180/Math.PI),s=Math.min(sx,sy),cx=(x0+x1)/2,cy=(y0+y1)/2;
  return ([lo,la])=>[960+(lo-cx)*s,540-(merc(Math.max(-85,Math.min(85,la)))-cy)*180/Math.PI*s]}
const caminho=(pr,arr,fechar=true)=>'M'+arr.map(p=>pr(p).map(v=>v.toFixed(1)).join(',')).join('L')+(fechar?'Z':'');
ITENS.mapaReal=e=>{if(!window.GEO)return '';const st=Object.assign({},ESTILOS[e.estilo||'escuro'],e.cores||{}),b=e.bbox||[-75,-35,-33,6],pr=projetor(b);
  let s=R(-400,-300,2720,1700,st.mar);
  for(let lo=Math.ceil(b[0]/10)*10-20;lo<=b[2]+20;lo+=10)s+=`<path d="${caminho(pr,[[lo,-85],[lo,85]],false)}" stroke="${st.grade}" stroke-width="1.5" fill="none"/>`;
  for(let la=-80;la<=80;la+=10)s+=`<path d="${caminho(pr,[[b[0]-40,la],[b[2]+40,la]],false)}" stroke="${st.grade}" stroke-width="1.5" fill="none"/>`;
  const marg=15,dentro=c=>c.g.some(an=>an.some(([lo,la])=>lo>b[0]-marg&&lo<b[2]+marg&&la>b[1]-marg&&la<b[3]+marg));let terras='';
  for(const [iso,c] of Object.entries(GEO.paises)){if(!dentro(c))continue;const cor=(e.destaques||{})[iso]||(e.foco&&!e.foco.includes(iso)?st.outros:st.terra);
    terras+=`<path d="${c.g.map(a=>caminho(pr,a)).join('')}" fill="${cor}" stroke="${st.borda}" stroke-width="${e.bordaLarg||2}" stroke-linejoin="round"/>`}
  s+=terras;if(e._relevo)s+=`<g filter="url(#${e._relevo})" opacity="${e.relevoForca??.3}" style="mix-blend-mode:multiply">${terras.replace(/fill="[^"]*"/g,'fill="#fff"').replace(/stroke="[^"]*"/g,'stroke="none"')}</g>`;
  if(e.estados){for(const [uf,c] of Object.entries(GEO.estados)){const cor=e.estados[uf];s+=`<path d="${c.g.map(a=>caminho(pr,a)).join('')}" fill="${cor||'none'}" stroke="${st.borda}" stroke-width="1" opacity="${cor?1:.6}"/>`}}
  if(e.rios!==false){const lim=typeof e.rios==='number'?e.rios:6;for(const r of GEO.rios){if(r.r>lim)continue;for(const l of r.g)if(l.some(([lo,la])=>lo>b[0]&&lo<b[2]&&la>b[1]&&la<b[3]))s+=`<path d="${caminho(pr,l,false)}" stroke="${st.rio}" stroke-width="${Math.max(1.5,5-r.r*.5)}" fill="none" stroke-linecap="round"/>`}}
  const rot=e.rotulos===true?Object.keys(e.destaques||{}):(e.rotulos||[]);
  for(const iso of rot){const c=GEO.paises[iso];if(!c)continue;const [x,y]=pr(c.c);s+=`<text x="${x.toFixed(0)}" y="${y.toFixed(0)}" text-anchor="middle" font-family="Barlow Condensed,sans-serif" font-weight="800" font-size="${e.tamRotulo||34}" letter-spacing="3" fill="${st.texto}" opacity=".9">${(c.n||iso).toUpperCase()}</text>`}
  for(const r of (e.rotas||[])){const d=caminho(pr,r.pts,false);s+=`<path d="${d}" stroke="${r.cor||'#F4F1EA'}" stroke-width="${r.larg||5}" fill="none" stroke-linecap="round" stroke-dasharray="${r.tracejado?'14 10':'none'}" data-a="desenhar" data-de="${r.de??.6}" data-ate="${r.ate??3.5}"/>`}
  for(const m of (e.marcadores||[])){const [x,y]=pr(m.ll);s+=ITENS.marcador({x:+x.toFixed(0),y:+y.toFixed(0),texto:m.texto,lado:m.lado,tam:m.tam})}
  return s};

/* ---------------------- PROFUNDIDADE (paralaxe) --------------------------
   {t:'camada', prof:1.6, el:[...]}  prof>1 = mais perto (move mais que a câmera), <1 = mais longe.
   {t:'frente', tipo:'arbustos'|'folhas'|'multidao'|'poste', lado:'esq'|'dir'|'ambos'} = primeiro plano escuro nas bordas */
ITENS.camada=e=>`<g data-prof="${e.prof||1.5}">${(e.el||[]).map(x=>ITENS[x.t]?ITENS[x.t](x):'').join('')}</g>`;
ITENS.frente=e=>{const tipo=e.tipo||'arbustos',lados=e.lado==='ambos'||!e.lado?['esq','dir']:[e.lado];let s='';const cor=e.cor||'#2E3A2A';
  for(const l of lados){const x=l==='esq'?-120:2040,sg=l==='esq'?1:-1;
    if(tipo==='arbustos')s+=C(x+sg*60,1080,260,cor)+C(x+sg*240,1140,200,S(cor,.08))+C(x+sg*20,820,150,S(cor,-.05));
    else if(tipo==='folhas')for(let i=0;i<7;i++)s+=`<path d="M${x},${300+i*110} q${sg*260},${-60+i*8} ${sg*420},${40}" stroke="${cor}" stroke-width="${46-i*3}" fill="none" stroke-linecap="round"/>`;
    else if(tipo==='poste'){const px=l==='esq'?90:1830,c='#2A2624';s+=R(px-11,-60,22,1200,c)+R(px-20,980,40,120,c)+R(px-17,300,34,14,c)+`<path d="M${px-34},-60 L${px+34},-60 L${px+22},-150 L${px-22},-150Z" fill="${c}"/>`+R(px-18,-140,36,74,'#E7C77A','opacity=".35"')}
    else if(tipo==='multidao'){const chap=['coco','palha','nada','boina'];for(let i=0;i<3;i++){const px=l==='esq'?70+i*150:1850-i*150,c=S(cor,i*.04),hy=930+(i%2)*40,ch=chap[(i+(l==='esq'?0:1))%4];
      s+=`<path d="M${px-120},1200 L${px-110},${hy+120} Q${px-100},${hy+70} ${px-40},${hy+64} L${px+40},${hy+64} Q${px+100},${hy+70} ${px+110},${hy+120} L${px+120},1200Z" fill="${c}"/>`+R(px-22,hy+30,44,40,c)+E(px,hy,44,52,c);
      if(ch==='coco')s+=E(px,hy-38,62,12,c)+`<path d="M${px-40},${hy-38} Q${px-40},${hy-92} ${px},${hy-92} Q${px+40},${hy-92} ${px+40},${hy-38}Z" fill="${c}"/>`;
      else if(ch==='palha')s+=E(px,hy-36,80,12,c)+R(px-38,hy-70,76,36,c,'rx="6"');
      else if(ch==='boina')s+=E(px+8,hy-40,52,22,c)}}}
  return `<g data-prof="${e.prof||1.7}">${s}</g>`};

/* ---------------------------- ATUAÇÃO ------------------------------------ */
ITENS.banco=e=>G(e,R(0,-56,260,14,'#7A5A3C')+R(0,-96,260,10,'#7A5A3C')+R(10,-42,10,42,'#3A3532')+R(240,-42,10,42,'#3A3532')+R(10,-96,8,50,'#3A3532')+R(242,-96,8,50,'#3A3532'));
ITENS.mesaBar=e=>G(e,E(0,-110,90,14,'#7A5A3C')+R(-6,-110,12,110,'#3A3532')+E(0,-2,40,8,'#3A3532')+(e.copos?R(-30,-138,16,28,'#C9DDE0','opacity=".8"')+R(20,-134,14,24,'#E8C56A','opacity=".85"'):''));
/* conversa: duas pessoas sentadas frente a frente, falando e gesticulando */
ITENS.conversa=e=>{const h=e.h||300,a=Object.assign({},e.a||{}),b=Object.assign({},e.b||{});
  return G(Object.assign({},e,{esc:1}),ITENS.mesaBar({x:0,y:0,esc:h/300,copos:true})+pessoa(Object.assign({x:-h*.42,y:0,h,dir:1,sentado:true,fala:true,braco:'gesto',fase:0},a))+pessoa(Object.assign({x:h*.42,y:0,h,dir:-1,sentado:true,fala:true,braco:'segurar',fase:2.1},b)))};

/* ---------------------- CONSTRUÇÕES SOB MEDIDA ---------------------------- */
ITENS.predioEcletico=e=>{const w=e.w||360,h=e.h||420,c=e.cor||'#E9DCC4',an=e.andares||4;let s=R(0,-h,w,h,c)+R(0,-h,w,22,S(c,.1))+R(0,-h*.22,w,8,S(c,-.08));
  s+=`<path d="M-10,${-h} L${w*.08},${-h-90} L${w*.92},${-h-90} L${w+10},${-h}Z" fill="${e.mansarda||'#5E6A78'}"/>`;
  for(let i=0;i<3;i++)s+=`<path d="M${w*(.22+i*.28)-22},${-h-10} L${w*(.22+i*.28)-22},${-h-60} A22,22 0 0 1 ${w*(.22+i*.28)+22},${-h-60} L${w*(.22+i*.28)+22},${-h-10}Z" fill="${S(c,.15)}"/>`+R(w*(.22+i*.28)-12,-h-56,24,40,'#344731');
  if(e.cupula)s+=`<path d="M${w*.35},${-h-90} Q${w*.5},${-h-220} ${w*.65},${-h-90}Z" fill="${e.mansarda||'#5E6A78'}"/>`+R(w*.49,-h-200,6,46,'#3A3532');
  const cols=Math.max(3,Math.round(w/70));for(let a=0;a<an;a++)for(let k=0;k<cols;k++){const x=w*(k+.5)/cols,y=-h+40+a*(h-80)/an,wh=(h-80)/an*.62;
    s+=`<path d="M${x-14},${y+wh} L${x-14},${y+12} A14,14 0 0 1 ${x+14},${y+12} L${x+14},${y+wh}Z" fill="${a===an-1?'#3A2E28':'#344731'}"/>`;if(a===1)s+=R(x-20,y+wh-4,40,5,'#2E2A28')}
  return G(e,s)};
ITENS.igrejaBarroca=e=>{const c=e.cor||'#EDE4D3',sh=S(c,-.1);let s=R(-160,-300,320,300,c)+`<path d="M-160,-300 Q-120,-380 -60,-360 Q0,-440 60,-360 Q120,-380 160,-300Z" fill="${c}"/>`+C(0,-330,26,'#3A3E52');
  for(const x of [-250,170])s+=R(x,-460,80,460,c)+R(x+60,-460,20,460,sh)+`<path d="M${x},-460 Q${x+40},-540 ${x+80},-460Z" fill="${e.cupula||'#5E8A8A'}"/>`+R(x+38,-560,4,40,'#3A3532')+R(x+30,-548,20,4,'#3A3532')+`<path d="M${x+22},-380 L${x+22},-410 A18,18 0 0 1 ${x+58},-410 L${x+58},-380Z" fill="#3A3E52"/>`;
  s+=`<path d="M-40,0 L-40,-110 A40,40 0 0 1 40,-110 L40,0Z" fill="#4A3326"/>`+R(-170,-160,340,10,sh)+R(-180,-6,360,10,sh);return G(e,s)};
ITENS.quiosque=e=>G(e,R(-60,-200,120,200,e.cor||'#3F6A4A')+`<path d="M-100,-200 Q0,-290 100,-200Z" fill="${S(e.cor||'#3F6A4A',-.15)}"/>`+R(-50,-150,100,60,'#E7C77A','opacity=".85"')+R(-70,-90,140,12,'#6B4E34'));
ITENS.bondeBurro=e=>{const c=e.cor||'#B08A3E';let s=`<g transform="translate(330 0)">${ITENS.cavalo({x:0,y:0,esc:.55,cor:'#6E6358',anda:!!(e.vel||e.mv)})}</g>`;
  s+=R(240,-60,70,5,'#3A3532')+R(-60,-170,300,120,c)+R(-70,-186,320,18,'#3A3532')+[0,1,2,3].map(i=>R(-44+i*70,-158,50,44,'#C9D6D6')).join('')+R(-60,-60,300,14,S(c,-.2));
  for(const x of [-10,190])s+=`<g transform="translate(${x} -22)"><g data-a="giro">${C(0,0,22,'#2E2A28')}${C(0,0,8,'#8A8278')}</g></g>`;return G(e,s)};
ITENS.tilburi=e=>{let s=`<g transform="translate(200 0)">${ITENS.cavalo({x:0,y:0,esc:.55,cor:'#4A3A30',anda:!!(e.vel||e.mv)})}</g>`;
  s+=`<path d="M-60,-120 Q30,-200 110,-120 L110,-70 L-60,-70Z" fill="#2E2A28"/>`+R(-60,-80,170,20,'#5A3F2A')+`<g transform="translate(40 -40)"><g data-a="giro">${C(0,0,42,'none','stroke="#2E2A28" stroke-width="6"')}${C(0,0,6,'#2E2A28')}</g></g>`+R(110,-90,80,5,'#3A3532');
  if(e.passageiro)s+=pessoa(Object.assign({x:40,y:-60,h:140,dir:1,sentado:true,paleto:'#2F2A27',chapeu:'cartola',bigode:true},e.passageiro));return G(e,s)};
ITENS.multidaoReacao=e=>ITENS.multidao(Object.assign({},e,{braco:'mix',fala:.7,cls:'balanco'}));
/*__*/BIB.CATALOGO.v7=['mapaReal','camada','frente','banco','mesaBar','conversa','predioEcletico','igrejaBarroca','quiosque','bondeBurro','tilburi'];BIB.CATALOGO.fundos=Object.keys(FUNDOS);

/* gráfico de barras que cresce (infográfico no estilo das referências): {t:'barras', dados:[['1902',984],['1904',48]], x,y,w,h, cor, destaque:1, unidade} */
ITENS.barras=e=>{const d=e.dados||[],n=d.length,W=e.w||1100,H=e.h||520,x0=e.x??410,y0=e.y??860,mx=e.max||Math.max(...d.map(v=>v[1])),bw=W/n*.56,cor=e.cor||'#D9A441';
  let s=R(x0-30,y0,W+60,5,'#F4F1EA','opacity=".85"');
  d.forEach(([lab,v],i)=>{const bx=x0+W/n*(i+.22),bh=H*v/mx,c=i===e.destaque?(e.corDestaque||'#C9573A'):cor,de=(e.de??.5)+i*(e.passo??.35);
    s+=`<g data-a="crescer" data-base="${y0}" data-de="${de}" data-ate="${de+.8}">${R(bx,y0-bh,bw,bh,c)}</g><text data-a="surgir" data-de="${de+.7}" opacity="0" x="${N(bx+bw/2)}" y="${N(y0-bh-18)}" text-anchor="middle" font-family="Barlow Condensed,sans-serif" font-weight="800" font-size="${e.tamValor||46}" fill="#F4F1EA">${(e.fmt?e.fmt(v):v.toLocaleString('pt-BR'))}${e.unidade||''}</text>`;
    s+=`<text x="${N(bx+bw/2)}" y="${N(y0+52)}" text-anchor="middle" font-family="Barlow Condensed,sans-serif" font-weight="700" font-size="38" fill="#F4F1EA" opacity=".9">${lab}</text>`});
  if(e.titulo)s+=`<text x="${N(x0+W/2)}" y="${N(y0-H-90)}" text-anchor="middle" font-family="Fraunces,serif" font-weight="700" font-size="52" fill="#F4F1EA">${e.titulo}</text>`;
  return s};
BIB.CATALOGO.v7.push('barras');
})();
