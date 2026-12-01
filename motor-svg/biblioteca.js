/* =====================================================================
   BIBLIOTECA v2 — peças medidas nos quadros de referência (1080p)
   Regras do estilo: formas planas sem contorno (exceto o braço, que tem
   traço fino um tom mais escuro), sombra só como faixa de tom, cabeça
   ~17% do corpo, nariz-bola saindo do perfil, orelha escura DENTRO da
   cabeça, olho-ponto, sobrancelha grossa, bochecha rosada.
   Cenários: muito céu, sol com halo, nuvens de base reta, linha de
   árvores redondas, fachadas coloniais simples, chão liso com luz suave.
   ===================================================================== */
(function(global){
'use strict';
const U={
  lerp:(a,b,t)=>a+(b-a)*t, clamp:(v,a=0,b=1)=>Math.min(b,Math.max(a,v)), ease:t=>t*t*(3-2*t),
  rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}},
  pick:(r,a)=>a[Math.floor(r()*a.length)],
  shade(c,k){const n=parseInt(c.slice(1),16),f=v=>Math.max(0,Math.min(255,Math.round(k<0?v*(1+k):v+(255-v)*k)));
    return '#'+[(n>>16)&255,(n>>8)&255,n&255].map(f).map(v=>v.toString(16).padStart(2,'0')).join('')}
};
let UID=0;const uid=()=>'u'+(++UID);
const N=v=>typeof v==='number'?(Math.round(v*10)/10).toString():v;
const R=(x,y,w,h,c,o='')=>`<rect x="${N(x)}" y="${N(y)}" width="${N(w)}" height="${N(h)}" fill="${c}" ${o}/>`;

/* paletas amostradas */
const PAL={
  pele:['#E1B38A','#D6A57C','#C68A62','#A76F4B','#8A5438','#6E4029','#EBC4A0'],
  camisa:['#F0ECE4','#C7D1D9','#E4D9C2','#B9C3B0','#9FAFC0','#D8CBB0','#C9B79A'],
  paleto:['#6E655C','#57524C','#7A6F62','#4C5560','#5E6A5A','#3F3B38','#8A7C6A'],
  calca:['#3A3632','#4A4540','#5A5148','#2F3440','#4D4A44','#6A6157'],
  cabelo:['#402D21','#2A1E18','#1D1714','#5A4130','#8A8178','#B7AFA6'],
  vestido:['#6E5A86','#4F6E9A','#5E8A72','#9C7A92','#7A5E54','#556B7E','#A68A6E'],
  chapeuF:['#4A3A34','#6B5B4E','#3A3532'],
  flor:['#D98A8A','#E8C56A','#E9E2D2']
};

/* ------------------------------ PESSOA ---------------------------------
   Origem nos pés (y=0), topo da cabeça em y=-100·u. Perfil virado para +x
   (dir=-1 espelha). Poses de braço: baixo, cruzado, segurar, erguido,
   apontar, picareta, cabeca, costas.                                     */
