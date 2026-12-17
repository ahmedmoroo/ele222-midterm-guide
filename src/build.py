# Joins src/*.html into ../index.html and escapes the text inside every <pre> block.
import re, glob, os, html
here = os.path.dirname(os.path.abspath(__file__))
parts = sorted(glob.glob(os.path.join(here, '[0-9][0-9]_*.html')))
doc = ''.join(open(p, encoding='utf-8').read() for p in parts)
def esc(m):
    return m.group(1) + html.escape(m.group(2).strip('\n'), quote=False) + m.group(3)
doc = re.sub(r'(<pre[^>]*>)(.*?)(</pre>)', esc, doc, flags=re.S)
open(os.path.join(here, '..', 'index.html'), 'w', encoding='utf-8').write(doc)
print(len(parts), 'parts,', len(doc)//1024, 'KB')
