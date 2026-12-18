import json,base64,re,shutil,html
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
R=Path(__file__).resolve().parent.parent; V=R/'v1'; O=R/'originals'
shutil.rmtree(V,ignore_errors=True)
F=TTFont(R/'tools/font.ttf'); GS=F.getGlyphSet(); CM=F.getBestCmap(); UPM=F['head'].unitsPerEm
def width(s,size): return sum(GS[CM.get(ord(c),'.notdef')].width for c in s)*size/UPM
def text(s,x,y,size,fill):
    out='';k=size/UPM
    for c in s:
        g=GS[CM.get(ord(c),'.notdef')];p=SVGPathPen(GS);g.draw(p)
        out+=f'<path transform="translate({x:.2f} {y}) scale({k:.5f} {-k:.5f})" d="{p.getCommands()}"/>';x+=g.width*k
    return f'<g fill="{fill}">{out}</g>'
META=json.loads((O/'metadata.json').read_text(encoding='utf-8-sig'))
META=[m for m in META if (O/'svg'/m['Source']).exists()]
REPO='https://github.com/rukamori/ArchiveTuneIconPack'; APP='https://github.com/koiverse'
TH={'light':('#00b8d9','#e3e9ec','#00343f','#161d1f','#f5fafd'),'dark':('#48d7f9','#303638','#003641','#dee3e6','#0e1416')}
CSS='<style>.a{transform-box:fill-box;transform-origin:center;animation:beat 2.4s ease-in-out infinite}@keyframes beat{0%,100%{transform:scale(1)}12%{transform:scale(1.08)}24%{transform:scale(1)}}@media(prefers-reduced-motion:reduce){*{animation:none!important}}</style>'
MAN=[]
def put(kind,id,theme,anim,w,h,body,alt,link=REPO,name=None):
    rel=f'{kind}/{name or id}'+(f'-{theme}' if theme else '')+('-animated' if anim else '')+'.svg'
    p=V/rel;p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(alt)}"><title>{html.escape(alt)}</title>{CSS if anim else ""}{body}</svg>')
    MAN.append(dict(kind=kind.split('/')[-1],id=id,theme=theme,animated=anim,file='v1/'+rel,width=w,height=h,alt=alt,link=link))
def mark(x,y,r,c,anim): return f'<g class="{"a" if anim else ""}"><circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/><path fill="#fff" d="M{x-r*.3} {y-r*.45}L{x+r*.5} {y}L{x-r*.3} {y+r*.45}Z"/></g>'
n=len(META); authors=len({m['Author'].lower() for m in META})
SPLIT={'icons':('Icons',str(n)),'authors':('Authors',str(authors)),'license':('License','CC BY-SA 4.0'),'format':('Format','SVG'),'android':('App','ArchiveTune'),'signed':('Designed by','am-abdulmueed'),'website':('Source','GitHub')}
PILL={'get-github':('Get it on GitHub',REPO),'get-icons':('Get the icon pack',REPO),'submit-icon':('Submit your icon',REPO),'view-source':('View source',REPO),'get-app':('Get ArchiveTune',APP)}
TILE={'archivetune':('ArchiveTune',APP),'icons':('Icon Pack',REPO),'submit':('Submit',REPO),'source':('Source',REPO)}
for th,(c,dim,onc,fg,bg) in TH.items():
  for an in (False,True):
    for i,(l,v) in SPLIT.items():
        a=round(width(l,13)+40);b=round(width(v,13)+28)
        put('badges/split',i,th,an,a+b+3,32,f'<rect width="{a}" height="32" rx="10" fill="{c}"/><rect x="{a+3}" width="{b}" height="32" rx="10" fill="{dim}"/>'+mark(16,16,7,onc,an)+text(l,29,20.5,13,onc)+text(v,a+17,20.5,13,fg),f'{l}: {v}')
    for i,(l,u) in PILL.items():
        w=round(width(l,19)+90)
        put('badges/pill',i,th,an,w,60,f'<rect width="{w}" height="60" rx="30" fill="{c}"/>'+mark(32,30,15,onc,an)+text(l,60,37,19,onc),l,u)
    for i,(l,u) in TILE.items():
        put('badges/tile',i,th,an,152,152,f'<rect width="152" height="152" rx="36" fill="{dim}"/>'+mark(76,62,32,'#00687b',an)+text(l,76-width(l,16)/2,124,16,fg),l,u,name='tile-'+i)
    for social,h in ((False,420),(True,640)):
        y=h//2; tag=f'{n} community icons for ArchiveTune'
        put('banners','archivetune-social' if social else 'archivetune',th,an,1280,h,f'<rect width="1280" height="{h}" fill="{bg}"/>'+mark(1040,y,130,'#00b8d9',an)+text('ArchiveTune',80,y-30,92,fg)+text('Icon Pack',80,y+70,92,c)+text(tag,82,y+125,28,fg)+text('Designed by am-abdulmueed',82,h-36,20,fg),'ArchiveTune Icon Pack. '+tag)
