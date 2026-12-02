import json, base64, sys
import os
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE,'..','scripts'))
import glyphs
# folder holding unpacked fontsource packages: npm pack @fontsource/poppins @fontsource/cairo, then untar
FD=os.environ.get('FONT_DIR', os.path.join(HERE,'fonts'))+'/'
P=FD+'poppins/package/files/poppins-latin-800-normal.woff2'
C=FD+'fontsource-cairo-5.3.0/package/files/cairo-arabic-800-normal.woff2'
words={'fire':('fire',P),'nar':('نار',C),'coffee':('coffee',P),'qahwa':('قهوة',C),'long':('long',P),'tawil':('طـويل',C)}
out={}
for k,(w,f) in words.items():
    g,W,u=glyphs.shape(w,f)
    out[k]={'width':W,'glyphs':[{'char':x['char'],'x':x['x'],'adv':x['adv'],'contours':[{'d':c['d'],'bbox':c['bbox']} for c in x['contours']]} for x in g]}
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()
fonts={'pop':b64(FD+'poppins/package/files/poppins-latin-700-normal.woff2'),'cai':b64(FD+'fontsource-cairo-5.3.0/package/files/cairo-arabic-700-normal.woff2')}
open('data.js','w').write('const WORDS='+json.dumps(out)+';\nconst FONTS='+json.dumps(fonts)+';\n')
