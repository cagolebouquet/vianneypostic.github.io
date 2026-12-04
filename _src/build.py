#!/usr/bin/env python3
"""Build static pages from _src into the site root.

Usage: python3 _src/build.py [output_dir]
Each file in _src/pages/*.html has a front matter (title, description, path, ...)
and @@css / @@main / @@js sections. Output pages are self-contained
(CSS and JS inlined) so each one still renders when opened alone.
"""
import os, re, sys, glob, datetime
SRC = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(SRC)
SITE = 'https://vianneypostic.com/'
rd = lambda n: open(os.path.join(SRC, n), encoding='utf-8').read()
head, header, footer = rd('head.html'), rd('header.html'), rd('footer.html')
shared_css, shared_js = rd('shared.css'), rd('shared.js')

# Pages not ready yet: not built, not in the sitemap, and removed from the menu and from links.
# To publish one, delete its name from this set and rebuild.
HIDDEN = {'about'}
HIDDEN -= set(filter(None, os.environ.get('SHOW', '').split(',')))  # preview a hidden page: SHOW=art python3 _src/build.py <dir>
for stale in HIDDEN:
    f = os.path.join(OUT, stale + '.html')
    if os.path.isfile(f): os.remove(f)

def strip_hidden(html):
    if 'fashion' in HIDDEN and 'art' not in HIDDEN:  # Play would hold a single link: show Art directly
        html = re.sub(r'<!--@play-->.*?<!--@/play-->', '<a href="{{base}}art.html"{{cur_art}}>Art</a>', html, flags=re.S)
    for blk, gone in (('play', {'art', 'fashion'} <= HIDDEN), ('about', 'about' in HIDDEN)):
        pat = r'<!--@%s-->(.*?)<!--@/%s-->' % (blk, blk)
        html = re.sub(pat, '' if gone else r'\1', html, flags=re.S)
    # the download button only appears once the PDF is in the site folder
    ok = os.path.isfile(os.path.join(os.path.dirname(SRC), 'vianney-postic-resume.pdf'))
    html = re.sub(r'<!--@resume-->(.*?)<!--@/resume-->', r'\1' if ok else '', html, flags=re.S)
    for n in HIDDEN:  # plain text instead of a link to a page that is not published
        html = re.sub(r'<a href="%s\.html"[^>]*>(.*?)</a>' % n, r'\1', html, flags=re.S)
    return html

def clean(html):  # internal links without .html (GitHub Pages serves /art for art.html); the preview build keeps them for local files
    html = re.sub(r'href="(/?)index\.html(#[^"]*)?"', lambda m: 'href="%s%s"' % (m.group(1) or './', m.group(2) or ''), html)
    return re.sub(r'href="(/?[\w-]+)\.html(#[^"]*)?"', lambda m: 'href="%s%s"' % (m.group(1), m.group(2) or ''), html)

def ext_links(html):  # external links open in a new tab
    def f(m):
        a = m.group(0)
        if 'target=' in a or re.search(r'href="https?://(www\.)?vianneypostic\.com', a): return a
        return a[:-1] + ' target="_blank" rel="noopener noreferrer">'
    return re.sub(r'<a\b[^>]*\bhref="https?://[^"]+"[^>]*>', f, html)

def parse(path):
    t = open(path, encoding='utf-8').read()
    fm, rest = re.match(r'---\n(.*?)\n---\n(.*)', t, re.S).groups()
    meta = dict(l.split(': ', 1) for l in fm.split('\n') if ': ' in l)
    parts = dict(re.findall(r'@@(\w+)\n(.*?)(?=\n@@\w+\n|\Z)', rest, re.S))
    return meta, parts

def fill(tpl, vals):
    for k, v in vals.items():
        tpl = tpl.replace('{{%s}}' % k, v)
    return tpl


def encrypt_page(html, name):
    """Embed the page's images, then encrypt the whole page with StatiCrypt (AES-256, decrypted in the browser)."""
    import base64, mimetypes, subprocess, tempfile, shutil
    def emb(m):
        f = os.path.join(SRC, 'private', m.group(1))
        if not os.path.isfile(f): return m.group(0)
        return 'src="data:%s;base64,%s"' % (mimetypes.guess_type(f)[0], base64.b64encode(open(f, 'rb').read()).decode())
    html = re.sub(r'src="(work/[^"]+)"', emb, html)
    tmp = tempfile.mkdtemp()
    src = os.path.join(tmp, name); open(src, 'w', encoding='utf-8').write(html)
    cmd = ['npx', '--prefix', os.environ.get('STATICRYPT_DIR', '/home/claude/sc'), 'staticrypt', src, '-p', os.environ['PAGE_PASSWORD'],
           '-d', os.path.join(tmp, 'out'), '-c', '_src/staticrypt.json', '--short', '--remember', '30',
           '--template-title', 'Case study, password protected',
           '--template-instructions', 'This case study contains details shared with care. Enter the password I sent you to read it, or write to hello@vianneypostic.com.',
           '--template-button', 'Open', '--template-placeholder', 'Password', '--template-remember', 'Remember me on this device',
           '--template-color-primary', '#2d5a4d', '--template-color-secondary', '#f7f4ee']
    subprocess.run(cmd, check=True, capture_output=True, cwd=os.path.dirname(SRC))
    out = open(os.path.join(tmp, 'out', name), encoding='utf-8').read()
    shutil.rmtree(tmp)
    out = out.replace('<head>', '<head>\n<meta name="robots" content="noindex, nofollow">', 1)
    return out

