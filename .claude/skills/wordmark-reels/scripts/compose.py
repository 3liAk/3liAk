from glyphs import shape
import os
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','cairo-arabic-800-normal.woff2')
def word_svg(word, drop=(), extra='', pad=150, ymin=-350, ymax=1000, fill='#111', bg='#fff', px=None):
    g,W,u=shape(word,F)
    ds=[]
    for i,gl in enumerate(g):
        parts=[c['d'] for j,c in enumerate(gl['contours']) if (i,j) not in drop]
        if parts: ds.append(f'<path transform="translate({gl["x"]},0)" d="{" ".join(parts)}"/>')
    vw=W+2*pad; vh=ymax-ymin
    w = px or 600
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-pad} {-ymax} {vw} {vh}" width="{w}" height="{round(w*vh/vw)}">'
            f'<rect x="{-pad}" y="{-ymax}" width="{vw}" height="{vh}" fill="{bg}"/>'
            f'<g transform="scale(1,-1)" fill="{fill}">{"".join(ds)}{extra}</g></svg>')
if __name__=='__main__':
    import sys
    print('<div>'+''.join(word_svg(w) for w in sys.argv[1:])+'</div>')
