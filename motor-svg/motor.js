/* =====================================================================
   MOTOR: lê o roteiro (lista de planos) e desenha o quadro do tempo t.
   Determinístico: renderAt(t) sempre gera a mesma imagem para o mesmo t
   (necessário para gravar o vídeo quadro a quadro).
   ===================================================================== */
(function(global){
'use strict';
const {U,ITENS}=global.BIB,NS='http://www.w3.org/2000/svg';
const $=id=>document.getElementById(id);
const M={planos:[],total:0,atual:-1,g:null,anims:[],movs:[],ov:{}};

M.init=function(roteiro){
  M.rot=roteiro;M.planos=roteiro.planos;let t=0;
  M.planos.forEach((p,i)=>{p.i=i;p.t0=t;p.dur=p.dur||5;t+=p.dur});
  M.total=t;M.cam=$('cam');
  ['fade','dim','card','cn','ct','plate','pn','pr','papel','ps','pt','chamada','kt','ks','pergunta'].forEach(k=>M.ov[k]=$(k));
  // capítulos = planos com cartão
  M.capitulos=M.planos.filter(p=>p.cartao).map(p=>({t:p.t0,num:p.cartao.num,titulo:p.cartao.titulo}));
  return M;
};
function construir(p){
  if(M.g)M.g.remove();
  const g=document.createElementNS(NS,'g');
  g.innerHTML=(p.el||[]).map(e=>{const f=ITENS[e.t];if(!f){console.warn('tipo desconhecido',e.t);return ''}return f(e)}).join('')+
    (p.tom?`<rect x="-400" y="-300" width="2720" height="1700" fill="${p.tom[0]}" opacity="${p.tom[1]}" data-tom="1"/>`:'');
  // fogo é luz: o escurecimento de noite ('tom') não cobre o fogo — máscara com o recorte das peças data-luz (acompanha a animação via <use>)
  const luzes=[...g.querySelectorAll('[data-luz]')],toms=[...g.querySelectorAll('[data-tom]')];
  if(luzes.length&&toms.length){const id='luz'+(++M._nl||(M._nl=1));
    luzes.forEach((el,i)=>el.id=id+'_'+i);
    const mk=document.createElementNS(NS,'g');
    mk.innerHTML=`<defs><filter id="${id}f"><feColorMatrix type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 1 0"/></filter><mask id="${id}m" maskUnits="userSpaceOnUse" x="-400" y="-300" width="2720" height="1700"><rect x="-400" y="-300" width="2720" height="1700" fill="#fff"/><g filter="url(#${id}f)">${luzes.map((el,i)=>`<use href="#${id}_${i}"/>`).join('')}</g></mask></defs>`;
    g.insertBefore(mk,g.firstChild);toms.forEach(t=>t.setAttribute('mask',`url(#${id}m)`))}
  M.cam.appendChild(g);M.g=g;M.atual=p.i;
  M.movs=[...g.querySelectorAll('[data-mv]')].map(el=>{const [dx,dy]=el.dataset.mv.split(',').map(Number);return{el,dx,dy,b:el.dataset.b||el.getAttribute('transform')||''}});
  M.vels=[...g.querySelectorAll('[data-vel]')].map(el=>({el,v:+el.dataset.vel,b:el.dataset.b||el.getAttribute('transform')||''}));
  M.profs=[...g.querySelectorAll('[data-prof]')].map(el=>({el,p:+el.dataset.prof}));
  M.anims=[...g.querySelectorAll('[data-a]')].map(el=>({el,a:el.dataset.a,ph:+el.dataset.ph||0,esc:+el.dataset.esc||1}));
}
const TAU=Math.PI*2,S=Math.sin;
function animar(t,lt=t){
  for(const q of M.anims){const {el,a,ph}=q;let tr='';
    switch(a){
      /* ciclos medidos na referência: passo 0,63 s (ciclo 1,26 s), pernas ±19° (abertura medida 0,25–0,37 da altura, descontado o pé), cabeça sobe/desce ~1,2 % da altura */
      case 'perna':tr=`rotate(${(19*S(t*TAU/1.26+ph)).toFixed(2)})`;break;
      case 'braco':tr=`rotate(${(-9*S(t*TAU/1.26+ph)).toFixed(2)})`;break;
      case 'passo':{const h=+el.dataset.h||100;tr=`translate(0 ${(-.012*h*(1-Math.abs(S(t*TAU/1.26+ph)))).toFixed(2)})`;break}
      case 'pernaC':tr=`rotate(${(40*S(t*TAU/.62+ph)).toFixed(2)})`;break;
      case 'bracoC':tr=`rotate(${(-38*S(t*TAU/.62+ph)).toFixed(2)})`;break;
      case 'pulo':{const h=+el.dataset.h||100;tr=`translate(0 ${(-.03*h*Math.abs(S(t*TAU/.62+ph))).toFixed(2)})`;break}
      case 'cavar':{const k=(1-Math.cos(t*TAU/1.6+ph))/2;tr=`rotate(${(-40*k).toFixed(2)})`;break}
      case 'aperto':tr=`rotate(${(6*S(t*TAU/.5+ph)).toFixed(2)})`;break;
      case 'gesto':{const k=S(t*TAU/1.7+ph)*.6+S(t*TAU/.9+ph*2)*.4;tr=`rotate(${(14*k).toFixed(2)})`;break}
      case 'falar':{const k=S(t*TAU/1.3+ph)*.7+S(t*TAU/.55+ph)*.3;tr=`rotate(${(2.5*k).toFixed(2)} ${el.dataset.ox} ${el.dataset.oy})`;break}
      case 'cavalo':tr=`rotate(${(24*S(t*TAU/.9+ph)).toFixed(2)})`;break;
      case 'remo':tr=`rotate(${(30*S(t*TAU/2+ph)).toFixed(2)})`;break;
      case 'balancoAgua':tr=`translate(0 ${(3*S(t*TAU/3+ph)).toFixed(2)}) rotate(${(.6*S(t*TAU/4+ph)).toFixed(2)})`;break;
      case 'bandeira':tr=`skewY(${(4*S(t*TAU/1.4+ph)).toFixed(2)})`;break;
      case 'passaro':tr=`scale(1 ${(1-.8*Math.abs(S(t*TAU/.5+ph))).toFixed(2)})`;break;
      case 'giro':tr=`rotate(${((t*90+ph*57)%360).toFixed(1)})`;break;
      case 'picar':{const k=(1-Math.cos(t*TAU/1.8+ph))/2;tr=`rotate(${(-25-140*Math.pow(k,1.6)).toFixed(2)})`;break}
      case 'acenar':tr=`rotate(${(-12+16*S(t*TAU/1+ph)).toFixed(2)})`;break;
      case 'pular':tr=`translate(0 ${(-14*Math.abs(S(t*TAU/1.1+ph))).toFixed(2)})`;break;
      case 'respirar':{const k=S(t*TAU/3.4+ph),w=S(t*TAU/7.3+ph*1.3);tr=`rotate(${(1.3*w).toFixed(2)}) scale(${(1-.004*k).toFixed(4)} ${(1+.014*k).toFixed(4)})`;break}
      /* v9: insetos, líquidos, bolhas, ícones que somem, contadores, legendas que trocam, portas */
      case 'zumbir':{const r=+el.dataset.r||40,P=el.dataset.lento?7.5:1.9,a=t*TAU/P+ph;tr=`translate(${(r*S(a)+r*.25*S(a*3.1+ph)).toFixed(1)} ${(.6*r*S(2*a+ph)).toFixed(1)})`;break}
      case 'fluir':el.setAttribute('stroke-dashoffset',(-t*(+el.dataset.v||260)).toFixed(1));continue;
      case 'bolha':{const per=+el.dataset.per||1,k=((t/per+ph)%1+1)%1;tr=`translate(0 ${((+el.dataset.sobe||-60)*k).toFixed(1)})`;el.setAttribute('opacity',Math.sin(Math.PI*k).toFixed(2));break}
      case 'sumir':el.setAttribute('opacity',(1-.86*U.clamp((lt-(+el.dataset.de||0))/.3)).toFixed(3));continue;
      case 'contar':{const d=el.dataset,k=U.ease(U.clamp((lt-(+d.de||0))/((+d.ate||1)-(+d.de||0)))),v=+d.v0+(+d.v1-+d.v0)*k;el.textContent=Math.round(v).toLocaleString('pt-BR')+(d.suf||'');continue}
      case 'janela':{const d=el.dataset;el.setAttribute('opacity',lt>=+d.de&&lt<+d.ate?U.clamp((lt-+d.de)/.25).toFixed(3):0);continue}
      case 'abrir':{const d=el.dataset,k=U.ease(U.clamp((lt-(+d.de||0))/(+d.dur||.8)));tr=`scale(${(1-(1-(+d.ate||.25))*k).toFixed(3)} 1)`;break}
      case 'balanco':tr=`translate(0 ${(-3-3*S(t*TAU/4.8+ph)).toFixed(2)})`;break;
      case 'labareda':{const k=S(t*TAU*3.7+ph),k2=S(t*TAU*6.1+ph*1.7);tr=`scale(${(1-.05*k).toFixed(3)} ${(1+.13*k+.04*k2).toFixed(3)}) skewX(${(3*S(t*TAU*1.3+ph)).toFixed(2)})`;break}
      case 'brasa':{const k=((t/2.6+ph)%1+1)%1;tr=`translate(${(12*S(t*2+ph*5)).toFixed(1)} ${(-160*k).toFixed(1)})`;el.setAttribute('opacity',Math.sin(Math.PI*k).toFixed(2));break}
      case 'chama':{const k=S(t*TAU*2.6+ph);tr=`scale(${(.96-.05*k).toFixed(3)} ${(.97+.14*k).toFixed(3)}) skewX(${(5*S(t*TAU*1.9+ph)).toFixed(2)})`;break}
      case 'fumaca':{const k=((t/5+ph)%1+1)%1;tr=`translate(${(70*k).toFixed(1)} ${(-420*k*q.esc).toFixed(1)}) scale(${(.5+2.1*k).toFixed(3)})`;
        el.setAttribute('opacity',(k<.15?k/.15*.55:.55*(1-(k-.15)/.85)).toFixed(3));break}
      case 'poeira':{const k=((t/3.6+ph)%1+1)%1;tr=`translate(${(-30*k).toFixed(1)} ${(-160*k).toFixed(1)}) scale(${(.4+1.4*k).toFixed(3)})`;
        el.setAttribute('opacity',(k<.2?k/.2*.55:.55*(1-(k-.2)/.8)).toFixed(3));break}
      case 'chuva':tr=`translate(${(-8*((t*3)%1)).toFixed(1)} ${(60*((t*3)%1)).toFixed(1)})`;break;
      case 'tracejado':el.setAttribute('stroke-dashoffset',(-t*40).toFixed(1));continue;
      case 'arco':{const d=el.dataset,per=+d.per,k=((t/per+ph)%1+1)%1,x=+d.x0+(+d.x1-+d.x0)*k,y=+d.y0+(+d.y1-+d.y0)*k-(+d.alt)*4*k*(1-k);
        el.setAttribute('transform',`translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${(k*540).toFixed(0)})`);el.setAttribute('opacity',k>.97?0:1);continue}
      case 'clarao':{const per=+el.dataset.per||1.3,k=((t/per+ph)%1+1)%1;el.setAttribute('opacity',k<.08?1:0);continue}
      case 'lanceta':{const k=(1-Math.cos(t*TAU/2.4+ph))/2;tr=`translate(${(-30*k).toFixed(1)} ${(40*k).toFixed(1)})`;break}
      case 'arremessar':{const k=((t/1.6+ph/TAU)%1+1)%1,a=k<.6?-30-120*(k/.6):-150+150*((k-.6)/.4);tr=`rotate(${a.toFixed(1)})`;break}
      case 'discursar':{const k=S(t*TAU/2.2+ph)*.6+S(t*TAU/1.1+ph)*.4;tr=`rotate(${(-120+25*k).toFixed(1)})`;break}
      /* desenho progressivo de linhas (rotas de mapa): usa o tempo local do plano */
      case 'desenhar':{if(!q.len){try{q.len=el.getTotalLength()}catch(e){q.len=2000}}const d=el.dataset,k=U.ease(U.clamp((lt-(+d.de||0))/((+d.ate||3)-(+d.de||0))));
        if(el.getAttribute('stroke-dasharray')&&el.getAttribute('stroke-dasharray')!=='none'&&!q.tr){el.setAttribute('opacity',k.toFixed(3));continue}
        q.tr=1;el.setAttribute('stroke-dasharray',q.len.toFixed(1));el.setAttribute('stroke-dashoffset',(q.len*(1-k)).toFixed(1));continue}
      /* animação genérica com início e duração (explosões, fumaça de canhão, entradas): data-de, data-dur, data-per (repete),
         data-tx/ty (deslocamento), data-s0/s1 (escala), data-o0/o1 (opacidade), data-ox/oy (origem) */
      case 'tween':{const d=el.dataset,de=+d.de||0,du=+d.dur||1,per=+d.per||0;let x=lt-de;if(per>0)x=((x%per)+per)%per;
        if(x<0||(!per&&x>du&&+(d.o1??1)===0)){el.setAttribute('opacity',0);continue}
        const k=U.clamp(x/du),q=1-Math.pow(1-k,2.2),s=+(d.s0??1)+(+(d.s1??1)-+(d.s0??1))*q,o=+(d.o0??1)+(+(d.o1??1)-+(d.o0??1))*k,ox=+d.ox||0,oy=+d.oy||0;
        el.setAttribute('opacity',Math.max(0,o).toFixed(3));tr=`translate(${(ox+(+d.tx||0)*q).toFixed(1)} ${(oy+(+d.ty||0)*q).toFixed(1)}) scale(${s.toFixed(3)})`;break}
      case 'cair':{const d=el.dataset,h=+d.h||1200;tr=`translate(${(-(+d.dx||0)*((t*+d.v)%h)/h).toFixed(1)} ${((t*+d.v+(+d.y0||0))%h).toFixed(1)})`;break}
      case 'pulsar':tr=`scale(${(1+(+el.dataset.amp||.04)*S(t*TAU/(+el.dataset.per||1.6)+ph)).toFixed(3)})`;break;
      case 'alternar':{const per=+el.dataset.per||.8;el.setAttribute('opacity',(((t/per+ph)%1)<.5?1:.15).toFixed(2));continue}
      case 'faisca':{const k=((t/1.4+ph)%1+1)%1;tr=`translate(${(18*S(ph*7+t*3)).toFixed(1)} ${(-260*k).toFixed(1)})`;el.setAttribute('opacity',(1-k).toFixed(2));break}
      case 'surgir':el.setAttribute('opacity',U.clamp((lt-(+el.dataset.de||0))/.3).toFixed(3));continue;
      case 'crescer':{const d=el.dataset,k=U.ease(U.clamp((lt-(+d.de||0))/((+d.ate||1)-(+d.de||0)))),b=+d.base;el.setAttribute('opacity',k>0?1:0);tr=`translate(0 ${(b*(1-k)).toFixed(1)}) scale(1 ${Math.max(k,.001).toFixed(3)})`;break}
      /* atuação: virar a cabeça (olhar), concordar (aceno de cabeça), joelho que dobra no passo */
      case 'olhar':{const k=U.clamp(((lt+ph)%6)/6);tr=`scale(${k>.45&&k<.8?-1:1} 1)`;break}
      case 'concordar':tr=`rotate(${(5*Math.max(0,S(t*TAU/.8+ph))).toFixed(2)} ${el.dataset.ox||0} ${el.dataset.oy||0})`;break
      case 'canela':tr=`rotate(${(14*Math.max(0,S(t*TAU/1.26+ph-.8))).toFixed(2)})`;break;
      case 'canelaC':tr=`rotate(${(38*Math.max(0,S(t*TAU/.62+ph-.8))).toFixed(2)})`;break;
      case 'piscar':el.setAttribute('opacity',(.82+.18*S(t*TAU/3+ph)).toFixed(3));continue;
    }
    el.setAttribute('transform',tr);
  }
}
const op=(k,v)=>{if(M.ov[k])M.ov[k].style.opacity=v};
M.renderAt=function(t){
  t=U.clamp(t,0,M.total-1e-3);
  let i=M.planos.findIndex(p=>t<p.t0+p.dur);if(i<0)i=M.planos.length-1;
  const p=M.planos[i];if(M.atual!==i)construir(p);
  const lt=t-p.t0,pr=U.clamp(lt/p.dur);
  /* câmera (medida na referência v8): movimento em velocidade CONSTANTE do começo ao fim do plano (sem acelerar/frear);
     z = zoom [início, fim] interpolado de forma geométrica (zoom grande parece uniforme); c = centro; alvo = ponto que fica parado na tela
     durante o zoom (mergulho de mapa/cena); largura/altura = tamanho do cenário (panorama mais largo que a tela). */
  let c=p.cam||{};
  /* deriva automática: na referência a câmera anda em média 13–31 px/s (só 22 % dos planos ficam parados); plano sem pan
     ganha uma deriva lenta de ~16 px/s (sentido alterna entre planos), com zoom mínimo de 1,07 para caber. cam.fixa:true desliga. */
  const parado=!c.c||(c.c[0][0]===c.c[1][0]&&c.c[0][1]===c.c[1][1]);
  if(parado&&!c.fixa&&!c.seguir&&!c.alvo&&!c.tremor&&p.deriva!==0){const z0=(c.z||[1,1.04])[0],z1=(c.z||[1,1.04])[1],k=Math.max(1,1.07/Math.min(z0,z1)),
    d=Math.min(16*p.dur,150)*(p.i%2?1:-1)/2,c0=(c.c||[[960,540]])[0];
    c=Object.assign({},c,{z:[z0*k,z1*k],c:[[c0[0]-d,c0[1]],[c0[0]+d,c0[1]]]})}
  const LW=p.largura||1920,LH=p.altura||1080;
  /* v9: o pan pedido não é mais cortado em silêncio. Se o centro pedido sai do que cabe no zoom, o zoom sobe o mínimo para caber
     (até 1,6×). Antes, um pan de 120 px com zoom 1,04 virava ~40 px e a câmera parecia parada. */
  if(c.c&&!c.alvo&&!c.seguir){const zz0=c.z||[1,1.04];let k=1;
    for(let j=0;j<2;j++){const q=c.c[j],dx=Math.abs(q[0]-LW/2)-(LW/2-960),dy=Math.abs(q[1]-LH/2)-(LH/2-540),
      zmin=Math.max(dx>0?960/(960-Math.min(dx,600)):1,dy>0?540/(540-Math.min(dy,340)):1);k=Math.max(k,zmin/zz0[j])}
    k=Math.min(k,1.6/Math.max(zz0[0],zz0[1]),1.6);if(k>1)c=Object.assign({},c,{z:[zz0[0]*k,zz0[1]*k]})}
  const e=c.ease==='suave'?U.ease(pr):pr,zz=c.z||[1,1.04],z=zz[0]*Math.pow(zz[1]/zz[0],e),cc=c.c||[[960,540],[960,540]];
  let cx0=c.seguir?cc[0][0]+c.seguir*lt:U.lerp(cc[0][0],cc[1][0],e),cy0=U.lerp(cc[0][1],cc[1][1],e);
  if(c.alvo){const [ax,ay]=c.alvo,sx=960+zz[0]*(ax-cc[0][0]),sy=540+zz[0]*(ay-cc[0][1]),k=c.centralizar?e:0;
    cx0=ax-((sx+(960-sx)*k)-960)/z;cy0=ay-((sy+(540-sy)*k)-540)/z}
  let cx=U.clamp(cx0,960/z,LW-960/z),cy=U.clamp(cy0,540/z,LH-540/z);
  if(c.tremor){const a=c.tremor*Math.max(0,1-Math.abs(lt-(c.tremorEm??.3))/.8);cx+=a*Math.sin(lt*53);cy+=a*Math.sin(lt*41+1)}
  M.cam.setAttribute('transform',`translate(960 540) scale(${z.toFixed(4)}) translate(${(-cx).toFixed(1)} ${(-cy).toFixed(1)})`);
  for(const m of M.movs)m.el.setAttribute('transform',`translate(${(m.dx*pr).toFixed(1)} ${(m.dy*pr).toFixed(1)}) ${m.b}`);
  for(const m of (M.vels||[]))m.el.setAttribute('transform',`translate(${(m.v*lt).toFixed(1)} 0) ${m.b}`);
  for(const L of (M.profs||[]))L.el.setAttribute('transform',`translate(${((cx-960)*(1-L.p)).toFixed(1)} ${((cy-540)*(1-L.p)).toFixed(1)})`);
  animar(t,lt);
  // transições: corte (nada), mergulho (preto curto), abertura/fecho de capítulo (preto 0,6 s)
  const tr=p.transicao||'corte',nx=M.planos[i+1];
  let preto=0;
  if(i===0)preto=U.clamp(1-lt/.6);
  if(tr==='mergulho')preto=Math.max(preto,U.clamp(1-lt/.35));
  if(p.cartao)preto=Math.max(preto,U.clamp(1-lt/.6));
  if(nx&&(nx.cartao))preto=Math.max(preto,U.clamp((lt-(p.dur-.6))/.6));
  if(nx&&nx.transicao==='mergulho')preto=Math.max(preto,U.clamp((lt-(p.dur-.35))/.35));
  if(!nx)preto=Math.max(preto,U.clamp((lt-(p.dur-1))/1));
  op('fade',preto.toFixed(3));
  // cartão de capítulo (cena escurecida + numeral dourado + título serifado)
  if(p.cartao){const a=U.clamp((lt-.5)/.4)*U.clamp(((p.cartao.ate||3.6)-lt)/.5);op('dim',(U.clamp((lt-.2)/.5)*U.clamp(((p.cartao.ate||3.6)+.2-lt)/.6)).toFixed(3));op('card',a.toFixed(3));
    if(M.ov.cn&&M.ov.cn.textContent!==p.cartao.num){M.ov.cn.textContent=p.cartao.num;M.ov.ct.textContent=p.cartao.titulo}}
  else{op('dim',0);op('card',0)}
  // legenda de lugar/nome (barra dourada) — 'local' ou 'placa', lado esq|dir
  const P=p.placa||p.local;
  if(P&&lt>=(P.de??.8)&&lt<(P.ate??p.dur-.5)){
    M.ov.pn.textContent=P.nome||P.titulo;M.ov.pr.textContent=P.funcao||P.sub||'';
    const pl=M.ov.plate;pl.className=(P.lado||'esq')+(P.alto?' alto':'');
    op('plate',(U.clamp((lt-(P.de??.8))/.35)*U.clamp(((P.ate??p.dur-.5)-lt)/.35)).toFixed(3))}else op('plate',0);
  // cartão de papel (data + título), como nos vídeos de referência
  const Q=p.papel;
  if(Q&&lt>=(Q.de??.6)&&lt<(Q.ate??p.dur-.4)){if(M.ov.pt.textContent!==Q.titulo){M.ov.ps.textContent=Q.sup||'';M.ov.pt.textContent=Q.titulo}
    const a=U.clamp((lt-(Q.de??.6))/.35)*U.clamp(((Q.ate??p.dur-.4)-lt)/.35);op('papel',a.toFixed(3));M.ov.papel.style.transform=`translate(-50%,0) scale(${(.96+.04*U.clamp((lt-(Q.de??.6))/.35)).toFixed(3)})`}else op('papel',0);
  // chamada (palavra-chave no canto superior esquerdo): {titulo:'LINHA|LINHA <b>OURO</b>', sub, de, ate}
  const K=p.chamada;
  if(K&&lt>=(K.de??.5)&&lt<(K.ate??Math.min(p.dur-.3,(K.de??.5)+6))){const h=K.titulo.split('|').join('<br>');if(M.ov.kt.dataset.h!==h){M.ov.kt.innerHTML=h;M.ov.kt.dataset.h=h;M.ov.ks.textContent=K.sub||''}
    const de=K.de??.5,ate=K.ate??Math.min(p.dur-.3,de+6),a=U.clamp((lt-de)/.3)*U.clamp((ate-lt)/.3);op('chamada',a.toFixed(3));M.ov.chamada.style.transform=`translateX(${(-1.2*(1-U.ease(U.clamp((lt-de)/.45)))).toFixed(3)}cqw)`}else op('chamada',0);
  // pergunta-gancho da abertura (centro superior, palavra por palavra; <b> = dourado)
  const Qg=p.pergunta;
  if(Qg&&lt>=(Qg.de??.3)&&lt<(Qg.ate??p.dur-.3)){const el=M.ov.pergunta;if(el.dataset.t!==Qg.texto){el.dataset.t=Qg.texto;let ouro=false;
      el.innerHTML=Qg.texto.split(/\s+/).map(w=>{const ab=/<b>/.test(w),fe=/<\/b>/.test(w);if(ab)ouro=true;const lim=w.replace(/<\/?b>/g,'');const o=ouro;if(fe)ouro=false;return `<span class="${o?'o':''}">${lim}</span>`}).join(' ')}
    const de=Qg.de??.3,rit=Qg.ritmo??.28,ate=Qg.ate??p.dur-.3;[...el.children].forEach((sp,k)=>{sp.style.opacity=U.clamp((lt-de-k*rit)/.15).toFixed(3)});op('pergunta',U.clamp((ate-lt)/.35).toFixed(3))}else op('pergunta',0);
  return {plano:i,lt};
};
M._animar=(lista,t)=>{const bk=M.anims;M.anims=lista;animar(t);M.anims=bk};
M._coletar=root=>[...root.querySelectorAll('[data-a]')].map(el=>({el,a:el.dataset.a,ph:+el.dataset.ph||0,esc:+el.dataset.esc||1}));
global.MOTOR=M;
})(window);
