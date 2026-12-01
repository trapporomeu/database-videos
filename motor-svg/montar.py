"""Monta o vídeo a partir de blocos de narração.
  python montar.py blocos-revolta.json            -> gera narração provisória (Piper), mede, escreve roteiro.json, narracao.wav, legendas.srt
Para trocar a voz: grave/gere cada bloco (ex.: ElevenLabs) e salve como narracao/b001.mp3, b002.mp3 ... (mesma ordem de narracao.txt);
rode de novo: os arquivos prontos substituem a voz provisória e todo o tempo dos planos se reajusta sozinho."""
import json, os, subprocess, sys, wave, math, re
import numpy as np
AQUI=os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
SR=48000; CARD=4.6; GAP=0.5; TITULO=5.5
def dur(p):
    o=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout.strip();return float(o)
# RITMO: desacelera a voz pronta sem mudar o tom (1 = como veio; 0.85 = 15 % mais lenta). Medido: o narrador da referência fala
# 149–162 palavras/min (só contando o tempo em que fala); a voz Adam do Voicebox saiu a 184 → ritmo 0.85 deixa em ~156.
# Defina "ritmo" no blocos-<tema>.json ou passe --ritmo 0.85. Usa o filtro rubberband (melhor) ou atempo se o ffmpeg não tiver.
RITMO=1.0
def _tem_rubberband():
    try:return 'rubberband' in subprocess.run(['ffmpeg','-hide_banner','-filters'],capture_output=True,text=True).stdout
    except Exception:return False
def to_wav(src,dst,grave=True):
    lento=''
    if not grave and abs(RITMO-1)>1e-3:lento=(f',rubberband=tempo={RITMO}:transients=smooth:formant=preserved' if _tem_rubberband() else f',atempo={RITMO}')
    af='asetrate=16000*0.92,aresample=48000,atempo=1.087,highpass=f=70,lowpass=f=7600,acompressor=threshold=-20dB:ratio=3' if grave else 'aresample=48000'+lento
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-af',af,'-ac','1','-ar',str(SR),dst],check=True)
def silencio(s): return np.zeros(int(s*SR),np.float32)
def ler(p):
    import soundfile as sf; a,sr=sf.read(p,dtype='float32'); return a if a.ndim==1 else a.mean(1)
def piper(texto,saida):
    voz=os.path.join(AQUI,'vozes','pt-br-edresson-low.onnx')
    subprocess.run([sys.executable,'-m','piper','-m',voz,'-f',saida,'--length-scale','1.12','--sentence-silence','0.35','--noise-scale','0.55'],input=texto.encode(),check=True,capture_output=True)
