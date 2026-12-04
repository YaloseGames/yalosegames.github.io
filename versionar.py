"""Pon una versión a style.css y rediseno.css en todas las páginas para que el navegador no use uno viejo.
Ejecútalo después de cambiar el CSS:  python versionar.py  → luego Push origin."""
import glob, hashlib, os, re

os.chdir(os.path.dirname(os.path.abspath(__file__)))
for css in ('style.css', 'rediseno.css'):
    v = hashlib.md5(open(css, 'rb').read()).hexdigest()[:8]
    nombre = re.escape(css)
    for page in glob.glob('*.html') + glob.glob('en/*.html') + glob.glob('_layouts/*.html'):
        html = open(page, encoding='utf8').read()
        new = re.sub(r'href="((?:/|\.\./)?)' + nombre + r'(?:\?v=[0-9a-f]+)?"', lambda m: f'href="{m.group(1)}{css}?v={v}"', html)
        if new != html:
            open(page, 'w', encoding='utf8').write(new)
    print(css + '?v=' + v)
