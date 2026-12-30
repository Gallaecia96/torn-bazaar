from playwright.sync_api import sync_playwright
W=469
html=f'''<html><head><style>
@font-face{{font-family:Idq;src:url(parts/idiqlat-latin-400-normal.woff2)}}
body{{margin:0}}
#c{{position:relative;width:{W}px;background:url(parts/paper.jpg) center/cover;font-family:Idq,serif;color:#3a2410;text-align:center;padding:12px 14px;box-sizing:border-box}}
#in{{position:relative;padding:26px 20px 28px}}
.f{{position:absolute;inset:0;width:100%;height:100%}}
p{{margin:0;position:relative;font-weight:bold;letter-spacing:.6px}}
.lbl{{font-size:8.5px;letter-spacing:2.5px;color:#C8842A}}
.id{{font-weight:normal;color:#7a5f3c;letter-spacing:.4px}}
</style></head><body><div id="c"><div id="in">
<img class="f" src="parts/frame-raffle.svg">
<p class="lbl" style="font-size:10px">BUY-MUGGERS</p>
<p style="font-size:22px;color:#2a1a0a;letter-spacing:1.2px;margin-top:4px">Wall of Fame</p>
<p style="font-size:10px;font-weight:normal;color:#7a5f3c;margin-top:6px">bought a bargain, then came back for the change</p>
<p class="lbl" style="margin-top:20px">1ST PLACE</p>
<p style="font-size:19px;color:#2a1a0a;letter-spacing:1px;margin-top:5px">jimothyburglary &nbsp;<span class="id" style="font-size:12px">[4430347]</span></p>
<p class="lbl" style="margin-top:18px">2ND PLACE</p>
<p style="font-size:14.5px;color:#2a1a0a;letter-spacing:.9px;margin-top:5px">KingJackM8 &nbsp;<span class="id" style="font-size:10.5px">[4238024]</span></p>
<p class="lbl" style="margin-top:18px">ALSO HONOURED</p>
<p style="font-size:11px;margin-top:6px">fearnot1 &nbsp;<span class="id">[4241420]</span> &nbsp;&nbsp;·&nbsp;&nbsp; Starnight &nbsp;<span class="id">[4428243]</span></p>
<p style="font-size:11px;font-weight:normal;margin-top:22px;color:#3a2410">Feel free to mug or hosp without remorse ;)</p>
</div></div></body></html>'''
open('render_wall.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':W,'height':400},device_scale_factor=2.4)
    pg.goto('file:///home/claude/torn-bazaar/render_wall.html'); pg.wait_for_timeout(800)
    pg.locator('#c').screenshot(path='parts/wall-of-fame.jpg',type='jpeg',quality=88); b.close()