function pessoa(o){
  const {x=0,y=0,h=120,dir=1,pele='#E1B38A',camisa='#F0ECE4',paleto=null,calca='#3A3632',cabelo='#402D21',chapeu=null,braco='baixo',anda=false,
    vestido=null,mv=null,bigode=false,barba=false,careca=false,cls=null,item='',fuzil=false,sapato='#3B2A22',fase=0,coque=false,suspensorio=false,
    semcamisa=false,sujo=0,sombra=.22,faixa=null,crianca=false,sentado=false,fala=false,mochila=false,saco=false,bengala=false,vel=null,expressao=null}=o;
  const u=h/100,f=n=>(n*u).toFixed(2);
  const corre=anda==='correr';
  // quem anda olha sempre para onde vai: o sentido vem do movimento, e a velocidade é a medida (0,3×altura/s; correr 0,85)
  let dd=dir,mvx=mv,V=vel;
  if(anda&&mv&&mv[0]){dd=Math.sign(mv[0]);mvx=null;if(V==null)V=(corre?.85:.3)*h*dd}
  else if(anda&&V==null)V=(corre?.85:.3)*h*dir;
  else if(V)dd=Math.sign(V);
  const base=`translate(${x} ${y}) scale(${dd} 1)`;
  const roupa=semcamisa?pele:(paleto||camisa), roupaS=U.shade(roupa,-.16), traco=U.shade(roupa,-.26);
  const peleS=U.shade(pele,-.14);
  let s=`<g transform="${base}" data-b="${base}"${mvx?` data-mv="${mvx[0]},${mvx[1]}"`:''}${V?` data-vel="${V.toFixed(1)}"`:''}>`;
  s+=`<ellipse cx="${f(1.5)}" cy="${f(.6)}" rx="${f(14)}" ry="${f(2)}" fill="#2B1D12" opacity="${sombra}"/>`;
  // cls: uma ou mais animações separadas por espaço (ex.: 'balanco olhar'), cada uma num grupo próprio
  const CL=cls?String(cls).split(/\s+/).filter(Boolean):(!anda&&!sentado&&o.vida!==0?['respirar']:[]);
  CL.forEach((c,k)=>{s+=`<g data-a="${c}" data-ph="${(fase+k*1.9).toFixed(2)}">`});
  if(anda)s+=`<g data-a="${corre?'pulo':'passo'}" data-ph="${fase.toFixed(2)}" data-h="${h}">`;
  /* pernas e sapatos */
  const perna=(k)=>{const px=k?3.9:-3.9,c=k?calca:U.shade(calca,-.12);
    const sap=`<path d="M${f(-4.1)},${f(40.6)} h${f(7.2)} q${f(5.2)},0 ${f(5.2)},${f(2.3)} q0,${f(1.3)} ${f(-1.4)},${f(1.3)} h${f(-10.4)} q${f(-.9)},0 ${f(-.9)},${f(-1)}Z" fill="${sapato}"/>`;
    const suj=sujo?R(-3.95*u,24*u,7.9*u,17*u,'#6B4A2E',`opacity="${(.4*sujo).toFixed(2)}"`):'';
    /* com passo: coxa + canela articulada no joelho (dobra na fase de balanço, medida na referência) */
    const p=vestido?sap:(anda?R(-3.6*u,-1*u,7.2*u,23*u,c,`rx="${f(.6)}"`)+`<g transform="translate(0 ${f(21.2)})"><g data-a="${corre?'canelaC':'canela'}" data-ph="${(fase+(k?0:Math.PI)).toFixed(2)}">${R(-3.6*u,-1*u,7.2*u,22.2*u,c,`rx="${f(.6)}"`)}<g transform="translate(0 ${f(-21.2)})">${suj}${sap}</g></g></g>`
      :R(-3.6*u,-1*u,7.2*u,42.4*u,c,`rx="${f(.6)}"`)+suj+sap);
    if(sentado)return `<g transform="translate(${f(px*.4)} ${f(-24)})">${R(-1*u,-4*u,22*u,7.9*u,c,`rx="${f(.6)}"`)}<g transform="translate(${f(18)} 0)">${R(-3.95*u,0,7.9*u,21*u,c,`rx="${f(.6)}"`)}<g transform="translate(0 ${f(-20)})">${sap}</g></g></g>`;
    return `<g transform="translate(${f(px)} ${f(-44)})"><g${anda?` data-a="${corre?'pernaC':'perna'}" data-ph="${(fase+(k?0:Math.PI)).toFixed(2)}"`:''}>${p}</g></g>`};
  s+=perna(0)+perna(1);
  if(sentado)s+=`<g transform="translate(0 ${f(20)})">`;
  if(mochila)s+=R(-15*u,-76*u,8*u,24*u,typeof mochila==='string'?mochila:'#4F6E9A',`rx="${f(2.4)}"`);
  if(fuzil)s+=`<g transform="translate(${f(-6)} ${f(-82)}) rotate(-8)">${R(-.8*u,-8*u,1.6*u,52*u,'#2E2620')}${R(-1.3*u,30*u,2.6*u,14*u,'#5A3F2A')}</g>`;
  /* tronco */
  const tY=-77,tH=33;
  if(vestido){
    s+=`<path d="M${f(-8.4)},${f(-46)} L${f(8.4)},${f(-46)} L${f(13.5)},${f(-2.6)} Q${f(0)},${f(-1.4)} ${f(-13.5)},${f(-2.6)}Z" fill="${vestido}"/>`;
    s+=`<path d="M${f(-8.4)},${f(-46)} L${f(-4)},${f(-46)} L${f(-6)},${f(-2.2)} L${f(-13.5)},${f(-2.6)}Z" fill="${U.shade(vestido,-.14)}"/>`;
    s+=R(-8.6*u,tY*u,17.2*u,(tH-1)*u,vestido,`rx="${f(3.4)}"`)+R(-8.6*u,tY*u,4.4*u,(tH-1)*u,U.shade(vestido,-.14),`rx="${f(2.2)}"`)+R(-8.6*u,-47.4*u,17.2*u,1.8*u,U.shade(vestido,-.28));
  }else{
    s+=R(-9.6*u,tY*u,19.2*u,tH*u,roupa,`rx="${f(3.8)}"`)+R(-9.6*u,tY*u,4.8*u,tH*u,roupaS,`rx="${f(2.4)}"`);
    if(paleto&&!semcamisa)s+=`<path d="M${f(4.4)},${f(tY)} L${f(9)},${f(tY)} L${f(9)},${f(-57)} Z" fill="${camisa}"/><rect x="${f(6.6)}" y="${f(tY+.4)}" width="${f(1.1)}" height="${f(7)}" fill="${U.shade(camisa,-.4)}"/>`;
    else if(!semcamisa){s+=`<path d="M${f(5)},${f(tY)} l${f(1.6)},${f(3)} l${f(1.6)},${f(-3)}Z" fill="${traco}"/>`;
      for(let b=0;b<3;b++)s+=`<circle cx="${f(6.6)}" cy="${f(-70+b*7.5)}" r="${f(.55)}" fill="${traco}"/>`}
    if(suspensorio)s+=R(-2.4*u,tY*u,1.6*u,tH*u,'#5A3F2A')+R(4.6*u,tY*u,1.6*u,tH*u,'#5A3F2A');
    if(faixa)s+=`<path d="M${f(-9)},${f(-75)} L${f(-5)},${f(-75)} L${f(9)},${f(-50)} L${f(5)},${f(-50)}Z" fill="${faixa}"/>`;
    if(sujo)s+=R(-9*u,-62*u,18*u,18*u,'#6B4A2E',`opacity="${(.28*sujo).toFixed(2)}" rx="${f(2)}"`);
    if(semcamisa)s+=`<path d="M${f(1)},${f(-66)} q${f(3)},${f(2)} ${f(6)},0" stroke="${peleS}" stroke-width="${f(.6)}" fill="none"/>`;
    s+=R(-9.6*u,-46.6*u,19.2*u,2.8*u,'#382C22')+R(1.2*u,-46.6*u,2.6*u,2.8*u,'#B79E6E');
  }
  /* pescoço e cabeça */
  s+=`<g${crianca?` transform="translate(0 ${f(-80)}) scale(1.32) translate(0 ${f(80)})"`:''}><g${fala?` data-a="falar" data-ph="${fase.toFixed(2)}" data-ox="0" data-oy="${f(-82)}"`:''}>`;
  const hx=.6,hy=-91.2;
  s+=R(-2.6*u,-84*u,5.2*u,8.2*u,pele)+R(-2.6*u,-84*u,5.2*u,2*u,peleS,'opacity=".55"');
  if(coque)s+=`<circle cx="${f(-8.6)}" cy="${f(-96)}" r="${f(3.8)}" fill="${cabelo}"/>`;
  s+=`<path d="M${f(hx-7.9)},${f(hy-1)} Q${f(hx-8.2)},${f(hy-9.6)} ${f(hx)},${f(hy-9.6)} Q${f(hx+8.2)},${f(hy-9.6)} ${f(hx+8.1)},${f(hy-1)} Q${f(hx+7.8)},${f(hy+8.8)} ${f(hx)},${f(hy+9.1)} Q${f(hx-7.6)},${f(hy+8.8)} ${f(hx-7.9)},${f(hy-1)}Z" fill="${pele}"/>`;
  // orelha escura dentro da cabeça
  s+=`<ellipse cx="${f(-3.2)}" cy="${f(-89.2)}" rx="${f(2)}" ry="${f(2.6)}" fill="${peleS}"/>`;
  // nariz-bola saindo do perfil
  s+=`<circle cx="${f(9.4)}" cy="${f(-89.6)}" r="${f(2.15)}" fill="${U.shade(pele,-.05)}"/>`;
  // olho, sobrancelha, bochecha
  // expressão (thumbnails e closes): susto, raiva, triste, grito, sorriso — null = neutro (padrão do vídeo)
  const corSob=cabelo==='#B7AFA6'?'#8A8178':U.shade(cabelo,.05),ex=expressao;
  if(ex==='susto'||ex==='grito'){s+=`<ellipse cx="${f(5.3)}" cy="${f(-92.2)}" rx="${f(1.75)}" ry="${f(2.05)}" fill="#FBF7EE"/><circle cx="${f(5.9)}" cy="${f(-92.1)}" r="${f(.85)}" fill="#201B1A"/>`;
    s+=`<path d="M${f(2.8)},${f(-96.9)} Q${f(5.3)},${f(-98.9)} ${f(7.8)},${f(-97.4)} L${f(7.8)},${f(-96.3)} Q${f(5.3)},${f(-97.6)} ${f(2.8)},${f(-95.8)}Z" fill="${corSob}"/>`}
  else{s+=`<ellipse cx="${f(5.2)}" cy="${f(-92.3)}" rx="${f(.95)}" ry="${f(1.2)}" fill="#201B1A"/>`;
    if(ex==='raiva')s+=`<path d="M${f(2.8)},${f(-96.6)} L${f(7.8)},${f(-94.2)} L${f(7.8)},${f(-93)} L${f(2.8)},${f(-95.3)}Z" fill="${corSob}"/>`;
    else if(ex==='triste')s+=`<path d="M${f(2.8)},${f(-94.4)} L${f(7.8)},${f(-96.8)} L${f(7.8)},${f(-95.5)} L${f(2.8)},${f(-93.2)}Z" fill="${corSob}"/>`;
    else s+=`<path d="M${f(3)},${f(-95.6)} L${f(7.6)},${f(-96.2)} L${f(7.6)},${f(-94.9)} L${f(3)},${f(-94.5)}Z" fill="${corSob}"/>`}
  if(ex==='susto')s+=`<ellipse cx="${f(8.1)}" cy="${f(-83.6)}" rx="${f(1.1)}" ry="${f(1.6)}" fill="#5A2622"/>`;
  else if(ex==='grito')s+=`<path d="M${f(6.2)},${f(-85.6)} Q${f(9.6)},${f(-86.4)} ${f(10)},${f(-84.4)} Q${f(9.4)},${f(-80.4)} ${f(6.8)},${f(-81.4)}Z" fill="#5A2622"/><path d="M${f(6.6)},${f(-85.3)} Q${f(9)},${f(-85.9)} ${f(9.6)},${f(-84.7)} L${f(6.8)},${f(-84.5)}Z" fill="#F4EEE4"/>`;
  else if(ex==='raiva'||ex==='triste')s+=`<path d="M${f(5.6)},${f(-83.2)} Q${f(7.6)},${f(-84.8)} ${f(9.4)},${f(-83.6)}" stroke="#5A2622" stroke-width="${f(.75)}" fill="none" stroke-linecap="round"/>`;
  else if(ex==='sorriso')s+=`<path d="M${f(5.8)},${f(-84.6)} Q${f(7.8)},${f(-82.6)} ${f(9.6)},${f(-84.6)}" stroke="#5A2622" stroke-width="${f(.75)}" fill="none" stroke-linecap="round"/>`;
  s+=`<circle cx="${f(4.6)}" cy="${f(-87.8)}" r="${f(2.3)}" fill="#E0806E" opacity=".42"/>`;
  if(bigode)s+=`<path d="M${f(5.6)},${f(-86.8)} q${f(2.2)},${f(-1.8)} ${f(5)},${f(-.2)} q${f(1.6)},${f(.8)} ${f(1.6)},${f(2.4)} q${f(-1.4)},${f(-1.8)} ${f(-3.4)},${f(-.6)} q${f(-1.8)},${f(.8)} ${f(-3.2)},${f(-1.6)}Z" fill="${cabelo}"/>`;
  if(barba)s+=`<path d="M${f(-5)},${f(-88)} Q${f(-3)},${f(-79.6)} ${f(4)},${f(-80.6)} Q${f(8.6)},${f(-81.4)} ${f(8.4)},${f(-86)} Q${f(4)},${f(-84.6)} ${f(1)},${f(-86.4)} Q${f(-2)},${f(-88)} ${f(-5)},${f(-88)}Z" fill="${cabelo}"/>`;
  // cabelo: calota no topo e atrás, franja reta
  const cab=careca?`<path d="M${f(-7.4)},${f(-87.4)} Q${f(-8.4)},${f(-92)} ${f(-6.4)},${f(-94.4)} L${f(-4.4)},${f(-93)} Q${f(-5)},${f(-90)} ${f(-4.6)},${f(-87.4)}Z" fill="${cabelo}"/>`:
    `<path d="M${f(-7.7)},${f(-90.6)} Q${f(-9.2)},${f(-101.8)} ${f(1.4)},${f(-101.1)} Q${f(8.2)},${f(-100.5)} ${f(8.6)},${f(-95.6)} Q${f(5)},${f(-97.8)} ${f(1)},${f(-96.6)} Q${f(-2.4)},${f(-95.4)} ${f(-3.4)},${f(-92.6)} L${f(-3.6)},${f(-90.6)}Z" fill="${cabelo}"/>`;
  const Y=v=>f(v);
  if(!chapeu)s+=cab;
  else if(chapeu==='palha')s+=cab+`<ellipse cx="${f(.8)}" cy="${Y(-98.6)}" rx="${f(12.8)}" ry="${f(1.7)}" fill="#D9BE84"/>`+R(-6.4*u,-105.4*u,13.6*u,6.6*u,'#E4CB92',`rx="${f(1.2)}"`)+R(-6.4*u,-101.4*u,13.6*u,2*u,'#5A3A2A');
  else if(chapeu==='cartola')s+=cab+`<ellipse cx="${f(.8)}" cy="${Y(-99)}" rx="${f(10.4)}" ry="${f(1.6)}" fill="#2A2523"/>`+R(-5.8*u,-112*u,13*u,13*u,'#2F2A27',`rx="${f(.8)}"`)+R(-5.8*u,-102*u,13*u,1.8*u,'#4A4440');
  else if(chapeu==='coco')s+=cab+`<ellipse cx="${f(.8)}" cy="${Y(-98.8)}" rx="${f(10.6)}" ry="${f(1.6)}" fill="#4A3A30"/><path d="M${f(-6.6)},${Y(-98.8)} Q${f(-6.4)},${Y(-108.6)} ${f(.8)},${Y(-108.6)} Q${f(8)},${Y(-108.6)} ${f(8.2)},${Y(-98.8)}Z" fill="#57463A"/>`;
  else if(chapeu==='boina')s+=cab+`<path d="M${f(-8)},${Y(-97)} Q${f(-6)},${Y(-104.4)} ${f(3)},${Y(-103.6)} Q${f(9)},${Y(-102.6)} ${f(12.6)},${Y(-97.4)} L${f(9)},${Y(-96.6)} Z" fill="#6B5E52"/>`;
  else if(chapeu==='kepi')s+=cab+R(-7.2*u,-107*u,15*u,9.2*u,'#2F3D55',`rx="${f(1.2)}"`)+R(-7.2*u,-99.6*u,15*u,1.6*u,'#1F2838')+`<path d="M${f(7.6)},${Y(-98.6)} L${f(12.6)},${Y(-97.4)} L${f(7.6)},${Y(-97)}Z" fill="#1F2838"/>`;
  else if(chapeu==='feminino')s+=`<circle cx="${f(-8.6)}" cy="${f(-94)}" r="${f(3.6)}" fill="${cabelo}"/>`+cab+`<ellipse cx="${f(.4)}" cy="${Y(-99.4)}" rx="${f(12.4)}" ry="${f(2)}" fill="${o.corChapeu||'#4A3A34'}"/><path d="M${f(-6)},${Y(-99.4)} Q${f(-5.4)},${Y(-106)} ${f(1)},${Y(-106)} Q${f(7)},${Y(-106)} ${f(7.2)},${Y(-99.4)}Z" fill="${o.corChapeu||'#4A3A34'}"/><circle cx="${f(-2)}" cy="${Y(-103.6)}" r="${f(2.4)}" fill="${o.flor||'#D98A8A'}"/><circle cx="${f(1.4)}" cy="${Y(-104.6)}" r="${f(1.6)}" fill="#E9E2D2"/>`;
  else if(chapeu==='touca')s+=cab+`<path d="M${f(-7.8)},${Y(-96)} Q${f(-7.6)},${Y(-104)} ${f(.8)},${Y(-104)} Q${f(8.6)},${Y(-104)} ${f(8.8)},${Y(-96.4)} L${f(5)},${Y(-96.6)} L${f(-4)},${Y(-95.6)}Z" fill="#F4F1EA"/>`;
  else if(chapeu==='bone')s+=`<path d="M${f(-7.8)},${Y(-94.4)} Q${f(-7.6)},${Y(-102.6)} ${f(.8)},${Y(-102.6)} Q${f(8.6)},${Y(-102.6)} ${f(8.6)},${Y(-95)}Z" fill="${o.corChapeu||'#6B5E52'}"/><path d="M${f(6)},${Y(-95.6)} L${f(13.4)},${Y(-94.6)} L${f(6)},${Y(-94)}Z" fill="${U.shade(o.corChapeu||'#6B5E52',-.2)}"/>`;
  s+='</g></g>';
  if(saco)s+=`<ellipse cx="${f(-6)}" cy="${f(-80)}" rx="${f(10)}" ry="${f(7)}" fill="${typeof saco==='string'?saco:'#C9B79A'}" transform="rotate(-20 ${f(-6)} ${f(-80)})"/>`;
  /* braços: cápsulas com traço fino */
  const sw=(.55*u).toFixed(2),wA=6.8,wF=6.2;
  const caps=(len,w,c)=>`<rect x="${f(-w/2)}" y="${f(-w/2)}" width="${f(w)}" height="${f(len+w)}" rx="${f(w/2)}" fill="${c}" stroke="${traco}" stroke-width="${sw}"/>`;
  const mao=(yy)=>`<circle cx="0" cy="${f(yy)}" r="${f(2.9)}" fill="${pele}"/>`;
  const cor=vestido?vestido:roupa;
  const ombro=`translate(${f(1.4)} ${f(-73.6)})`;
  // a1: ângulo do braço (graus, + = para frente), a2: ângulo do antebraço relativo
  const dois=(a1,a2,an,extra='')=>`<g transform="${ombro} rotate(${-a1})"><g${an?` data-a="${an}" data-ph="${fase.toFixed(2)}"`:''}>${caps(15,wA,cor)}<g transform="translate(0 ${f(15)}) rotate(${-a2})">${caps(14,wF,cor)}${mao(15.4)}${item}${extra}</g></g></g>`;
  const um=(a,an,extra='')=>`<g transform="${ombro} rotate(${-a})"><g${an?` data-a="${an}" data-ph="${fase.toFixed(2)}"`:''}>${caps(29.5,wA,cor)}${mao(31.4)}${item}${extra}</g></g>`;
  if(corre)s+=dois(10,95,'bracoC');
  else if(braco==='baixo')s+=um(4,anda?'braco':null);
  else if(braco==='ombro')s+=dois(150,-150,null);
  else if(braco==='aperto')s+=dois(20,60,'aperto');
  else if(braco==='gesto')s+=dois(10,70,'gesto');
  else if(braco==='arremessar')s+=um(-30,'arremessar');
  else if(braco==='discursar')s+=um(120,'discursar');
  else if(braco==='mirar')s+=dois(70,20,null,`${R(-1*u,-12*u,2*u,48*u,'#2E2620')}${R(-1.7*u,-14*u,3.4*u,15*u,'#5A3F2A')}`);
  else if(braco==='cartaz'){s+=um(165,null);const hx=9.5,hy=-104;s+=R((hx-.8)*u,(hy-30)*u,1.6*u,34*u,'#7A5A3C')+`<g transform="translate(${f(hx)} ${f(hy-38)}) scale(${dd} 1)">${R(-17*u,-10*u,34*u,20*u,'#F0E8D6')}<text x="0" y="${f(2.2)}" text-anchor="middle" font-family="Barlow Condensed,sans-serif" font-weight="800" font-size="${f(6.4)}" fill="#8C2F2F">${o.texto||'ABAIXO A VACINA'}</text></g>`}
  else if(braco==='pa')s+=um(18,'cavar',`<g transform="translate(0 ${f(31)}) rotate(22)">${R(-.9*u,-24*u,1.8*u,40*u,'#7A5A3C')}<path d="M${f(-4.5)},${f(16)} h${f(9)} v${f(8)} q${f(-4.5)},${f(4)} ${f(-9)},0Z" fill="#6E6E6E"/></g>`);
  else if(braco==='cruzado')s+=dois(-6,-104,null);
  else if(braco==='segurar')s+=dois(4,88,null);
  else if(braco==='apontar')s+=um(78,null);
  else if(braco==='erguido')s+=um(160,'acenar');
  else if(braco==='cabeca')s+=dois(150,-120,null);
  else if(braco==='costas')s+=dois(-14,-60,null);
  else if(braco==='picareta')s+=um(10,'picar',`<g transform="translate(0 ${f(31)})">${R(-1*u,-2*u,2*u,30*u,'#7A5A3C')}<path d="M${f(-9)},${f(27)} Q${f(0)},${f(23)} ${f(9)},${f(27)} L${f(9)},${f(29.4)} Q${f(0)},${f(25.6)} ${f(-9)},${f(29.4)}Z" fill="#4A4A4A"/></g>`);
  else if(typeof braco==='number')s+=um(braco,null);
  if(bengala)s+=R(10*u,-44*u,1.4*u,44*u,'#5A3F2A');
  if(sentado)s+='</g>';
  if(anda)s+='</g>';
  s+='</g>'.repeat(CL.length);
  return s+'</g>';
}