def musica(T,seed=1):
    # pad Dm–Bb–F–C; cada acorde é sintetizado só no seu trecho (rápido mesmo para 30 min)
    n=int(T*SR); out=np.zeros(n,dtype=np.float32)
    acordes=[[146.8,220,293.7,349.2],[116.5,174.6,233.1,293.7],[174.6,220,261.6,349.2],[130.8,196,261.6,329.6]]   # Dm Bb F C
    seg=8.0
    for i in range(int(T/seg)+1):
        a=acordes[i%4];t0=i*seg;i0=max(0,int((t0-1)*SR));i1=min(n,int((t0+seg+1.5)*SR))
        if i1<=i0:continue
        tt=(np.arange(i0,i1)/SR-t0).astype(np.float32)
        env=np.clip(np.minimum((tt+1)/2.5,(seg+1.5-tt)/2.5),0,1)
        for f in a: out[i0:i1]+=(np.sin(2*np.pi*f*tt)+.3*np.sin(2*np.pi*2*f*tt+.5))*env*.06
    k=int(SR*0.004);c=np.cumsum(np.concatenate([[0],out]));out=((c[k:]-c[:-k])/k).astype(np.float32);out=np.pad(out,(k//2,n-len(out)-k//2))
    t=np.arange(n,dtype=np.float32)/SR
    return out*(1+.15*np.sin(2*np.pi*t/9))
def main(arq,ritmo=None):
    global RITMO
    D=json.load(open(arq,encoding='utf-8'));blocos=D['blocos']
    RITMO=float(ritmo if ritmo is not None else D.get('ritmo',1.0))
    if RITMO!=1.0:print(f'voz pronta desacelerada: ritmo {RITMO}')
    os.makedirs('narracao',exist_ok=True);os.makedirs('_tts',exist_ok=True)
    open('narracao.txt','w',encoding='utf-8').write('\n'.join(f'b{i+1:03d}: {b["texto"]}' for i,b in enumerate(blocos)))
    planos=[];faixa=[];t=0.0;srt=[]
    def add_audio(a):
        nonlocal t; faixa.append(a); t+=len(a)/SR
    # abertura (blocos antes do primeiro capítulo), depois cartela do canal
    titulo_feito=False
    for i,b in enumerate(blocos):
        nome=f'b{i+1:03d}'
        if b.get('cartao') and not titulo_feito:
            titulo_feito=True
            planos.append(dict(dur=TITULO,transicao='mergulho',cam=dict(z=[1,1.03]),el=[dict(t='fundo',nome='liso',cor='#15130F'),
              dict(t='svg',d=f'<text x="960" y="520" text-anchor="middle" font-family="Fraunces,serif" font-weight="700" font-size="120" fill="#F4EBD3" letter-spacing="6">{D.get("canal","").upper()}</text><rect x="760" y="570" width="400" height="4" fill="#E8B347"/><text x="960" y="650" text-anchor="middle" font-family="Barlow Condensed,sans-serif" font-weight="600" font-size="44" letter-spacing="10" fill="#E8B347">{D["titulo"].upper()}</text>')]))
            add_audio(silencio(TITULO))
        pronto=[os.path.join('narracao',nome+x) for x in ('.mp3','.wav','.m4a') if os.path.exists(os.path.join('narracao',nome+x))]
        import hashlib;h=hashlib.md5(b['texto'].encode()).hexdigest()[:12]
        wav=os.path.join('_tts',(nome+(f'_r{RITMO:g}' if RITMO!=1.0 else '') if pronto else 't'+h)+'.wav')  # cache da voz provisória pelo texto (mudar a ordem dos blocos não troca as falas)
        if pronto: to_wav(pronto[0],wav,grave=False)
        elif not os.path.exists(wav):
            raw=os.path.join('_tts','t'+h+'_raw.wav');piper(b['texto'],raw);to_wav(raw,wav)
        a=ler(wav); d=len(a)/SR
        if b.get('cartao'):
            p0=json.loads(json.dumps(b['planos'][0]));p0.pop('p',None);[p0.pop(k,None) for k in ('local','placa','papel','chamada','pergunta')]
            p0.update(dur=CARD,cartao=dict(b['cartao'],ate=3.9),transicao='corte');planos.append(p0);add_audio(silencio(CARD))
        tot=d+GAP; ps=b['planos']; soma=sum(p.get('p',1) for p in ps)
        ini=t
        for j,p in enumerate(ps):
            q=json.loads(json.dumps(p));w=q.pop('p',1);q['dur']=round(max(2.6,tot*w/soma),3)
            if j==0 and b.get('local') and 'local' not in q:q['local']=b['local']
            planos.append(q)
        real=sum(pp['dur'] for pp in planos[-len(ps):])
        add_audio(np.concatenate([a,silencio(real-d)]))
        # legendas: divide o bloco por frases, tempo proporcional ao nº de caracteres
        frases=[f.strip() for f in re.split(r'(?<=[.!?:])\s+',b['texto']) if f.strip()];tc=sum(len(f) for f in frases);x=ini
        for f in frases:
            dd=d*len(f)/tc;srt.append((x,x+dd,f));x+=dd
    voz=np.concatenate(faixa).astype(np.float32);T=len(voz)/SR
    mus=musica(T+1)[:len(voz)];mus=np.pad(mus,(0,len(voz)-len(mus)));
    k=int(SR*.3);c=np.cumsum(np.concatenate([[0],np.abs(voz).astype(np.float64)]));env=np.pad((c[k:]-c[:-k])/k,(k//2,len(voz)-(len(c)-k)-k//2));duck=1-.55*np.clip(env/ (env.max()*.25+1e-9),0,1)
    mix=voz/ (np.abs(voz).max()+1e-9)*.9+mus*duck*.9
    import soundfile as sf;sf.write('_tts/mix.wav',mix,SR)
    subprocess.run(['ffmpeg','-v','error','-y','-i','_tts/mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=7','-ar','48000','-c:a','pcm_s16le','narracao.wav'],check=True)
    fmt=lambda s:f'{int(s//3600):02d}:{int(s%3600//60):02d}:{int(s%60):02d},{int(s*1000%1000):03d}'
    open('legendas.srt','w',encoding='utf-8').write('\n'.join(f'{i+1}\n{fmt(a)} --> {fmt(b)}\n{txt}\n' for i,(a,b,txt) in enumerate(srt)))
    rot=dict(titulo=D['titulo'],fps=30,largura=1920,altura=1080,planos=planos)
    json.dump(rot,open('roteiro.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    open('roteiro.js','w',encoding='utf-8').write('window.ROTEIRO='+json.dumps(rot,ensure_ascii=False)+';\n')
    print(f'{len(blocos)} blocos -> {len(planos)} planos, {T/60:.1f} min. Arquivos: roteiro.json, narracao.wav, legendas.srt, narracao.txt')
if __name__=='__main__':
    args=[x for x in sys.argv[1:] if not x.startswith('--')];r=None
    if '--ritmo' in sys.argv:r=sys.argv[sys.argv.index('--ritmo')+1];args=[x for x in args if x!=r]
    main(args[0] if args else 'blocos-revolta.json',r)
