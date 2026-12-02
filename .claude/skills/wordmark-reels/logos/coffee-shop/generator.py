import math, glyphs
P='../fonts/poppins/package/files/poppins-latin-800-normal.woff2'
P6='../fonts/poppins/package/files/poppins-latin-600-normal.woff2'
C='../fonts/fontsource-cairo-5.3.0/package/files/cairo-arabic-800-normal.woff2'
INK='#3B2416'; CREAM='#F4ECDF'; BEAN='#9A5B2E'

def bean(cx,cy,rx,ry,rot=-25,col=None,slit_col=None):
    col=col or BEAN; slit_col=slit_col or CREAM
    r=math.radians(rot); c,s=math.cos(r),math.sin(r)
    T=lambda x,y:f'{cx+x*c-y*s:.1f} {cy+x*s+y*c:.1f}'
    k=.5523
    o=f'M{T(0,ry)} C{T(rx*k,ry)} {T(rx,ry*k)} {T(rx,0)} C{T(rx,-ry*k)} {T(rx*k,-ry)} {T(0,-ry)} C{T(-rx*k,-ry)} {T(-rx,-ry*k)} {T(-rx,0)} C{T(-rx,ry*k)} {T(-rx*k,ry)} {T(0,ry)} Z'
    sl=f'M{T(0,ry*.8)} C{T(-rx*.6,ry*.25)} {T(rx*.6,-ry*.25)} {T(0,-ry*.8)}'
    return f'<path d="{o}" fill="{col}"/><path d="{sl}" fill="none" stroke="{slit_col}" stroke-width="{max(rx,ry)*.17:.1f}" stroke-linecap="round"/>'

class Word:
    def __init__(s,word,font,drop=(),extra=None):
        s.g,s.W,_=glyphs.shape(word,font); s.drop=set(drop); s.extra=extra or (lambda **k:'')
        xs=[];ys=[]
        for gl in s.g:
            for c in gl['contours']:
                if c['bbox']: xs+= [gl['x']+c['bbox'][0],gl['x']+c['bbox'][2]]; ys+=[c['bbox'][1],c['bbox'][3]]
        s.x0,s.x1,s.y0,s.y1=min(xs),max(xs),min(ys),max(ys)
    def svg(s,cx,base,scale,ink=INK,bean_col=None,slit_col=None):
        ds=[]
        for i,gl in enumerate(s.g):
            parts=[c['d'] for j,c in enumerate(gl['contours']) if (i,j) not in s.drop]
            if parts: ds.append(f'<path transform="translate({gl["x"]},0)" d="{" ".join(parts)}"/>')
        ox=cx-(s.x0+s.x1)/2*scale
        return f'<g transform="translate({ox:.1f},{base}) scale({scale},{-scale})" fill="{ink}">{"".join(ds)}{s.extra(bean_col=bean_col,slit_col=slit_col)}</g>'

def B(*a,**k): return lambda bean_col=None,slit_col=None: ''.join(bean(*x,col=bean_col,slit_col=slit_col) for x in a)