/* ------------------------------ CENÁRIO -------------------------------- */
const CEUS={
  dia:['#A9C6CF','#C9DDE0','#DCE7E2'], tarde:['#B3CDD4','#D3E1DE','#E6E4D2'],
  poente:['#7E6A66','#B98D78','#D6AE8E'], nublado:['#8E989C','#A9B1B0','#BFC2B8'],
  noite:['#262A30','#30363E','#3C424A'], chuva:['#7A8288','#8E969A','#A3A8A6']
};
function ceu(tipo,H){const id=uid(),c=CEUS[tipo]||CEUS.dia;
  return `<defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${c[0]}"/><stop offset=".72" stop-color="${c[1]}"/><stop offset="1" stop-color="${c[2]}"/></linearGradient></defs>`+R(-400,-300,2720,H+300,`url(#${id})`)}
function sol(x,y,r=58,cor='#F6EBCB',halo=.8){const id=uid();
  return `<defs><radialGradient id="${id}"><stop offset="0" stop-color="${cor}" stop-opacity="${halo}"/><stop offset=".22" stop-color="${cor}" stop-opacity="${halo*.45}"/><stop offset=".5" stop-color="${cor}" stop-opacity="${halo*.15}"/><stop offset="1" stop-color="${cor}" stop-opacity="0"/></radialGradient></defs><circle cx="${x}" cy="${y}" r="${r*7.5}" fill="url(#${id})"/><circle cx="${x}" cy="${y}" r="${r}" fill="${cor}"/>`}
