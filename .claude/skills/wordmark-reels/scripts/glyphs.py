import sys, json
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.boundsPen import BoundsPen
import uharfbuzz as hb, io

def load(path):
    f = TTFont(path); buf = io.BytesIO(); f.flavor=None; f.save(buf); data = buf.getvalue()
    return TTFont(io.BytesIO(data)), data

def shape(word, path):
    tt, data = load(path)
    face = hb.Face(data); font = hb.Font(face)
    b = hb.Buffer(); b.add_str(word); b.guess_segment_properties()
    hb.shape(font, b)
    gs = tt.getGlyphSet(); order = tt.getGlyphOrder()
    upm = tt['head'].unitsPerEm
    # RTL: harfbuzz returns visual order left->right
    x = 0; out = []
    for info, pos in zip(b.glyph_infos, b.glyph_positions):
        name = order[info.codepoint]
        rec = DecomposingRecordingPen(gs); gs[name].draw(rec)
        # split contours
        contours=[]; cur=[]
        for op,args in rec.value:
            cur.append((op,args))
            if op in ('closePath','endPath'):
                contours.append(cur); cur=[]
        cs=[]
        for c in contours:
            p = SVGPathPen(gs); bp = BoundsPen(gs)
            for op,args in c:
                getattr(p,op)(*args); getattr(bp,op)(*args)
            cs.append({'d':p.getCommands(),'bbox':bp.bounds})
        out.append({'name':name,'cluster':info.cluster,'char':word[info.cluster],'x':x+pos.x_offset,'y':pos.y_offset,'adv':pos.x_advance,'contours':cs})
        x += pos.x_advance
    return out, x, upm

if __name__=='__main__':
    word, path = sys.argv[1], sys.argv[2]
    g, w, upm = shape(word, path)
    print(json.dumps({'glyphs':g,'width':w,'upm':upm}))