# --- concepts ---
concepts={
 'finjan':dict(title='فنجان / finjan',
   ar=Word('فنجان',C,drop={(0,1)},extra=B((343,613,74,98))),
   en=Word('finjan',P,drop={(1,0),(3,0)},extra=B((373+154,714,92,118),(1367+153,714,92,118))),
   icon=Word('ن',C,drop={(0,1)},extra=B((343,613,74,98))),
   note='The final ن is a cup and its dot is a bean. In English, the dots of i and j are beans.'),
 'nuqta':dict(title='نقطة / nuqta.',
   ar=Word('نقطة',C,drop={(3,2)},extra=B((2128+181,657,74,98))),
   en=Word('nuqta.',P,drop={(5,0)},extra=B((3153+150,120,105,140,-25))),
   icon=None,
   note='"The dot": the brand dot is a bean. The ن dot in Arabic, the full stop in English. The bean on its own is the icon.'),
 'bunn':dict(title='بُنّ / bunn',
   ar=Word('بُنّ',C,drop={(1,3),(3,2)},extra=B((343,613,74,98),(748+181,-163,74,98))),
   en=Word('bunn',P),
   icon=None,
   note='The word for "coffee bean" contains exactly two dots, and both are beans.'),
}
def board(key):
    c=concepts[key]; W,H=1600,1000
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="#fff"/>']
    # main lockup on cream
    out.append(f'<rect x="40" y="40" width="980" height="600" rx="18" fill="{CREAM}"/>')
    ar,en=c['ar'],c['en']
    sa=560/(ar.x1-ar.x0); sa=min(sa,.36)
    se=min(.20, (ar.x1-ar.x0)*sa*.85/(en.x1-en.x0))
    out.append(ar.svg(530,330,sa))
    out.append(en.svg(530,330+ (-ar.y0)*sa + 150,se))
    out.append(f'<text x="530" y="{330+(-ar.y0)*sa+150+70}" text-anchor="middle" font-family="Pop" font-size="22" letter-spacing="8" font-weight="600" fill="{INK}" opacity=".7">COFFEE · DUBAI</text>')
    # dark version
    out.append(f'<rect x="1060" y="40" width="500" height="290" rx="18" fill="{INK}"/>')
    s2=sa*.42; s2e=se*.42
    out.append(ar.svg(1310,180,s2,ink=CREAM,bean_col='#D9A066',slit_col=INK))
    out.append(en.svg(1310,180+(-ar.y0)*s2+70,s2e,ink=CREAM,bean_col='#D9A066',slit_col=INK))
    # icon / stamp
    out.append(f'<rect x="1060" y="350" width="500" height="290" rx="18" fill="{CREAM}"/>')
    out.append(f'<circle cx="1310" cy="495" r="115" fill="{INK}"/>')
    if c['icon']:
        ic=c['icon']; si=150/(ic.y1-ic.y0); out.append(ic.svg(1310,495+(ic.y1+ic.y0)/2*si,si,ink=CREAM,bean_col='#D9A066',slit_col=INK))
    else:
        out.append(bean(1310,495,52,70,-25,col='#D9A066',slit_col=INK))
    # small sizes
    out.append(f'<text x="40" y="690" font-family="Pop" font-size="22" font-weight="600" fill="#777">Small-size check</text>')
    x=40
    for sc in (.35,.22,.13):
        out.append(f'<g transform="translate({x+ (ar.x1-ar.x0)*sa*sc/2 - 530*sc+0},{800-330*sc}) scale({sc})">{ar.svg(530,330,sa)}{en.svg(530,330+(-ar.y0)*sa+150,se)}</g>')
        x+= (ar.x1-ar.x0)*sa*sc+80
    out.append(f'<text x="40" y="960" font-family="Pop" font-size="24" font-weight="600" fill="{INK}">{c["note"]}</text>')
    out.append('</svg>')
    return ''.join(out)
if __name__=='__main__':
    import base64
    f=lambda p: base64.b64encode(open(p,'rb').read()).decode()
    style=f'<style>@font-face{{font-family:Pop;src:url(data:font/woff2;base64,{f(P6)});font-weight:600}}</style>'
    for k in concepts:
        open(f'{k}.html','w').write(f'<html><head>{style}</head><body style="margin:0">{board(k)}</body></html>')

def export_finjan():
    import os; os.makedirs('out',exist_ok=True)
    c=concepts['finjan']; ar,en=c['ar'],c['en']
    sa=min(.36,560/(ar.x1-ar.x0)); se=min(.20,(ar.x1-ar.x0)*sa*.85/(en.x1-en.x0))
    def lock(bg,ink,bc,sc):
        H=520
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {H}" width="900" height="{H}">'+(f'<rect width="900" height="{H}" fill="{bg}"/>' if bg else '')+
                ar.svg(450,250,sa,ink=ink,bean_col=bc,slit_col=sc)+en.svg(450,250+(-ar.y0)*sa+150,se,ink=ink,bean_col=bc,slit_col=sc)+'</svg>')
    open('out/finjan-logo.svg','w').write(lock(None,INK,BEAN,CREAM))
    open('out/finjan-logo-cream.svg','w').write(lock(CREAM,INK,BEAN,CREAM))
    open('out/finjan-logo-dark.svg','w').write(lock(INK,CREAM,'#D9A066',INK))
    ic=c['icon']; si=300/(ic.y1-ic.y0)
    open('out/finjan-icon.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600" width="600" height="600"><circle cx="300" cy="300" r="290" fill="{INK}"/>'+ic.svg(300,300+(ic.y1+ic.y0)/2*si,si,ink=CREAM,bean_col='#D9A066',slit_col=INK)+'</svg>')
export_finjan()