function nuvem(x,y,s=1,cor='#F2F0E8',op=.92,mv=[120,0]){const b=`translate(${x} ${y}) scale(${s})`;
  return `<g transform="${b}" data-b="${b}" data-mv="${mv[0]},${mv[1]}" opacity="${op}"><path d="M-120,0 Q-122,-22 -96,-24 Q-88,-50 -52,-46 Q-36,-74 2,-66 Q28,-82 52,-58 Q86,-62 92,-30 Q122,-30 124,0 Z" fill="${cor}"/><rect x="-120" y="-6" width="244" height="6" fill="${U.shade(cor,-.06)}"/></g>`}
function morros(y,cor,seed,amp=70,suave=true){const r=U.rng(seed);let d=`M-400 ${y+400} L-400 ${y}`;
  for(let x=-400;x<2400;x+=420){const a=amp*(.3+r()*.9);d+=` C${x+140} ${y-a} ${x+280} ${y-a} ${x+420} ${y-amp*.2*r()}`}
  return `<path d="${d} L2400 ${y+400}Z" fill="${cor}"/>`}
function arvore(x,yb,r=42,cor='#4F6E42',tronco=true){const cl=U.shade(cor,.14);
  return (tronco?R(x-r*.1,yb-r*1.2,r*.2,r*1.2,'#5A4232'):'')+`<circle cx="${x}" cy="${yb-r*1.55}" r="${r}" fill="${cor}"/><circle cx="${x-r*.28}" cy="${yb-r*1.8}" r="${r*.42}" fill="${cl}" opacity=".7"/>`}
function matas(yb,seed,o={}){const r=U.rng(seed),cs=o.cores||['#4C6B40','#557548','#5E7E4F','#4A6A3E'],rr=o.r||46;let s='';
  for(let x=-420;x<2420;x+=rr*1.25+r()*rr*.5){const rad=rr*(.8+r()*.45),c=U.pick(r,cs),cy=yb-rad*.75-r()*rad*.4;
    s+=`<circle cx="${x.toFixed(0)}" cy="${cy.toFixed(0)}" r="${rad.toFixed(0)}" fill="${c}"/><circle cx="${(x-rad*.25).toFixed(0)}" cy="${(cy-rad*.25).toFixed(0)}" r="${(rad*.45).toFixed(0)}" fill="${U.shade(c,.13)}" opacity=".75"/>`}
  if(o.palmeiras)for(let i=0;i<o.palmeiras;i++)s+=palmeira(-200+r()*2300,yb-rr*.4,rr*3.2*(.8+r()*.4));
  return s+R(-400,yb-4,2720,o.base||10,U.shade(cs[0],-.15))}
function palmeira(x,yb,h=150){let s=`<path d="M${x},${yb} Q${x+h*.08},${yb-h*.5} ${x+h*.02},${yb-h}" stroke="#5A4A3A" stroke-width="${h*.035}" fill="none"/>`;
  for(let i=0;i<8;i++){const a=-160+i*22,rad=a*Math.PI/180,L=h*.42;s+=`<path d="M${x+h*.02},${yb-h} Q${(x+Math.cos(rad)*L*.6).toFixed(1)},${(yb-h+Math.sin(rad)*L*.6-h*.08).toFixed(1)} ${(x+Math.cos(rad)*L).toFixed(1)},${(yb-h+Math.sin(rad)*L*.7+h*.12).toFixed(1)}" stroke="#4E7146" stroke-width="${h*.03}" fill="none" stroke-linecap="round"/>`}
  return s}
/* fachada colonial (sobrado) */
function sobrado(x,yb,w,h,cor,o={}){
  const r=U.rng(Math.floor(x*13+w*7)),and=h>200?2:1,cols=Math.max(2,Math.round(w/78)),jan=o.janela||'#344731',sh=U.shade(cor,-.1);
  let s=R(x,yb-h,w,h,cor)+R(x+w-8,yb-h,8,h,sh,'opacity=".6"');
  if(o.telhado)s+=`<polygon points="${x+4},${yb-h} ${x+w*.18},${yb-h-34} ${x+w*.82},${yb-h-34} ${x+w-4},${yb-h}" fill="${o.telhado}"/><polygon points="${x+w*.5},${yb-h-34} ${x+w*.82},${yb-h-34} ${x+w-4},${yb-h} ${x+w*.5},${yb-h}" fill="${U.shade(o.telhado,-.16)}"/>`;
  else{s+=R(x-4,yb-h-12,w+8,12,U.shade(cor,.12))+R(x-4,yb-h-2,w+8,4,sh);
    for(let i=0;i<=cols;i++){const px=x+(w/cols)*i;s+=R(px-3,yb-h-24,6,12,U.shade(cor,.12))+`<circle cx="${px}" cy="${yb-h-27}" r="5" fill="${U.shade(cor,.12)}"/>`}}
  if(and>1)s+=R(x-3,yb-h*.52,w+6,7,U.shade(cor,.1));
  for(let a=0;a<and;a++)for(let c=0;c<cols;c++){
    const cx=x+(w/cols)*(c+.5),ww=Math.min(34,w/cols*.46),wh=and>1?h*.3:h*.48,wy=a===0&&and>1?yb-h+h*.1:yb-wh-(and>1?0:h*.12);
    const porta=(a===and-1)&&(c===Math.floor(cols/2)||r()<.25);
    const ph=porta?Math.min(wh*1.25,(and>1?h*.46:h*.7)):wh,py=porta?yb-ph:wy;
    s+=`<path d="M${cx-ww/2-4},${py+ph} L${cx-ww/2-4},${py+ww/2} A${ww/2+4},${ww/2+4} 0 0 1 ${cx+ww/2+4},${py+ww/2} L${cx+ww/2+4},${py+ph}Z" fill="${U.shade(cor,.2)}"/>`;
    s+=`<path d="M${cx-ww/2},${py+ph} L${cx-ww/2},${py+ww/2} A${ww/2},${ww/2} 0 0 1 ${cx+ww/2},${py+ww/2} L${cx+ww/2},${py+ph}Z" fill="${porta?'#4A3326':jan}"/>`;
    if(!porta)s+=R(cx-1,py+ww*.3,2,ph-ww*.3,U.shade(jan,-.25),'opacity=".7"');
    if(a===0&&and>1&&o.sacada!==false){s+=R(cx-ww/2-8,wy+wh-2,ww+16,4,'#2E2A28');for(let k=0;k<6;k++)s+=R(cx-ww/2-6+k*(ww+12)/5,wy+wh-20,2,18,'#2E2A28');s+=R(cx-ww/2-8,wy+wh-22,ww+16,3,'#2E2A28')}
  }
  return s}
