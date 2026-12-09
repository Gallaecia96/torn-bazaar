import sys
S=1.4
def px(v): return f"{round(v*S,1)}px"
def img(base,name,w,h,alt,extra=""):
    return f'<img src="{base}{name}.svg" alt="{alt}" width="{round(w*S)}" height="{round(h*S)}" style="border:0;{extra}">'
def build(base):
    P="https://weav3r.dev/pricelist/4503092"; T="https://www.torn.com/trade.php#step=start&amp;userID=4503092"
    return f'''<div style="width:{px(441+40)}; margin:0 auto; padding:{px(20)}; box-sizing:border-box; background:#e8c995 url('{base}paper.jpg') no-repeat center / cover; text-align:center; line-height:0;">
<div style="background:url('{base}frame-header.svg') no-repeat 0 0 / 100% 100%; height:{px(97)}; padding-top:{px(26)}; box-sizing:border-box;">
{img(base,"title",203,26,"Meer's Market")}<br>
<div style="height:{px(9)};"></div>
{img(base,"fair-prices",61,10,"Fair Prices")}
</div>
<div style="height:{px(8)};"></div>
<div style="background:url('{base}frame-body.svg') no-repeat 0 0 / 100% 100%; height:{px(219)}; padding-top:{px(28)}; box-sizing:border-box;">
{img(base,"favourite",250,11,"Favourite my bazaar for getting always the best deals")}<br>
<div style="height:{px(14)};"></div>
{img(base,"items",40,72,"Xanax, Plushies, FHC, EDVD, $1 Deals")}<br>
<div style="height:{px(16)};"></div>
<span style="white-space:nowrap;">{img(base,"sell-line",157,11,"Got something to sell? Check my","vertical-align:top;")}<a href="{P}" target="_blank" style="text-decoration:none;">{img(base,"pricelist",51,7,"PRICELIST",f"vertical-align:top; margin:{px(1.1)} {px(3)} 0;")}</a>{img(base,"open-trade",83,11,"and open a trade!","vertical-align:top;")}</span><br>
<div style="height:{px(10)};"></div>
<a href="{T}" target="_blank">{img(base,"trade-button",84,31,"TRADE")}</a>
</div>
</div>'''
open('preview.html','w').write('<body style="background:#f5f5f5;padding:20px">'+build('parts/')+'</body>')
base=sys.argv[1] if len(sys.argv)>1 else 'parts/'
open('bazaar-description.html','w').write(build(base)+'\n')
