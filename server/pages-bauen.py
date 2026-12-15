# Baut den Entwurf für GitHub Pages (Unterpfad /ihreitrn-entwurf, ohne Suchmaschinen).
# Aufruf: python -I server/pages-bauen.py <Zielordner>
import os, re, shutil, subprocess, sys
P = '/ihreitrn-entwurf'
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Z = sys.argv[1]
os.makedirs(Z, exist_ok=True)
for f in subprocess.check_output(['git', '-C', R, 'ls-files'], text=True, encoding='utf-8').split('\n'):
    if not f or f.startswith('server/') or f.endswith('-original.html') or f.endswith('.md') or f.startswith('.'): continue
    d = os.path.join(Z, f); os.makedirs(os.path.dirname(d), exist_ok=True)
    if f.endswith('.html'):
        t = open(os.path.join(R, f), encoding='utf-8').read()
        t = re.sub(r'((?:href|src|poster)=")/(?!/)', r'\1' + P + '/', t)
        t = re.sub(r'(srcset=")/', r'\1' + P + '/', t)
        t = re.sub(r'(\d+w,\s*)/', r'\1' + P + '/', t)
        t = t.replace('url(/', 'url(' + P + '/')
        t = t.replace('<head>', '<head>\n<meta name="robots" content="noindex,nofollow">', 1)
        open(d, 'w', encoding='utf-8').write(t)
    else:
        shutil.copy(os.path.join(R, f), d)
open(os.path.join(Z, 'robots.txt'), 'w').write('User-agent: *\nDisallow: /\n')
open(os.path.join(Z, '.nojekyll'), 'w').write('')