function casario(yb,seed,o={}){const r=U.rng(seed),cs=o.cores||['#E4D6BD','#BE9D92','#BAA6BB','#E9DCC4','#C9B48E','#D9C7B0','#B8C2B0'],e=o.esc||1;
  let s='',x=o.x0??-120;const x1=o.x1??2040;
  while(x<x1){if(r()<(o.vazios||0)){const g=80+r()*160;if(r()<.7)s+=arvore(x+g/2,yb,26/e+r()*10,'#5E7E4F');x+=g;continue}
    const w=(o.w||[200,320]),ww=w[0]+r()*(w[1]-w[0]),hh=(o.h||[180,280])[0]+r()*((o.h||[180,280])[1]-(o.h||[180,280])[0]);
    s+=sobrado(x,yb,ww,hh,U.pick(r,cs),{telhado:r()<(o.telhados??.35)?U.pick(r,['#995739','#A3603F','#8A5236']):null,sacada:o.sacada});x+=ww+(r()<.15?12:0)}
  return e===1?s:`<g transform="translate(0 ${yb}) scale(${e}) translate(0 ${-yb})">${s}</g>`}
function igreja(x,yb,s=1){const c='#F0E5D6',sh='#D3C8B7';const g=v=>v*s;
  return `<g transform="translate(${x} ${yb}) scale(${s})">${R(-150,-260,300,260,c)}<polygon points="-150,-260 0,-330 150,-260" fill="${c}"/><polygon points="0,-330 150,-260 0,-260" fill="${sh}"/>${R(-230,-400,80,400,c)}${R(150,-400,80,400,c)}${R(-180,-400,30,400,sh)}${R(200,-400,30,400,sh)}<polygon points="-230,-400 -190,-450 -150,-400" fill="${sh}"/><polygon points="150,-400 190,-450 230,-400" fill="${sh}"/>${R(-192,-490,4,40,'#4A3326')}${R(-200,-478,20,4,'#4A3326')}${R(188,-490,4,40,'#4A3326')}${R(180,-478,20,4,'#4A3326')}<circle cx="0" cy="-200" r="22" fill="#383B4D"/><path d="M-36,0 L-36,-80 A36,36 0 0 1 36,-80 L36,0Z" fill="#4A3326"/><path d="M-204,-300 L-204,-330 A14,14 0 0 1 -176,-330 L-176,-300Z" fill="#383B4D"/><path d="M176,-300 L176,-330 A14,14 0 0 1 204,-330 L204,-300Z" fill="#383B4D"/></g>`}
function chao(y,cor,o={}){const id=uid(),cl=U.shade(cor,.08),ce=U.shade(cor,-.34);
  let s=`<defs><radialGradient id="${id}" cx="${o.luzX??35}%" cy="-10%" r="120%"><stop offset="0" stop-color="${cl}"/><stop offset=".45" stop-color="${cor}"/><stop offset="1" stop-color="${ce}"/></radialGradient></defs>`+R(-400,y,2720,1600,`url(#${id})`);
  if(o.detalhes!==false){const r=U.rng(Math.floor(y*7+3)),d=U.shade(cor,-.16),l=U.shade(cor,.12);
    for(let i=0;i<70;i++){const px=-300+r()*2500,py=y+30+Math.pow(r(),1.4)*700,k=.5+(py-y)/500;
      if(r()<.6)s+=`<ellipse cx="${px.toFixed(0)}" cy="${py.toFixed(0)}" rx="${(3+r()*5)*k}" ry="${(1.5+r()*2)*k}" fill="${r()<.5?d:l}" opacity=".8"/>`;
      else s+=R(px,py,(18+r()*50)*k,2*k,d,'opacity=".45"')}
    if(o.grama)for(let i=0;i<40;i++){const px=-300+r()*2500,py=y+40+r()*600,k=.6+(py-y)/500;s+=`<path d="M${px},${py} l${-3*k},${-12*k} M${px+4*k},${py} l0,${-15*k} M${px+8*k},${py} l${3*k},${-11*k}" stroke="${U.shade(cor,-.2)}" stroke-width="${1.6*k}"/>`}}
  return s}
function calcada(y,cor='#CDBFA2'){return R(-400,y,2720,16,cor)+R(-400,y+16,2720,4,U.shade(cor,-.18))}
const poste=(x,yb,h=330)=>R(x-4,yb-h,8,h,'#5E554C')+R(x-36,yb-h+20,72,5,'#5E554C');
function fios(xs,yb,h=330){let s='';for(let i=0;i<xs.length-1;i++){const a=xs[i],b=xs[i+1],y=yb-h+22;s+=`<path d="M${a-36},${y} Q${(a+b)/2},${y+36} ${b-36},${y}M${a+36},${y} Q${(a+b)/2},${y+36} ${b+36},${y}" stroke="#3A3532" stroke-width="2" fill="none"/>`}return s}
function lampiao(x,yb,aceso=false,h=230){return R(x-3,yb-h,6,h,'#3A3532')+R(x-8,yb-16,16,16,'#3A3532')+`<path d="M${x-12},${yb-h-4} L${x+12},${yb-h-4} L${x+8},${yb-h-30} L${x-8},${yb-h-30}Z" fill="${aceso?'#F2E3B0':'#C9CFC6'}"/>`+R(x-13,yb-h-34,26,5,'#3A3532')+(aceso?`<g data-a="piscar" data-ph="${x}"><circle cx="${x}" cy="${yb-h-16}" r="90" fill="url(#glow)"/></g>`:'')}
function bonde(x,yb,mv,o={}){const b=`translate(${x} ${yb}) scale(${o.esc||1})${o.rot?` rotate(${o.rot})`:''}`,c=o.cor||'#5F7A5A';
  return `<g transform="${b}" data-b="${b}"${mv?` data-mv="${mv[0]},${mv[1]}"`:''}><ellipse cx="160" cy="4" rx="190" ry="9" fill="#2B1D12" opacity=".2"/>${R(0,-130,320,96,c)}${R(-10,-144,340,16,'#E9DFC9')}${R(-4,-150,328,6,'#3A3532')}${R(0,-52,320,18,U.shade(c,-.18))}`+
  [14,90,166,242].map(q=>R(q,-120,62,48,'#C9D6D6')+R(q,-120,62,10,'#fff','opacity=".25"')).join('')+`<text x="160" y="-38" text-anchor="middle" font-family="Barlow Condensed,sans-serif" font-weight="800" font-size="13" fill="#E9DFC9">${o.texto||'LARGO DO PAÇO'}</text><circle cx="56" cy="-16" r="18" fill="#2E2A28"/><circle cx="264" cy="-16" r="18" fill="#2E2A28"/><circle cx="56" cy="-16" r="6" fill="#8A8278"/><circle cx="264" cy="-16" r="6" fill="#8A8278"/>${R(158,-230,3,80,'#3A3532')}</g>`}
function carroca(x,yb,mv,o={}){const sg=mv&&mv[0]>0?-1:1;const b=`translate(${x} ${yb}) scale(${(o.esc||1)*sg} ${o.esc||1})`;
  return `<g transform="${b}" data-b="${b}"${mv?` data-mv="${mv[0]},${mv[1]}"`:''}>${R(0,-70,160,40,'#7A5A3C')}${R(0,-74,160,6,'#5A4030')}${o.carga?R(14,-110,60,40,'#C9B79A')+R(80,-104,56,34,'#8A6E58')+R(40,-126,40,18,'#6E5A86'):''}<circle cx="44" cy="-22" r="22" fill="#4A3628"/><circle cx="44" cy="-22" r="6" fill="#8A7A68"/><circle cx="124" cy="-22" r="22" fill="#4A3628"/><circle cx="124" cy="-22" r="6" fill="#8A7A68"/>${R(-70,-52,74,5,'#5A4030')}</g>`}
function entulho(x,yb,w,cor='#BFA98A'){const r=U.rng(Math.floor(x+w));let s=`<path d="M${x},${yb} Q${x+w*.15},${yb-w*.16} ${x+w*.35},${yb-w*.2} Q${x+w*.55},${yb-w*.3} ${x+w*.7},${yb-w*.16} Q${x+w*.88},${yb-w*.1} ${x+w},${yb}Z" fill="${cor}"/>`;
  for(let i=0;i<9;i++){const px=x+w*(.15+r()*.7),py=yb-w*(.03+r()*.14);s+=R(px,py,8+r()*14,6+r()*8,U.pick(r,['#A3603F','#995739','#D9CBB0','#8A7A68']),`transform="rotate(${(r()*60-30).toFixed(0)} ${px} ${py})"`)}
  return s}
function paredeQuebrada(x,yb,w,h,cor){const r=U.rng(Math.floor(x*3+w));let d=`M${x},${yb} L${x},${yb-h}`;const n=6;
  for(let i=1;i<=n;i++)d+=` L${(x+w*i/n).toFixed(0)},${(yb-h*(.35+r()*.65)).toFixed(0)}`;d+=` L${x+w},${yb}Z`;
  return `<path d="${d}" fill="${cor}"/><path d="M${x+w*.2},${yb} L${x+w*.2},${yb-h*.45} A${w*.08},${w*.08} 0 0 1 ${x+w*.36},${yb-h*.45} L${x+w*.36},${yb}Z" fill="#4A3326"/>`}
