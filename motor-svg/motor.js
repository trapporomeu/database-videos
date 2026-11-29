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
  ['fade','dim','card','cn','ct','plate','pn','pr','papel','ps','pt'].forEach(k=>M.ov[k]=$(k));
  // capítulos = planos com cartão
  M.capitulos=M.planos.filter(p=>p.cartao).map(p=>({t:p.t0,num:p.cartao.num,titulo:p.cartao.titulo}));
  return M;
};
function construir(p){
  if(M.g)M.g.remove();
  const g=document.createElementNS(NS,'g');
  g.innerHTML=(p.el||[]).map(e=>{const f=ITENS[e.t];if(!f){console.warn('tipo desconhecido',e.t);return ''}return f(e)}).join('')+
    (p.tom?`<rect x="-400" y="-300" width="2720" height="1700" fill="${p.tom[0]}" opacity="${p.tom[1]}"/>`:'');
  M.cam.appendChild(g);M.g=g;M.atual=p.i;
  M.movs=[...g.querySelectorAll('[data-mv]')].map(el=>{const [dx,dy]=el.dataset.mv.split(',').map(Number);return{el,dx,dy,b:el.dataset.b||el.getAttribute('transform')||''}});
  M.anims=[...g.querySelectorAll('[data-a]')].map(el=>({el,a:el.dataset.a,ph:+el.dataset.ph||0,esc:+el.dataset.esc||1}));
}
const TAU=Math.PI*2,S=Math.sin;
function animar(t){
  for(const q of M.anims){const {el,a,ph}=q;let tr='';
    switch(a){
      case 'perna':tr=`rotate(${(22*S(t*TAU/1.5+ph)).toFixed(2)})`;break;
      case 'braco':tr=`rotate(${(-18*S(t*TAU/1.5+ph)).toFixed(2)})`;break;
      case 'picar':{const k=(1-Math.cos(t*TAU/1.8+ph))/2;tr=`rotate(${(-25-140*Math.pow(k,1.6)).toFixed(2)})`;break}
      case 'acenar':tr=`rotate(${(-12+16*S(t*TAU/1+ph)).toFixed(2)})`;break;
      case 'pular':tr=`translate(0 ${(-14*Math.abs(S(t*TAU/1.1+ph))).toFixed(2)})`;break;
      case 'balanco':tr=`translate(0 ${(-3-3*S(t*TAU/4.8+ph)).toFixed(2)})`;break;
      case 'chama':{const k=S(t*TAU*2.6+ph);tr=`scale(${(.96-.05*k).toFixed(3)} ${(.97+.14*k).toFixed(3)}) skewX(${(5*S(t*TAU*1.9+ph)).toFixed(2)})`;break}
      case 'fumaca':{const k=((t/5+ph)%1+1)%1;tr=`translate(${(70*k).toFixed(1)} ${(-420*k*q.esc).toFixed(1)}) scale(${(.5+2.1*k).toFixed(3)})`;
        el.setAttribute('opacity',(k<.15?k/.15*.55:.55*(1-(k-.15)/.85)).toFixed(3));break}
      case 'poeira':{const k=((t/3.6+ph)%1+1)%1;tr=`translate(${(-30*k).toFixed(1)} ${(-160*k).toFixed(1)}) scale(${(.4+1.4*k).toFixed(3)})`;
        el.setAttribute('opacity',(k<.2?k/.2*.55:.55*(1-(k-.2)/.8)).toFixed(3));break}
      case 'chuva':tr=`translate(${(-8*((t*3)%1)).toFixed(1)} ${(60*((t*3)%1)).toFixed(1)})`;break;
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
  const lt=t-p.t0,pr=U.clamp(lt/p.dur),e=U.ease(pr);
  // câmera: z = zoom, c = centro (coordenadas do quadro 1920x1080)
  const c=p.cam||{},z=U.lerp((c.z||[1,1.04])[0],(c.z||[1,1.04])[1],e),cc=c.c||[[960,540],[960,540]];
  const cx=U.clamp(U.lerp(cc[0][0],cc[1][0],e),960/z,1920-960/z),cy=U.clamp(U.lerp(cc[0][1],cc[1][1],e),540/z,1080-540/z);
  M.cam.setAttribute('transform',`translate(960 540) scale(${z.toFixed(4)}) translate(${(-cx).toFixed(1)} ${(-cy).toFixed(1)})`);
  for(const m of M.movs)m.el.setAttribute('transform',`translate(${(m.dx*pr).toFixed(1)} ${(m.dy*pr).toFixed(1)}) ${m.b}`);
  animar(t);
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
  return {plano:i,lt};
};
global.MOTOR=M;
})(window);
