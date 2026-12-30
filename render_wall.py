from playwright.sync_api import sync_playwright
W,H=469,212
html=f'''<html><head><style>
@font-face{{font-family:Idq;src:url(parts/idiqlat-latin-400-normal.woff2)}}
body{{margin:0}} #c{{position:relative;width:{W}px;height:{H}px;background:url(parts/paper.jpg) center/cover;font-family:Idq,serif;color:#3a2410;text-align:center}}
.f{{position:absolute;left:14px;top:12px;width:441px;height:{H-24}px}}
.k{{position:absolute;left:0;right:0;font-weight:bold}}
.id{{font-weight:normal;color:#7a5f3c}}
</style></head><body><div id="c">
<img class="f" src="parts/frame-raffle.svg">
<div class="k" style="top:26px;font-size:10px;letter-spacing:2px;color:#C8842A">BUY-MUGGERS</div>
<div class="k" style="top:38px;font-size:21px;color:#2a1a0a">Wall of Fame</div>
<div class="k" style="top:66px;font-size:9.5px;font-weight:normal;color:#7a5f3c">bought a bargain, then came back for the change</div>
<div class="k" style="top:86px;font-size:8px;letter-spacing:1.5px;color:#C8842A">1ST PLACE</div>
<div class="k" style="top:96px;font-size:19px;color:#2a1a0a">jimothyburglary <span class="id" style="font-size:12px">[4430347]</span></div>
<div class="k" style="top:129px;font-size:8px;letter-spacing:1.5px;color:#C8842A">2ND PLACE</div>
<div class="k" style="top:138px;font-size:14px;color:#2a1a0a">KingJackM8 <span class="id" style="font-size:10px">[4238024]</span></div>
<div class="k" style="top:165px;font-size:10.5px">fearnot1 <span class="id">[4241420]</span> &nbsp;·&nbsp; Starnight <span class="id">[4428243]</span></div>
</div></body></html>'''
open('render_wall.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=2.4)
    pg.goto('file:///home/claude/torn-bazaar/render_wall.html'); pg.wait_for_timeout(800)
    pg.screenshot(path='parts/wall-of-fame.jpg',type='jpeg',quality=88); b.close()