function poeira(x,y,n=5,esp=120,cor='#E3D6BC'){let s='';for(let i=0;i<n;i++)s+=`<g transform="translate(${x+i*esp} ${y+(i%2)*16})"><g data-a="poeira" data-ph="${(i/n).toFixed(2)}"><circle r="${50+i%3*16}" fill="${cor}"/></g></g>`;return s}
function fumaca(x,y,n=6,cor='#4A4440',esc=1){let s='';for(let i=0;i<n;i++)s+=`<g transform="translate(${x} ${y})"><g data-a="fumaca" data-ph="${(i/n).toFixed(2)}" data-esc="${esc}"><circle r="${(30+i%3*10)*esc}" fill="${cor}"/></g></g>`;return s}
/* FOGO (v9, medido na referência — ver fogo-medido.json): línguas em forma de folha/gota com 3 cores chapadas aninhadas
   (laranja #E46C30 por fora, âmbar #F0A848, miolo creme #FCE4AC), uma língua menor colada ao lado, cada uma tremulando
   sozinha (~3,7 Hz, altura ±15 %); brilho baixo em elipse no chão; brasas claras subindo devagar. Sem vermelho, sem zigue-zague. */
// cores ANTES do filtro de cor do vídeo (saturate 1.25 · contrast 1.04 · brightness .95): saem na tela como as medidas
// #E46C30 / #F0A848 / #FCE4AC. Fogo é luz: o motor tira o fogo (data-luz) do escurecimento de noite ('tom') com uma máscara.
const FOGO={fora:'#D87746',meio:'#EBB163',miolo:'#FFECBF'};
function folhaFogo(w,h,tx,cor,dx=0){const f=n=>n.toFixed(1);
  return `<path d="M${f(dx-w)},0 C${f(dx-w*1.02)},${f(-h*.3)} ${f(dx+tx-w*.3)},${f(-h*.62)} ${f(dx+tx)},${f(-h)} C${f(dx+tx+w*.12)},${f(-h*.66)} ${f(dx+w*1.02)},${f(-h*.34)} ${f(dx+w)},0 C${f(dx+w*.5)},${f(w*.18)} ${f(dx-w*.5)},${f(w*.18)} ${f(dx-w)},0Z" fill="${cor}"/>`}
// língua = 3 folhas: laranja atrás (a mais alta), âmbar deslocada para um lado (forma o 2º bico), miolo creme por cima
function lingua(x,w,h,ph,lado=1,P=FOGO){const L=.16*lado;
  return `<g transform="translate(${x.toFixed(1)} 0)"><g data-a="labareda" data-ph="${ph.toFixed(2)}">`+
    folhaFogo(w,h,L*w,P.fora)+folhaFogo(w*.78,h*.8,L*w*.7,P.meio,w*.32*lado)+folhaFogo(w*.4,h*.48,L*w*.4,P.miolo,w*.34*lado)+'</g></g>'}
function brasas(n,larg,alt,seed){const r=U.rng(seed);let s='';for(let i=0;i<n;i++)s+=`<g data-a="brasa" data-ph="${r().toFixed(3)}"><circle cx="${((r()-.5)*larg).toFixed(0)}" cy="${(-alt*(.5+r()*.6)).toFixed(0)}" r="${(2+r()*2).toFixed(1)}" fill="#F6E2B8"/></g>`;return s}
function fogo(x,y,e=1){const P=FOGO;return `<g data-luz="1" transform="translate(${x} ${y}) scale(${e})"><circle cx="0" cy="-70" r="240" fill="url(#fireglow)" opacity=".45"/>`+
  `<ellipse cx="0" cy="6" rx="220" ry="50" fill="#A8703C" opacity=".3"/>`+
  lingua(-66,44,120,1.3,1,P)+lingua(70,40,104,2.6,1,P)+lingua(0,62,180,0,1,P)+brasas(5,180,190,Math.round(x+y))+'</g>'}
function chuva(n=90,seed=3){const r=U.rng(seed);let s='<g data-a="chuva">';for(let i=0;i<n;i++){const x=r()*2100-90,y=r()*1180-100;s+=`<line x1="${x.toFixed(0)}" y1="${y.toFixed(0)}" x2="${(x-4).toFixed(0)}" y2="${(y+34).toFixed(0)}" stroke="#E6ECEE" stroke-width="2" opacity=".55"/>`}return s+'</g>'}
function navio(x,yb,esc=1,mv=null){const b=`translate(${x} ${yb}) scale(${esc})`;
  return `<g transform="${b}" data-b="${b}"${mv?` data-mv="${mv[0]},${mv[1]}"`:''}><path d="M-10,-60 L560,-60 L520,0 L30,0Z" fill="#2E2C2B"/>${R(-10,-64,570,6,'#E9E4D8')}${R(20,-24,500,5,'#A3503A')}${R(120,-104,260,40,'#EFE9DD')}${R(140,-94,240,4,'#C9C3B6')}${[150,190,230,270,310,350].map(q=>R(q,-88,18,16,'#3F4A55')).join('')}${R(220,-180,46,76,'#2E2C2B')}${R(220,-168,46,12,'#E8C56A')}${R(60,-200,4,140,'#3A3532')}${R(470,-190,4,130,'#3A3532')}<path d="M62,-198 L230,-110 M472,-188 L330,-110" stroke="#3A3532" stroke-width="1.5"/></g>`}
function cais(y,cor='#8A6A4A'){let s=R(-400,y,2720,26,cor)+R(-400,y+26,2720,6,U.shade(cor,-.25));for(let x=-380;x<2400;x+=120)s+=R(x,y+26,16,60,U.shade(cor,-.12));return s}
function agua(y,cor='#6B8D92'){const id=uid();let s=`<defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${U.shade(cor,.08)}"/><stop offset="1" stop-color="${U.shade(cor,-.12)}"/></linearGradient></defs>`+R(-400,y,2720,1600,`url(#${id})`);
  const r=U.rng(y);for(let i=0;i<26;i++)s+=R(-300+r()*2400,y+20+r()*700,40+r()*110,3,U.shade(cor,.25),'opacity=".55" rx="1.5"');return s}
function papelParede(x,y,w,h,l1,l2){return `<g transform="translate(${x} ${y}) rotate(-1.5)">${R(4,6,w,h,'#000','opacity=".18"')}${R(0,0,w,h,'#EFE3C8')}<text x="${w/2}" y="${h*.24}" text-anchor="middle" font-family="Fraunces,serif" font-weight="700" font-size="${w*.12}" fill="#2B2420">${l1}</text><text x="${w/2}" y="${h*.4}" text-anchor="middle" font-family="Fraunces,serif" font-weight="700" font-size="${w*.1}" fill="#8C2F2F">${l2}</text>${[.5,.57,.64,.71,.78,.85].map((q,i)=>R(w*.12,h*q,w*(.6+((i*37)%20)/100),h*.025,'#8E7F66')).join('')}</g>`}
/* interior (sala/escritório): parede clara com luz central, lambri escuro, piso de tábuas */
function interior(o){const id=uid(),p=o.parede||'#DCCFB4',l=o.lambri||'#6B4A35',pi=o.piso||'#5C4030';
  let s=`<defs><radialGradient id="${id}" cx="50%" cy="40%" r="70%"><stop offset="0" stop-color="${U.shade(p,.12)}"/><stop offset="1" stop-color="${U.shade(p,-.12)}"/></radialGradient></defs>`+R(-400,-300,2720,1700,`url(#${id})`);
  const ly=o.lambriY??640;s+=R(-400,ly,2720,o.lambriH??200,l)+R(-400,ly,2720,10,U.shade(l,.15));
  const py=ly+(o.lambriH??200);s+=R(-400,py,2720,1400,pi);for(let i=0;i<14;i++)s+=R(-400,py+i*i*5+i*14,2720,2,U.shade(pi,-.2),'opacity=".6"');
  return s}
