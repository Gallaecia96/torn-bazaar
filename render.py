# Renders the banner (paper + frames + text SVGs) into 3 stacked JPG slices.
from playwright.sync_api import sync_playwright
W,H=469,352
def a(n,x,y,w,h): return f'<img src="parts/{n}.svg" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
body_y=119
els=[a('frame-header',14,14,441,97),a('title',14+(441-203)/2,40,203,26),a('fair-prices',14+(441-61)/2,75,61,10),
 a('frame-body',14,body_y,441,219),a('favourite',14+(441-250)/2,body_y+28,250,11),a('items',14+(441-40)/2,body_y+53,40,72)]
sx=14+(441-297)/2; sy=body_y+141
els+= [a('sell-line',sx,sy,157,11),a('pricelist',sx+160,sy+1.1,51,7),a('open-trade',sx+214,sy,83,11),
 a('trade-button',14+(441-84)/2,body_y+162,84,31)]
html=f'''<html><body style="margin:0"><div id="c" style="position:relative;width:{W}px;height:{H}px;background:url(parts/paper.jpg) center/cover">{"".join(els)}</div></body></html>'''
open('render.html','w').write(html)
slices=[('banner-1',0,252),('banner-2',252,274),('banner-3',274,H)]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=2.4)
    pg.goto('file:///home/claude/torn-bazaar/render.html'); pg.wait_for_timeout(600)
    for n,y0,y1 in slices:
        pg.screenshot(path=f'parts/{n}.jpg',type='jpeg',quality=88,clip={'x':0,'y':y0,'width':W,'height':y1-y0})
    pg.screenshot(path='banner-full.png'); b.close()
