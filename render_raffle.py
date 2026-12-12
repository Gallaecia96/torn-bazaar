from playwright.sync_api import sync_playwright
W,H=469,150
html=f'''<html><head><style>
@font-face{{font-family:Idq;src:url(parts/idiqlat-latin-400-normal.woff2)}}
body{{margin:0}} #c{{position:relative;width:{W}px;height:{H}px;background:url(parts/paper.jpg) center/cover;font-family:Idq,serif;color:#3a2410;text-align:center}}
.f{{position:absolute;left:14px;top:12px;width:441px;height:{H-24}px}}
.k{{position:absolute;left:0;right:0;font-weight:bold}}
</style></head><body><div id="c">
<img class="f" src="parts/frame-raffle.svg">
<div class="k" style="top:26px;font-size:10px;letter-spacing:2px;color:#C8842A">NEW · NOW ON</div>
<div class="k" style="top:38px;font-size:23px;color:#2a1a0a">The Bottle Cap Raffle</div>
<div class="k" style="top:70px;font-size:11.5px">Win up to <span style="color:#C8842A">5 Xanax</span> · 3 winners · draw by 19 December</div>
<div style="position:absolute;left:{(W-150)/2}px;top:92px;width:150px;height:28px;line-height:29px;background:#D38B2B;color:#fff;font-weight:bold;font-size:11.5px;letter-spacing:1px;border-radius:3px;box-shadow:0 0 0 1.5px #D38B2B,2px 1px 0 1px #D38B2B,-2px -1px 0 1px #D38B2B">ENTER THE RAFFLE</div>
</div></body></html>'''
open('render_raffle.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=2.4)
    pg.goto('file:///home/claude/torn-bazaar/render_raffle.html'); pg.wait_for_timeout(800)
    pg.screenshot(path='parts/raffle.jpg',type='jpeg',quality=88); b.close()