const mesa=(x,y,w=700,cor='#3F6A4A')=>R(x,y,w,64,cor)+R(x,y+56,w,8,U.shade(cor,-.2))+R(x+30,y+64,18,150,'#4A3326')+R(x+w-48,y+64,18,150,'#4A3326');
const quadro=(x,y,w=240,h=150)=>R(x,y,w,h,'#9C7A3E')+R(x+12,y+12,w-24,h-24,'#B9CDD2')+`<path d="M${x+12},${y+h-12} Q${x+w*.3},${y+h*.35} ${x+w*.55},${y+h*.65} Q${x+w*.75},${y+h*.4} ${x+w-12},${y+h-12}Z" fill="#6E875A"/>`;
const janelaInt=(x,y,w=200,h=300,noite=false)=>R(x-10,y-10,w+20,h+20,'#EDE3CC')+R(x,y,w,h,noite?'#1F2A3E':'#BFD6DC')+R(x+w/2-3,y,6,h,'#EDE3CC')+R(x,y+h/2-3,w,6,'#EDE3CC');
const relogio=(x,y,r=50)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="#F4F1EA" stroke="#2E2A28" stroke-width="${r*.12}"/>${Array.from({length:12},(_,i)=>{const a=i*Math.PI/6;return `<line x1="${(x+Math.sin(a)*r*.72).toFixed(1)}" y1="${(y-Math.cos(a)*r*.72).toFixed(1)}" x2="${(x+Math.sin(a)*r*.84).toFixed(1)}" y2="${(y-Math.cos(a)*r*.84).toFixed(1)}" stroke="#2E2A28" stroke-width="${(r*(i%3?.04:.08)).toFixed(1)}"/>`}).join('')}<circle cx="${x}" cy="${y}" r="${r*.06}" fill="#B33"/><path d="M${x},${y} L${x},${y-r*.6} M${x},${y} L${x+r*.45},${y+r*.15}" stroke="#2E2A28" stroke-width="${r*.08}" stroke-linecap="round"/>`;
const bandeiraBR=(x,y,s=1)=>`<g transform="translate(${x} ${y}) scale(${s})">${R(0,0,3,140,'#5E554C')}${R(3,0,84,58,'#3E8A4A')}<polygon points="45,6 82,29 45,52 8,29" fill="#E8C34A"/><circle cx="45" cy="29" r="12" fill="#2F4A8A"/></g>`;
function cortico(x,yb,w=900,h=260){const r=U.rng(x+w);let s=R(x,yb-h,w,h,'#D2C2A2')+R(x,yb-h,w,14,'#B5A483');const n=Math.floor(w/120);
  for(let i=0;i<n;i++){const px=x+20+i*(w-40)/n;s+=R(px,yb-110,52,110,U.pick(r,['#5A6B5A','#6E4E3A','#4E5A6E']))+R(px+70,yb-h+60,40,46,'#3F4A3A')+R(px+64,yb-h+52,52,6,'#B5A483')}
  s+=`<path d="M${x},${yb-h+40} Q${x+w/2},${yb-h+90} ${x+w},${yb-h+40}" stroke="#3A3532" stroke-width="2" fill="none"/>`;
  for(let i=0;i<10;i++){const px=x+40+i*(w-80)/10,py=yb-h+52+Math.sin(i/9*Math.PI)*46;s+=R(px,py,34+r()*20,40+r()*24,U.pick(r,['#F0ECE4','#C7D1D9','#D98A8A','#E4D9C2','#9FAFC0']))}
  return s}

/* fachada vista de perto: parede inteira com portas/janelas grandes */
function fachadaPerto(o){const c=o.cor||'#E4D6BD',y=o.y??1080,top=o.topo??-300;let s=R(-400,top,2720,y-top+400,c)+R(-400,y-60,2720,60,U.shade(c,-.14))+R(-400,top,2720,40,U.shade(c,.12));
  for(const e of (o.vaos||[])){const w=e.w||260,h=e.h||(e.tipo==='porta'?w*2.1:w*1.6),bx=e.x-w/2,by=e.tipo==='porta'?y-h:(e.y??y-h-300),moldura=U.shade(c,.22);
    s+=`<path d="M${bx-18},${by+h} L${bx-18},${by+w/2} A${w/2+18},${w/2+18} 0 0 1 ${bx+w+18},${by+w/2} L${bx+w+18},${by+h}Z" fill="${moldura}"/>`;
    const cor=e.tipo==='porta'?(e.aberta?'#2A1E18':'#4A3326'):'#344731';
    s+=`<path d="M${bx},${by+h} L${bx},${by+w/2} A${w/2},${w/2} 0 0 1 ${bx+w},${by+w/2} L${bx+w},${by+h}Z" fill="${cor}"/>`;
    if(!e.aberta){s+=R(e.x-3,by+w*.25,6,h-w*.25,U.shade(cor,-.3),'opacity=".8"');
      for(const k of [.38,.62,.84])s+=R(bx+w*.1,by+h*k,w*.32,h*.12,U.shade(cor,.08),'opacity=".7"')+R(bx+w*.58,by+h*k,w*.32,h*.12,U.shade(cor,.08),'opacity=".7"')}
    if(e.tipo!=='porta'&&e.sacada!==false){s+=R(bx-40,by+h-6,w+80,12,'#2E2A28')+R(bx-40,by+h-70,w+80,8,'#2E2A28');for(let k=0;k<9;k++)s+=R(bx-36+k*(w+72)/8,by+h-66,5,62,'#2E2A28')}}
  if(o.varal)s+=`<path d="M-400,${o.varal} Q960,${o.varal+80} 2320,${o.varal}" stroke="#3A3532" stroke-width="3" fill="none"/>`+Array.from({length:12},(_,i)=>R(-200+i*190,o.varal+12+Math.sin(i/11*Math.PI)*70,70+(i%3)*24,90+(i%2)*40,['#F0ECE4','#C7D1D9','#D98A8A','#E4D9C2','#9FAFC0','#C9B79A'][i%6])).join('');
  return s}

/* -------------------------- FUNDOS PRONTOS ----------------------------- */
const FUNDOS={
  /* cidade colonial: céu grande, morros com mata, casario, calçada e rua de terra */
  cidade(o){const H=o.horizonte??480,B=o.base??720;let s=ceu(o.ceu||'dia',B);
    if(o.sol!==false)s+=sol(...(o.sol||[1480,200,56]),o.corSol||'#F6EBCB');
    if(o.nuvens!==false)s+=nuvem(320,H-300,1.1,o.corNuvem)+nuvem(1180,H-370,.8,o.corNuvem,.85,[160,0])+nuvem(1760,H-240,.95,o.corNuvem,.9,[-90,0]);
    s+=morros(H,o.morro1||'#7D8967',o.semente||3,o.amp||90)+morros(H+70,o.morro2||'#6E875A',(o.semente||3)+7,o.amp?o.amp*.7:60);
    if(o.mata!==false)s+=matas(H+110,(o.semente||3)+2,{r:30,palmeiras:o.palmeiras??3,cores:o.coresMata});
    if(o.igreja)s+=igreja(o.igreja[0],B,o.igreja[1]||.55);
    if(o.casas!==false){const e=o.escCasas||1;s+=casario(B,o.semente||21,{h:o.altCasas||[170,270],w:o.largCasas,cores:o.cores,telhados:o.telhados,esc:e,vazios:o.vazios,x0:-120/e,x1:2040/e+200})}
    s+=calcada(B,o.corCalcada)+chao(B+20,o.chao||'#B89A70',{luzX:o.luzX});
    if(o.postes){s+=fios(o.postes,B+40);for(const px of o.postes)s+=poste(px,B+40)}
    for(const lx of (o.lampioes||[]))s+=lampiao(lx,B+30,!!o.acesos);
    return s},
  campo(o){const H=o.horizonte??620;let s=ceu(o.ceu||'dia',H);if(o.sol!==false)s+=sol(...(o.sol||[1500,220,56]));
    s+=nuvem(400,H-360,1)+nuvem(1500,H-420,.8,undefined,.85,[-80,0])+morros(H,'#8E9E78',o.semente||5,60)+matas(H+40,(o.semente||5)+1,{r:34,palmeiras:o.palmeiras||0})+chao(H+40,o.chao||'#9FAE6C');return s},
  porto(o){const H=o.horizonte??520;let s=ceu(o.ceu||'dia',H);if(o.sol!==false)s+=sol(...(o.sol||[1500,200,56]),o.corSol||'#F6EBCB');
    s+=nuvem(500,H-300,1.1)+nuvem(1400,H-340,.9,undefined,.85,[-60,0])+morros(H,'#7E8E78',o.semente||12,120)+morros(H+10,'#6F8466',(o.semente||12)+4,60)+matas(H+20,(o.semente||12)+2,{r:22,cores:['#58744A','#4E6A42']})+agua(H+20,o.agua||'#6B8D92');
    return s},
  interior:(o)=>interior(o),
  liso:(o)=>R(-400,-300,2720,1700,o.cor||'#C9AF88')
};

/* ------------------------------ MULTIDÃO -------------------------------- */
function multidao(o){const r=U.rng(o.semente||1),items=[],n=o.n||8,F=o.fileiras||1;
  for(let i=0;i<n*F;i++){const fi=i%F,ii=Math.floor(i/F),hh=o.h*(.92+r()*.14)*(1-fi*.03),yy=o.y-fi*o.h*.09+(r()-.5)*(o.yv??10),xx=U.lerp(o.x0,o.x1,n>1?ii/(n-1):.5)+(fi%2?o.h*.07:0)+(r()-.5)*(o.jx??20);
    const mulher=r()<(o.mulheres??.3),elite=r()<(o.elite??.2);
    const p={x:xx,y:yy,h:hh,dir:o.dir??(r()<.5?1:-1),pele:U.pick(r,PAL.pele),cabelo:U.pick(r,PAL.cabelo),anda:o.anda||false,mv:o.mv,cls:o.cls||null,fase:o.sinc?0:r()*6.28,sujo:o.sujo||0,fuzil:o.fuzil,mochila:o.mochilas&&r()<o.mochilas?U.pick(r,['#4F6E9A','#8A6E58','#5E7E4F']):false,saco:o.sacos&&r()<o.sacos,crianca:o.criancas&&r()<o.criancas,fala:o.fala&&r()<o.fala};
    if(p.crianca)p.h*=.62;
    /* vida (padrão 1; vida:0 desliga): na referência quase nenhum plano fica parado — quem está de pé respira, troca o peso,
       vira para o lado, conversa e gesticula, e sempre passa alguém andando entre os parados */
    const V=o.vida??1,formacao=!!(o.uniforme||o.sinc);
    if(V&&!p.anda){const cl=[o.cls||'respirar'];if(r()<.18*V)cl.push('olhar');p.cls=cl.join(' ');
      if(!formacao&&r()<.3*V)p.fala=true;
      if(!formacao&&(o.braco==null||o.braco==='mix')&&r()<.22*V)p._gesto=true;
      if(!formacao&&r()<(o.passantes??.12*V)){p.anda=true;p.cls=null;p.vel=(r()<.5?-1:1)*.3*hh*(.8+r()*.4);p.dir=Math.sign(p.vel)}}
    if(o.uniforme){Object.assign(p,{paleto:o.uniforme[0],camisa:o.uniforme[0],calca:o.uniforme[1],chapeu:o.uniforme[2]||'kepi',braco:o.braco||'baixo',bigode:r()<.3})}
    else if(mulher){Object.assign(p,{vestido:U.pick(r,PAL.vestido),chapeu:r()<.5?'feminino':null,coque:true,corChapeu:U.pick(r,PAL.chapeuF),flor:U.pick(r,PAL.flor),braco:o.braco==='mix'?(r()<.5?'cruzado':'baixo'):(o.braco||'baixo')})}
    else{const pal=elite||r()<.45;Object.assign(p,{camisa:U.pick(r,PAL.camisa),paleto:pal?U.pick(r,PAL.paleto):null,calca:U.pick(r,PAL.calca),
      chapeu:r()<(o.chapeus??.75)?U.pick(r,elite?['cartola','coco']:(o.tipos||['palha','palha','coco','boina'])):null,careca:r()<.12,bigode:r()<.35,barba:r()<.12,suspensorio:!pal&&r()<.25,
      braco:o.braco==='mix'?U.pick(r,['cruzado','baixo','baixo','costas']):(o.braco||'baixo'),semcamisa:o.semcamisa&&r()<o.semcamisa})}
    if(p._gesto&&!p.anda&&!p.vestido)p.braco='gesto';delete p._gesto;
    items.push([yy,pessoa(Object.assign(p,o.extra||{}))])}
  return items.sort((a,b)=>a[0]-b[0]).map(q=>q[1]).join('')}

const ITENS={
  fundo:e=>(FUNDOS[e.nome]||FUNDOS.liso)(e), pessoa:e=>pessoa(e), multidao:e=>multidao(e),
  sobrado:e=>sobrado(e.x,e.y,e.w,e.h,e.cor||'#E4D6BD',e), casario:e=>casario(e.y,e.semente||1,e), igreja:e=>igreja(e.x,e.y,e.esc||1),
  arvore:e=>arvore(e.x,e.y,e.r,e.cor), matas:e=>matas(e.y,e.semente||1,e), palmeira:e=>palmeira(e.x,e.y,e.h), nuvem:e=>nuvem(e.x,e.y,e.esc||1,e.cor,e.op,e.mv),
  chao:e=>chao(e.y,e.cor||'#C9AF88',e), calcada:e=>calcada(e.y,e.cor), poste:e=>poste(e.x,e.y,e.h), lampiao:e=>lampiao(e.x,e.y,e.aceso),
  bonde:e=>bonde(e.x,e.y,e.mv,e), carroca:e=>carroca(e.x,e.y,e.mv,e), entulho:e=>entulho(e.x,e.y,e.w,e.cor), parede:e=>paredeQuebrada(e.x,e.y,e.w,e.h,e.cor||'#E4D6BD'),
  poeira:e=>poeira(e.x,e.y,e.n,e.esp,e.cor), fumaca:e=>fumaca(e.x,e.y,e.n,e.cor,e.esc||1), fogo:e=>fogo(e.x,e.y,e.esc||1), chuva:e=>chuva(e.n,e.semente),
  navio:e=>navio(e.x,e.y,e.esc||1,e.mv), cais:e=>cais(e.y,e.cor), agua:e=>agua(e.y,e.cor), cartaz:e=>papelParede(e.x,e.y,e.w||220,e.h||290,e.l1||'VACINA',e.l2||'OBRIGATÓRIA'),
  mesa:e=>mesa(e.x,e.y,e.w,e.cor), quadro:e=>quadro(e.x,e.y,e.w,e.h), janela:e=>janelaInt(e.x,e.y,e.w,e.h,e.noite), relogio:e=>relogio(e.x,e.y,e.r), bandeira:e=>bandeiraBR(e.x,e.y,e.esc||1),
  fachada:e=>fachadaPerto(e),
  corda:e=>{let s='';const xs=e.xs;for(let i=0;i<xs.length;i++){s+=R(xs[i]-4,e.y-e.h,8,e.h,'#5A3F2A')+`<ellipse cx="${xs[i]}" cy="${e.y}" rx="14" ry="4" fill="#4A3326"/><circle cx="${xs[i]}" cy="${e.y-e.h}" r="6" fill="#5A3F2A"/>`;if(i<xs.length-1)s+=`<path d="M${xs[i]},${e.y-e.h+6} Q${(xs[i]+xs[i+1])/2},${e.y-e.h+40} ${xs[i+1]},${e.y-e.h+6}" stroke="#C9AE7A" stroke-width="5" fill="none"/>`}return s},
  cortico:e=>cortico(e.x,e.y,e.w,e.h), sol:e=>sol(e.x,e.y,e.r,e.cor),
  rato:e=>{const b=`translate(${e.x} ${e.y}) scale(${(e.dir||1)*(e.esc||1)} ${e.esc||1})`;return `<g transform="${b}" data-b="${b}" data-mv="${(e.mv||[0,0]).join(',')}"><ellipse cx="0" cy="-7" rx="16" ry="7" fill="#5A4E44"/><circle cx="15" cy="-9" r="6" fill="#5A4E44"/><circle cx="12" cy="-15" r="3" fill="#7A6A5E"/><circle cx="20" cy="-8" r="1.6" fill="#C98A8A"/><path d="M-15 -6 Q-32 -2 -38 -12" stroke="#5A4E44" stroke-width="2.5" fill="none"/></g>`},
  letreiro:e=>`<g transform="translate(${e.x} ${e.y})">${R(-e.w/2,0,e.w,e.h||46,e.cor||'#EFE3C8')}${R(-e.w/2,(e.h||46)-5,e.w,5,'#000','opacity=".12"')}<text x="0" y="${(e.h||46)*.7}" text-anchor="middle" font-family="Barlow Condensed,sans-serif" font-weight="800" font-size="${(e.h||46)*.58}" letter-spacing="2" fill="${e.corTexto||'#2B2420'}">${e.texto}</text></g>`,
  trouxa:e=>`<g transform="translate(${e.x} ${e.y})"><ellipse cx="0" cy="-${(e.r||22)*.8}" rx="${e.r||22}" ry="${(e.r||22)*.8}" fill="${e.cor||'#C9B79A'}"/><path d="M-6 -${(e.r||22)*1.5} l6 -8 l6 8z" fill="${U.shade(e.cor||'#C9B79A',-.2)}"/></g>`,
  ret:e=>R(e.x,e.y,e.w,e.h,e.cor||'#000',e.extra||''), svg:e=>e.d, tom:e=>R(-400,-300,2720,1700,e.cor||'#000',`opacity="${e.op??.2}" data-tom="1"`)
};
global.BIB={U,PAL,pessoa,FUNDOS,ITENS,uid,lingua,brasas,FOGO};
})(window);