(V/'icons').mkdir(parents=True)
DATA=[]
for m in META:
    src=(O/'svg'/m['Source']).read_bytes(); i=re.sub(r'_\d+$','',Path(m['Source']).stem)
    b=base64.b64encode(src).decode(); uri='data:image/svg+xml;base64,'+b
    (V/f'icons/{i}.svg').write_bytes(src)
    alt=f"ArchiveTune icon: {m['Name']} by {m['Author']}"
    put('icons',i,None,False,512,512,'',alt); MAN.pop(); (V/f'icons/{i}.svg').write_bytes(src)
    put('icons',i,None,True,512,512,f'<image class="a" width="512" height="512" href="{uri}"/>',alt)
    MAN.append(dict(kind='icons',id=i,theme=None,animated=False,file=f'v1/icons/{i}.svg',width=512,height=512,alt=alt,link=REPO))
    DATA.append(dict(n=m['Name'],a=m['Author'],u=m.get('GitHubAuthorUrl',''),f=m['Source'],d=b))
(V/'manifest.json').write_text(json.dumps(MAN,indent=1))
# raster: 512px icons, social banners, contact sheet
from playwright.sync_api import sync_playwright
def uri(p): return 'data:image/svg+xml;base64,'+base64.b64encode(p.read_bytes()).decode()
with sync_playwright() as pw:
    br=pw.chromium.launch(); pg=br.new_page()
    def shot(body,w,h,out):
        pg.set_viewport_size({'width':w,'height':h}); pg.set_content('<body style="margin:0;display:flex;flex-wrap:wrap">'+body)
        pg.evaluate('Promise.all([...document.images].map(i=>i.decode().catch(()=>0)))'); pg.screenshot(path=str(out),omit_background=True)
    icons=sorted(p for p in (V/'icons').glob('*.svg') if not p.stem.endswith('-animated'))
    for p in icons: shot(f'<img src="{uri(p)}" width="512" height="512">',512,512,V/f'icons/{p.stem}-512.png')
    for p in (V/'banners').glob('*social*.svg'):
        if 'animated' not in p.stem: shot(f'<img src="{uri(p)}">',1280,640,p.with_suffix('.png'))
    shot(''.join(f'<img src="{uri(p)}" width="192" height="192" style="margin:4px">' for p in icons),1200,200*((len(icons)+5)//6),R/'ArchiveTune-icons-sheet.png')
    br.close()
assets=''.join(f'<h2>{t}</h2><p>'+''.join(f'<img loading="lazy" src="{x["file"]}" alt="{html.escape(x["alt"])}" style="max-width:100%;height:auto;margin:4px">' for x in MAN if x['kind']==k and x['theme']=='dark' and x['animated'])+'</p>' for k,t in (('pill','Buttons'),('split','Chips'),('tile','Tiles'),('banners','Banners')))
page=(R/'tools/template.html').read_text().replace('__DATA__',json.dumps(DATA).replace('<','\\u003c')).replace('__ASSETS__',assets)
(R/'index.html').write_text(page)
print(n,'icons',len(MAN),'assets')
