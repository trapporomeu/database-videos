"""Verifica se toda pessoa/veículo em movimento olha para o lado em que anda.
Uso: sirva a pasta (python -m http.server 8765) e rode: python analise/verifica_direcao.py [roteiro]"""
import asyncio, sys
from playwright.async_api import async_playwright
JS = '''()=>{const out=[];const M=MOTOR;M.planos.forEach((p,i)=>{M.renderAt(p.t0+0.5);
 for(const el of document.querySelectorAll('#cam [data-vel],#cam [data-mv]')){
  const m=(el.dataset.b||'').match(/scale\\((-?[\\d.]+)/);if(!m)continue;const sx=Math.sign(+m[1]);
  const mov=el.dataset.vel?+el.dataset.vel:+el.dataset.mv.split(',')[0];if(!mov)continue;
  const tipo=el.querySelector('[data-a="perna"],[data-a="pernaC"]')?'pessoa':(el.querySelector('[data-a="giro"],[data-a="cavalo"],[data-a="remo"]')?'veículo':'');
  if(tipo&&Math.sign(mov)!==sx)out.push(`plano ${i+1}: ${tipo} anda para ${mov>0?'a direita':'a esquerda'} mas olha para o outro lado`)}});return out}'''
async def main(r):
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.goto(f'http://127.0.0.1:8765/index.html?render&r={r}'); await pg.wait_for_function('window.PRONTO')
        res = await pg.evaluate(JS); print(r, '->', len(res), 'problema(s)'); print('\n'.join(res)); await b.close()
asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else 'roteiro'))