pages = []
PW = os.environ.get('PAGE_PASSWORD')  # password of the pages marked encrypt: yes (sources live in _src/private, never committed in clear)
for p in sorted(glob.glob(os.path.join(SRC, 'pages', '*.html')) + glob.glob(os.path.join(SRC, 'private', 'pages', '*.html'))):
    meta, parts = parse(p)
    name = os.path.basename(p)
    if name[:-5] in HIDDEN: continue
    if meta.get('encrypt') == 'yes' and not PW:
        print('skipped (set PAGE_PASSWORD):', name); continue
    base = meta.get('base', '')
    url = SITE + ('' if name == 'index.html' else name[:-5]) if meta.get('canonical', 'yes') == 'yes' else ''
    cur = lambda n: ' aria-current="page"' if name == n + '.html' else ''
    vals = dict(
        title=meta['title'], description=meta['description'], url=url, base=base,
        robots='<meta name="robots" content="noindex">\n' if meta.get('noindex') == 'yes' else '',
        work=('#work' if name == 'index.html' else base + 'index.html#work'),
        cur_art=cur('art'), cur_fashion=cur('fashion'), cur_about=cur('about'))
    html = '<!doctype html>\n<html lang="en">\n<head>\n%s\n<style>\n%s\n%s\n</style>\n</head>\n<body>\n%s\n%s\n%s\n%s\n<script>\n%s\n</script>\n</body>\n</html>\n' % (
        head, shared_css, parts.get('css', ''), header, parts.get('main', ''), footer, parts.get('js', ''), shared_js)
    sk = os.environ.get('STICKY') or ('scroll' if meta.get('sticky') == 'yes' else '')  # contact bar: pages with sticky: yes
    if sk: html = html.replace('<html lang="en">', '<html lang="en" data-sk="%s">' % sk, 1)
    html = strip_hidden(html)
    html = fill(html, vals)
    html = html.replace('<main>', '<main id="main">', 1)
    if os.environ.get('INLINE_IMAGES'):  # preview build: embed local images so a single file renders alone
        import base64, mimetypes
        def emb(m):
            f = os.path.join(os.path.dirname(SRC), m.group(1))
            if not os.path.isfile(f): return m.group(0)
            raw = open(f, 'rb').read()
            if m.group(1).startswith('artwork/'):  # keep the preview light: smaller, lossier copy
                from PIL import Image; import io
                im = Image.open(f); im.thumbnail((420, 640)); buf = io.BytesIO(); im.save(buf, 'WEBP', quality=62); raw = buf.getvalue()
            return 'src="data:%s;base64,%s"' % (mimetypes.guess_type(f)[0], base64.b64encode(raw).decode())
        html = re.sub(r'src="((?:work|artwork)/[^"]+)"', emb, html)
        def emb_href(m):  # lightbox links: embed the small version so the preview works alone
            f = os.path.join(os.path.dirname(SRC), m.group(1).replace('.webp', '-s.webp'))
            if not os.path.isfile(f): return m.group(0)
            from PIL import Image; import io
            im = Image.open(f); im.thumbnail((420, 640)); buf = io.BytesIO(); im.save(buf, 'WEBP', quality=62)
            return 'href="data:image/webp;base64,%s"' % base64.b64encode(buf.getvalue()).decode()
        html = re.sub(r'href="(artwork/\d+\.webp)"', emb_href, html)
    html = ext_links(html)
    if not os.environ.get('INLINE_IMAGES'): html = clean(html)
    if meta.get('canonical') == 'no':
        html = re.sub(r'<link rel="canonical" href="">\n?', '', html)
        html = re.sub(r'<meta property="og:url" content="">\n?', '', html)
    if meta.get('encrypt') == 'yes':
        html = encrypt_page(html, name)
    open(os.path.join(OUT, name), 'w', encoding='utf-8').write(html)
    if meta.get('sitemap', 'yes') == 'yes':
        pages.append(url)
    print('built', name, len(html))

# robots.txt and sitemap.xml
open(os.path.join(OUT, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\nSitemap: %ssitemap.xml\n' % SITE)
today = datetime.date.today().isoformat()
open(os.path.join(OUT, 'sitemap.xml'), 'w').write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join('  <url><loc>%s</loc><lastmod>%s</lastmod></url>\n' % (u, today) for u in pages) + '</urlset>\n')
