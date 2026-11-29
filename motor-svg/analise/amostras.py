"""Renderiza quadros do motor (3 por plano) em 480x270 para medir. Uso: python amostras.py pasta_saida"""
import asyncio,json,sys,os
from playwright.async_api import async_playwright
from PIL import Image
async def main(out):
    os.makedirs(out,exist_ok=True)
    rot=json.load(open('/home/claude/motor2/roteiro.json'));ts=[];t=0
    for p in rot['planos']:
        for k in (.3,.6,.9): ts.append(t+p['dur']*k)
        t+=p['dur']
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1920,'height':1080})
        await pg.goto('http://127.0.0.1:8765/index.html?render');await pg.wait_for_function('window.PRONTO')
        for i,tt in enumerate(ts):
            await pg.evaluate(f'renderAt({tt})');await pg.screenshot(path='/tmp/_a.png')
            Image.open('/tmp/_a.png').convert('RGB').resize((480,270),Image.LANCZOS).save(f'{out}/a_{i:04d}.jpg',quality=88)
        await b.close()
asyncio.run(main(sys.argv[1]))
