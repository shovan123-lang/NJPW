import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':840,'height':1056})
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/sc91/MAG_SC91.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(1200)
        # overflow check: any element whose bottom passes its page bottom - 36px safe line
        o=await pg.evaluate('''()=>{const out=[];document.querySelectorAll('.page').forEach((pg,i)=>{const pr=pg.getBoundingClientRect();
          pg.querySelectorAll('p,div,figure,table').forEach(el=>{if(el.children.length>8)return;const r=el.getBoundingClientRect();
          if(r.height>0&&r.bottom>pr.bottom-30&&!el.closest('[data-bleed]')&&getComputedStyle(el).position!=='absolute'){const t=(el.innerText||'').trim().slice(0,50);if(t)out.push((i+1)+': '+Math.round(r.bottom-pr.top)+' '+t)}})
          ;const cols=pg.querySelectorAll('.cols');cols.forEach(c=>{if(c.scrollHeight>c.clientHeight+2||c.scrollWidth>c.clientWidth+2)out.push((i+1)+': COLS OVERFLOW '+c.scrollWidth+'>'+c.clientWidth)})});return out}''')
        print('\n'.join(o[:40]))
        await pg.pdf(path='/home/claude/sc91/MAG_SC91-canvas.pdf',width='8.75in',height='11in',print_background=True)
        print('ERR',errs)
        await b.close()
asyncio.run(main())
