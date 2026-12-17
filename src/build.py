# Joins src/NN_*.html into ../index.html and escapes the text inside every <pre> block.
# A part may contain <!--SHEETS-->; it is replaced by the file with the same name + "_sheets".
import re, glob, os, html
here = os.path.dirname(os.path.abspath(__file__))
parts = sorted(p for p in glob.glob(os.path.join(here, '[0-9][0-9]_*.html')) if not p.endswith('_sheets.html'))
doc = ''
for p in parts:
    t = open(p, encoding='utf-8').read()
    extra = p[:-5] + '_sheets.html'
    if '<!--SHEETS-->' in t:
        t = t.replace('<!--SHEETS-->', open(extra, encoding='utf-8').read() if os.path.exists(extra) else '')
    doc += t
def esc(m):
    return m.group(1) + html.escape(m.group(2).strip('\n'), quote=False) + m.group(3)
doc = re.sub(r'(<pre[^>]*>)(.*?)(</pre>)', esc, doc, flags=re.S)
open(os.path.join(here, '..', 'index.html'), 'w', encoding='utf-8').write(doc)
print(len(parts), 'parts,', len(doc)//1024, 'KB')
