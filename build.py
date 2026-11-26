from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import cairosvg
def text_path(font, s, size, x, y, track=0, anchor='middle'):
    f=TTFont(font); gs=f.getGlyphSet(); cmap=f.getBestCmap(); upm=f['head'].unitsPerEm
    sc=size/upm; adv=[]
    for ch in s: adv.append(f['hmtx'][cmap[ord(ch)]][0]*sc)
    w=sum(adv)+track*(len(s)-1)
    cx = x-w/2 if anchor=='middle' else x
    d=[]
    for ch,a in zip(s,adv):
        pen=SVGPathPen(gs); tp=TransformPen(pen,(sc,0,0,-sc,cx,y))
        gs[cmap[ord(ch)]].draw(tp); d.append(pen.getCommands()); cx+=a+track
    return ' '.join(d), w
INK='#08080a'; BONE='#ede9e0'; ACID='#c2f53c'; DIM='#7e7a70'
word,ww=text_path('Syne-ExtraBold.ttf','ZOOSTR',118,512,868,track=8)
tag,tw=text_path('IBMPlexMono-SemiBold.ttf','CREATOR HEARTH ON SPARKZ',30,512,935,track=4)
MARK=f'''
  <!-- tail plumes: three boost streaks rising off the back -->
  <g fill="none" stroke-linecap="round" stroke-width="34">
    <path d="M300 300 C 250 250, 215 190, 225 120" stroke="url(#ember)"/>
    <path d="M300 300 C 220 275, 165 230, 140 165" stroke="url(#ember)" opacity="0.85"/>
    <path d="M300 300 C 205 305, 135 290, 90 240" stroke="{ACID}"/>
  </g>
  <!-- the Z body -->
  <path d="M262 250 H690 L392 600 H770 V700 H246 L548 350 H262 Z" fill="{BONE}"/>
  <!-- comb: three flame peaks (the Hearth's fire) -->
  <path d="M612 228 C 600 180, 618 140, 640 112 C 650 150, 664 165, 676 170 C 674 130, 692 95, 722 72 C 728 118, 742 140, 756 150 C 764 128, 784 112, 806 106 C 800 150, 800 200, 790 280 L612 280 Z" fill="url(#ember)"/>
  <!-- head -->
  <circle cx="700" cy="292" r="98" fill="{BONE}"/>
  <!-- beak -->
  <path d="M786 262 L880 300 L786 336 Z" fill="{ACID}"/>
  <!-- eye -->
  <circle cx="722" cy="276" r="19" fill="{INK}"/>
  <circle cx="728" cy="270" r="6" fill="{BONE}"/>
  <!-- wattle -->
  <path d="M770 345 C 800 350, 812 390, 792 420 C 772 445, 742 420, 748 388 C 752 365, 758 352, 770 345 Z" fill="url(#ember)"/>
'''
DEFS=f'''<defs>
  <linearGradient id="ember" x1="0" y1="1" x2="0" y2="0">
    <stop offset="0" stop-color="#ef4444"/><stop offset="0.55" stop-color="#f59e0b"/><stop offset="1" stop-color="#fde68a"/>
  </linearGradient></defs>'''
def svg(bg=True, word_on=True, size=1024):
    b=f'<rect width="1024" height="1024" rx="0" fill="{INK}"/>' if bg else ''
    mk = f'<g transform="translate(30,20)">{MARK}</g>' if word_on else f'<g transform="translate(30,150)">{MARK}</g>'
    wd = f'<path d="{word}" fill="{BONE}"/><path d="{tag}" fill="{DIM}"/>' if word_on else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="{size}" height="{size}">{DEFS}{b}{mk}{wd}</svg>'
open('zoostr-logo.svg','w').write(svg())
open('zoostr-logo-transparent.svg','w').write(svg(bg=False))
open('zoostr-mark.svg','w').write(svg(word_on=False))
for n in ['zoostr-logo','zoostr-logo-transparent','zoostr-mark']:
    cairosvg.svg2png(url=n+'.svg', write_to=n+'.png', output_width=1024, output_height=1024)
print(ww,tw)
