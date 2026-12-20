#!/usr/bin/env python3
"""
JessyLife static page builder
=============================
Turns the Markdown files in content/clinic and content/blog into static HTML:

  clinic/index.html            all Clinic services
  clinic/<slug>/index.html     one page per Clinic service
  blog/index.html              Health Education library (search + categories)
  blog/<slug>/index.html       one page per article
  images/covers/<slug>.svg|jpg cover illustrations
  sitemap.xml, robots.txt

Run from the repository root:   python3 tools/build_site.py
Needs: pip install markdown pyyaml   (optional: cairosvg pillow, for .jpg share images)

Add an article: copy any file in content/blog, change the front matter and text, run the
script, commit everything. Set `draft: true` to keep a page out of the build.
To use a photo instead of the illustration, put it at images/covers/<slug>.jpg and add
`cover: images/covers/<slug>.jpg` to the front matter.
"""
import glob, html, json, math, os, re, sys
from datetime import date
import markdown, yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.dirname(__file__))
import art
from site_shared import HEAD_ICONS, THEME_BOOT, FOOTER_CSS, footer, CHAT, FOOTER_JS, WA, BOOK, PHONE_INTL, PHONE_DISP, ICON

SITE = 'https://jessylifeclinic.com/'
CLINIC_NAME = 'JessyLife Physiotherapy and Rehabilitation Clinic'
CATS = ["Pain & Joints", "Stroke & Neuro", "Surgery & Injury", "Children", "Speech & Hearing",
        "Women's Health", "Skin & Swelling", "Work & Driving", "Healthy Ageing & Safety"]
INCLUDE_DRAFTS = '--drafts' in sys.argv
AC = ' aria-current="page"'
esc = lambda s: html.escape(str(s), quote=True)


# ---------------------------------------------------------------- content loading
def load(kind):
    items = []
    for f in sorted(glob.glob(f'{ROOT}/content/{kind}/*.md')):
        m = re.match(r'---\n(.*?)\n---\n(.*)', open(f, encoding='utf-8').read(), re.S)
        fm, body = yaml.safe_load(m.group(1)), m.group(2)
        if fm.get('draft') and not INCLUDE_DRAFTS:
            continue
        fm['body'] = re.sub(r'^# .*\n', '', body.strip(), count=1)
        fm['slug'] = fm['slug'].strip('/')
        fm['kind'] = kind
        fm['words'] = len(re.sub(r'[#>*\-\[\]()]', ' ', fm['body']).split())
        fm['read'] = max(3, math.ceil(fm['words'] / 210))
        items.append(fm)
    return items

CLINICS = sorted(load('clinic'), key=lambda c: c.get('order', 99))
POSTS = load('blog')
CBY = {c['slug']: c for c in CLINICS}
PBY = {p['slug']: p for p in POSTS}


# ---------------------------------------------------------------- helpers
def rel(depth):
    return '../' * depth

def fix_links(h, p):
    """Root-relative links from the Markdown (/blog/x/, /clinic/x/) -> relative to this page."""
    return re.sub(r'href="/(blog|clinic)/', lambda m: f'href="{p}{m.group(1)}/', h)

def prefix_rel(h, p):
    """Make the shared footer/chat paths work from a sub-folder."""
    if not p:
        return h
    return re.sub(r'(href|src)="(?!https?:|#|tel:|mailto:|data:|/)([^"]+)"', lambda m: f'{m.group(1)}="{p}{m.group(2)}"', h)

def md(t):
    return markdown.markdown(t, extensions=['extra', 'sane_lists'])

def slugify(t):
    return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')[:60]

def sections(body):
    """intro + list of (heading, markdown)."""
    parts = re.split(r'\n## ', '\n' + body)
    intro = parts[0].strip()
    out = []
    for p in parts[1:]:
        h, _, rest = p.partition('\n')
        out.append((h.strip(), rest.strip()))
    return intro, out

def faq_items(t):
    items = []
    for q in re.split(r'\n?### ', '\n' + t)[1:]:
        h, _, a = q.partition('\n')
        items.append((h.strip(), a.strip()))
    return items

def link_slugs(t):
    return [s for s in re.findall(r'\]\(/blog/([^/)]+)/?\)', t)]

def first_sentences(t, n=170):
    t = re.sub(r'<[^>]+>', '', md(t))
    t = re.sub(r'\s+', ' ', t).strip()
    out = ''
    for s in re.split(r'(?<=[.!?])\s', t):
        if len(out) + len(s) > n and out:
            break
        out += (' ' if out else '') + s
    return out

def fmt_date(d):
    d = date.fromisoformat(str(d))
    return f'{d.day} {d.strftime("%B %Y")}'

def initials(n):
    n = re.sub(r'^(Dr|PT)\s+', '', n.split(',')[0])
    return ''.join(w[0] for w in n.split()[:2]).upper()


# ---------------------------------------------------------------- covers
def ensure_cover(item):
    os.makedirs(f'{ROOT}/images/covers', exist_ok=True)
    if item.get('cover'):
        item['cover_img'] = item['cover']; item['cover_jpg'] = item['cover']; return
    svg_path = f'{ROOT}/images/covers/{item["slug"]}.svg'
    jpg_path = f'{ROOT}/images/covers/{item["slug"]}.jpg'
    svg = art.cover(item['slug'], item['icon'], item['palette'], label=item.get('image_alt', item['title']))
    open(svg_path, 'w').write(svg)
    item['cover_img'] = f'images/covers/{item["slug"]}.svg'
    item['cover_jpg'] = None
    try:
        import cairosvg, io
        from PIL import Image
        png = cairosvg.svg2png(bytestring=svg.encode(), output_width=1200, output_height=630)
        Image.open(io.BytesIO(png)).convert('RGB').save(jpg_path, 'JPEG', quality=84, optimize=True, progressive=True)
    except Exception:
        pass
    if os.path.exists(jpg_path):
        item['cover_jpg'] = f'images/covers/{item["slug"]}.jpg'


# Meta Pixel (Facebook ads tracking), pixel ID supplied by the clinic on 2026-12-20.
META_PIXEL_ID = '1555613433380986'
META_PIXEL_HEAD = f"""<!-- Meta Pixel Code -->
<script>
!function(f,b,e,v,n,t,s)
{{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?
n.callMethod.apply(n,arguments):n.queue.push(arguments)}};
if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';
n.queue=[];t=b.createElement(e);t.async=!0;
t.src=v;s=b.getElementsByTagName(e)[0];
s.parentNode.insertBefore(t,s)}}(window, document,'script',
'https://connect.facebook.net/en_US/fbevents.js');
fbq('init', '{META_PIXEL_ID}');
fbq('track', 'PageView');
</script>
<!-- End Meta Pixel Code -->
"""
META_PIXEL_NOSCRIPT = f"""<noscript><img height="1" width="1" style="display:none" alt=""
src="https://www.facebook.com/tr?id={META_PIXEL_ID}&amp;ev=PageView&amp;noscript=1"></noscript>
"""

# ---------------------------------------------------------------- page shell
NAV = [('Home', 'index.html'), ('Our Services', 'S.html'), ('Clinic', 'clinic/'), ('Health Education', 'blog/'),
       ('Patient Stories', 'jessylife-patient-stories.html'), ('Contact', '#site-footer')]

def shell(*, p, title, desc, canonical, body, active='', og_img=None, og_type='website', jsonld=(), extra_head=''):
    nav = ''.join(f'<a href="{h if h.startswith("#") else p + h}"{AC if n == active else ""}>{n}</a>' for n, h in NAV)
    og = SITE + (og_img or 'assets/logo/icon-512.png')
    ld = ''.join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>\n' for j in jsonld)
    icons = prefix_rel(HEAD_ICONS, p)
    return f'''<!DOCTYPE html>
<html lang="en-GH" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical}">
<meta name="color-scheme" content="light dark">
<meta property="og:type" content="{og_type}"><meta property="og:site_name" content="JessyLife Clinic">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}"><meta property="og:image" content="{og}">
<meta name="twitter:card" content="summary_large_image">
{icons}{THEME_BOOT}<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Jost:wght@400;500;600;700;800&family=Cormorant+Garamond:ital,wght@0,600;1,500&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}assets/css/jl-pages.css">
<style>{FOOTER_CSS}</style>
{extra_head}{ld}{META_PIXEL_HEAD}</head>
<body>
{META_PIXEL_NOSCRIPT}<a class="skip" href="#main">Skip to content</a>
<div class="progress" id="progress"></div>
<header class="jl-nav">
  <a class="logo" href="{p}index.html" aria-label="JessyLife home"><img class="lg-l" src="{p}assets/logo/jessylife-logo.png" alt="JessyLife Physiotherapy and Rehabilitation Clinic" width="1051" height="273"><img class="lg-d" src="{p}assets/logo/jessylife-logo-light.png" alt="" aria-hidden="true" width="1051" height="273"></a>
  <nav class="links" id="links" aria-label="Main">{nav}</nav>
  <div class="r">
    <button class="tbtn" id="theme" type="button" aria-label="Switch between light and dark mode"><svg class="moon" viewBox="0 0 24 24"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg><svg class="sun" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button>
    <a class="btn pri" href="{BOOK}" target="_blank" rel="noopener">Book an Appointment</a>
    <button class="tbtn burger" id="burger" type="button" aria-label="Menu" aria-expanded="false"><svg viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
  </div>
</header>
<main id="main">
{body}
</main>
{prefix_rel(footer(home="index.html"), p)}
{prefix_rel(CHAT, p)}{FOOTER_JS}{PAGE_JS}
</body>
</html>
'''

PAGE_JS = '''<script>
(function(){
  var $=function(s){return document.querySelector(s)};
  $('#theme').addEventListener('click',function(){window.jlTheme&&jlTheme.toggle()});
  var b=$('#burger'),l=$('#links');b.addEventListener('click',function(){var o=l.classList.toggle('open');b.setAttribute('aria-expanded',o)});
  l.addEventListener('click',function(e){if(e.target.tagName==='A')l.classList.remove('open')});
  var pr=$('#progress'),art=document.querySelector('.prose');
  if(pr&&art){addEventListener('scroll',function(){var r=art.getBoundingClientRect(),t=r.height-innerHeight;pr.style.width=Math.min(100,Math.max(0,-r.top/(t>0?t:1)*100))+'%'},{passive:true})}
  var toc=document.querySelectorAll('.toc a');
  if(toc.length&&'IntersectionObserver' in window){var map={};toc.forEach(function(a){map[a.getAttribute('href').slice(1)]=a});
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){toc.forEach(function(a){a.classList.remove('on')});var a=map[e.target.id];a&&a.classList.add('on')}})},{rootMargin:'-20% 0px -70% 0px'});
    Object.keys(map).forEach(function(id){var h=document.getElementById(id);h&&io.observe(h)})}
  var cp=$('#copy-link');cp&&cp.addEventListener('click',function(){navigator.clipboard&&navigator.clipboard.writeText(location.href).then(function(){cp.setAttribute('aria-label','Link copied');cp.style.color='var(--teal)'})});
})();
</script>
'''


# ---------------------------------------------------------------- components
def search_text(pst):
    words = re.sub(r'<[^>]+>', ' ', md(pst['body'].split('## Frequently')[0]))
    words = ' '.join(re.sub(r'[^a-z0-9\s-]', ' ', words.lower()).split()[:220])
    return f"{pst['title']} {pst['category']} {pst['meta_description']} {words}".lower()

def post_card(pst, p, tag='h3', extra=''):
    return f'''<a class="pcard" href="{p}blog/{pst['slug']}/" data-cat="{esc(pst['category'])}" data-text="{esc(search_text(pst))}"{extra}>
  <div class="th"><img src="{p}{pst['cover_img']}" alt="" loading="lazy" width="1200" height="630"></div>
  <div class="bd"><span class="cat">{esc(pst['category'])}</span><{tag}>{esc(pst['title'])}</{tag}><p>{esc(pst['meta_description'])}</p>
  <span class="mt"><span>{pst['read']} min read</span><b>Read article &rarr;</b></span></div></a>'''

def related_for(slugs, exclude, cats=(), clinic=None, n=3):
    out = [s for s in slugs if s in PBY and s != exclude]
    if clinic:
        out += [q['slug'] for q in POSTS if clinic in q.get('related_clinics', []) and q['slug'] not in out and q['slug'] != exclude]
    out += [q['slug'] for q in POSTS if q['category'] in cats and q['slug'] not in out and q['slug'] != exclude]
    out += [q['slug'] for q in POSTS if q['slug'] not in out and q['slug'] != exclude]
    return [PBY[s] for s in out[:n]]

def related_block(posts, p, heading, cat=None, kicker='Read more'):
    q = f'?cat={esc(cat)}' if cat else ''
    return f'''<section class="related" aria-labelledby="rel-h"><div class="wrap">
  <div class="hd"><div><span class="eyebrow">{kicker}</span><h2 id="rel-h">{heading}</h2></div>
  <a class="btn ghost" href="{p}blog/{q}">{"More " + esc(cat) + " articles" if cat else "Browse all health articles"} &rarr;</a></div>
  <div class="grid">{''.join(post_card(x, p) for x in posts)}</div>
  <p style="margin:6px 0 0"><a class="btn" href="{p}blog/">See every JessyLife health article &rarr;</a></p>
</div></section>'''

def cta_band(p, title='Your journey deserves the right support.', text=None):
    text = text or 'Talk to the JessyLife team about an assessment at our Achimota clinic or ask whether home-based therapy is suitable for you. Appointments and home visits are subject to availability.'
    return f'''<section class="cta"><h2>{esc(title)}</h2><p>{text}</p>
<div class="row"><a class="btn pri" href="{BOOK}" target="_blank" rel="noopener">Book an appointment</a><a class="btn ghost" href="{WA}?text=Hello%20JessyLife%2C%20I%20would%20like%20to%20ask%20about%20an%20assessment." target="_blank" rel="noopener">Chat with Us</a></div></section>'''

def faq_html(items):
    return '<div class="faq">' + ''.join(f'<details><summary>{esc(q)}</summary><div class="ans">{md(a)}</div></details>' for q, a in items) + '</div>'

def faq_ld(items, url):
    return {"@context": "https://schema.org", "@type": "FAQPage", "url": url,
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r'<[^>]+>', '', md(a)).strip()}} for q, a in items]}

def crumbs_ld(trail):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(trail)]}

def crumbs_html(trail, p):
    out = []
    for i, (n, u) in enumerate(trail):
        out.append(f'<a href="{p}{u}">{esc(n)}</a>' if i < len(trail) - 1 else f'<span aria-current="page">{esc(n)}</span>')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + '<span aria-hidden="true">/</span>'.join(out) + '</nav>'

ORG = {"@type": "MedicalClinic", "name": CLINIC_NAME, "url": SITE, "telephone": PHONE_INTL, "logo": SITE + "assets/logo/jessylife-logo.png",
       "address": {"@type": "PostalAddress", "streetAddress": "10 Bus Avenue", "addressLocality": "Achimota, Accra", "addressCountry": "GH"},
       "sameAs": ["https://www.facebook.com/738827165976476", "https://www.instagram.com/jessylife_clinic/", "https://www.tiktok.com/@jessylife_clinic"]}

def write(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(s)


# ---------------------------------------------------------------- article page
def build_post(pst):
    p = rel(2); url = f'{SITE}blog/{pst["slug"]}/'
    intro, secs = sections(pst['body'])
    callout = ''
    m = re.match(r'(>.*?)(\n\n|$)', intro, re.S)
    if m:
        callout = f'<div class="callout">{md(re.sub(r"^> ?", "", m.group(1), flags=re.M))}</div>'
        intro = intro[m.end():].strip()
    parts, toc, faqs, refs_html, rel_slugs = [md(intro)], [], [], '', []
    for h, t in secs:
        hl = h.lower(); hid = slugify(h)
        if hl.startswith('frequently asked'):
            faqs = faq_items(t)
            parts.append(f'<h2 id="faqs">Frequently asked questions</h2>{faq_html(faqs)}'); toc.append(('faqs', 'Frequently asked questions'))
        elif hl.startswith('explore related') or hl.startswith('read more'):
            rel_slugs = link_slugs(t)
        elif hl.startswith('references'):
            refs_html = f'<h2 id="references">References and further reading</h2>' + md(t).replace('<ul>', '<ol class="refs">').replace('</ul>', '</ol>')
            refs_html = refs_html.replace('<a href="http', '<a target="_blank" rel="noopener" href="http')
            toc.append(('references', 'References'))
        elif hl.startswith('when to seek urgent'):
            parts.append(f'<div class="urgent"><h2 id="{hid}">{esc(h)}</h2>{md(t)}</div>'); toc.append((hid, h))
        elif hl.startswith('how jessylife'):
            chips = ''.join(f'<a href="{p}clinic/{c}/">{art.icon(CBY[c]["icon"], 18)}{esc(CBY[c]["short_title"])}</a>' for c in pst.get('related_clinics', []) if c in CBY)
            parts.append(f'<div class="help"><h2 id="{hid}">How JessyLife can help</h2>{md(t)}<div class="cl">{chips}</div></div>'); toc.append((hid, 'How JessyLife can help'))
        else:
            parts.append(f'<h2 id="{hid}">{esc(h)}</h2>{md(t)}'); toc.append((hid, h))
    # put FAQ after the help box, references last
    body_html = fix_links(''.join(parts) + refs_html, p)
    author = pst.get('author', 'Dr Stancey, PharmD')
    related = related_for(rel_slugs, pst['slug'], cats=(pst['category'],))
    share_url = esc(url)
    toc_html = ''.join(f'<li><a href="#{i}">{esc(t)}</a></li>' for i, t in toc)
    trail = [('Home', 'index.html'), ('Health Education', 'blog/'), (pst['category'], f'blog/?cat={pst["category"]}'), (pst['title'].split(':')[0], f'blog/{pst["slug"]}/')]
    page = f'''<div class="wrap">
{crumbs_html(trail, p)}
<header class="a-head">
  <a class="badge" href="{p}blog/?cat={esc(pst['category'])}">{esc(pst['category'])}</a>
  <h1>{esc(pst['title'])}</h1>
  <p class="dek">{esc(pst['meta_description'])}</p>
</header>
<div class="byline">
  <span class="who"><span class="av" aria-hidden="true">{initials(author)}</span><span>Written by <b>{esc(author)}</b><br>Clinical sign-off: {esc(pst.get('clinical_review', ''))} &middot; Reviewed by {esc(pst.get('physiotherapy_review', ''))}</span></span>
  <span class="dot"></span><span>Updated {fmt_date(pst['updated'])}</span><span class="dot"></span><span>{pst['read']} min read</span>
</div>
<figure class="cover"><img src="{p}{pst['cover_img']}" alt="{esc(pst.get('image_alt', ''))}" width="1200" height="630"></figure>
<div class="a-grid">
  <article class="prose">
    {callout}
    {body_html}
    <div class="author">
      <span class="av" aria-hidden="true">{initials(author)}</span>
      <div><h3>About this article</h3>
      <p>Written by {esc(author)} for JessyLife Physiotherapy and Rehabilitation Clinic, Accra.</p>
      <dl><dt>Author</dt><dd>{esc(author)}</dd><dt>Clinical sign-off</dt><dd>{esc(pst.get('clinical_review', ''))}</dd><dt>Reviewed by</dt><dd>{esc(pst.get('physiotherapy_review', ''))}</dd><dt>Last updated</dt><dd>{fmt_date(pst['updated'])}</dd></dl></div>
    </div>
    <p class="disc">This article is for general health education and does not replace an assessment or advice from a qualified healthcare professional. Symptoms and treatment needs differ from person to person. Seek urgent medical attention for severe, sudden or rapidly worsening symptoms.</p>
  </article>
  <aside class="side"><div class="stick">
    <nav class="toc" aria-label="On this page"><h4>On this page</h4><ol>{toc_html}</ol></nav>
    <div class="sbook"><h4>JessyLife Clinic</h4><p>Need support with this? Talk to our team.</p>
      <a class="btn pri" href="{BOOK}" target="_blank" rel="noopener">Book an assessment</a>
      <a class="btn" href="{WA}?text={esc('Hello JessyLife, I read your article on ' + pst['title'].split(':')[0] + ' and would like to ask about an assessment.').replace(' ', '%20')}" target="_blank" rel="noopener">WhatsApp us</a>
      <small>Clinic and home visits in Accra, subject to availability.</small></div>
    <div class="share" aria-label="Share this article">
      <a href="https://wa.me/?text={share_url}" target="_blank" rel="noopener" aria-label="Share on WhatsApp">{ICON['whatsapp']}</a>
      <a href="https://www.facebook.com/sharer/sharer.php?u={share_url}" target="_blank" rel="noopener" aria-label="Share on Facebook">{ICON['facebook']}</a>
      <button type="button" id="copy-link" aria-label="Copy link"><svg viewBox="0 0 24 24"><path d="M10 14a5 5 0 0 0 7 0l3-3a5 5 0 0 0-7-7l-1 1M14 10a5 5 0 0 0-7 0l-3 3a5 5 0 0 0 7 7l1-1"/></svg></button>
    </div>
  </div></aside>
</div>
</div>
{related_block(related, p, 'More from JessyLife Health Education', cat=pst['category'], kicker='Read more')}
{cta_band(p)}'''
    ld = [{"@context": "https://schema.org", "@type": "MedicalWebPage", "headline": pst['title'], "name": pst['title'],
           "description": pst['meta_description'], "url": url, "inLanguage": "en-GH",
           "image": SITE + (pst['cover_jpg'] or pst['cover_img']), "datePublished": str(pst['published']), "dateModified": str(pst['updated']),
           "author": {"@type": "Person", "name": author.split(',')[0], "honorificSuffix": "PharmD"},
           "reviewedBy": [{"@type": "Person", "name": pst.get('clinical_review', '').split(',')[0], "honorificSuffix": "PharmD"},
                          {"@type": "Person", "name": pst.get('physiotherapy_review', '')}],
           "publisher": ORG, "about": {"@type": "Thing", "name": pst['category']}},
          crumbs_ld(trail)]
    if faqs:
        ld.append(faq_ld(faqs, url))
    write(f'{ROOT}/blog/{pst["slug"]}/index.html',
          shell(p=p, title=f'{pst["title"]} | JessyLife Clinic', desc=pst['meta_description'], canonical=url, body=page,
                active='Health Education', og_img=pst['cover_jpg'] or None, og_type='article', jsonld=ld))


# ---------------------------------------------------------------- clinic page
def build_clinic(c):
    p = rel(2); url = f'{SITE}clinic/{c["slug"]}/'
    intro, secs = sections(c['body'])
    parts, faqs, rel_slugs, contact = [], [], [], ''
    for h, t in secs:
        hl = h.lower(); hid = slugify(h)
        if hl.startswith('frequently asked'):
            faqs = faq_items(t); parts.append(f'<h2 id="faqs">Frequently asked questions</h2>{faq_html(faqs)}')
        elif hl.startswith('read more') or hl.startswith('explore related'):
            rel_slugs = link_slugs(t)
        elif hl.startswith('contact jessylife'):
            contact = re.sub(r'</?p>', '', md(t))
        elif hl.startswith('how the jessylife') or hl.startswith('how jessylife'):
            parts.append(f'<div class="help"><h2 id="{hid}">{esc(h)}</h2>{md(t)}</div>')
        else:
            parts.append(f'<h2 id="{hid}">{esc(h)}</h2>{md(t)}')
    nav = ''.join(f'<a href="{p}clinic/{x["slug"]}/"{AC if x is c else ""}>{art.icon(x["icon"], 20)}{esc(x["short_title"])}</a>' for x in CLINICS)
    related = related_for(rel_slugs, None, clinic=c['slug'], n=6 if len(rel_slugs) > 3 else 3)
    trail = [('Home', 'index.html'), ('Clinic', 'clinic/'), (c['short_title'], f'clinic/{c["slug"]}/')]
    page = f'''<div class="wrap">
{crumbs_html(trail, p)}
<section class="c-hero">
  <div><span class="eyebrow">JessyLife Clinic &middot; Accra</span><h1>{esc(c['title'])}</h1><p class="dek">{esc(c['meta_description'])}</p>
  <div class="row"><a class="btn pri" href="{BOOK}" target="_blank" rel="noopener">Book an assessment</a><a class="btn wa" href="{WA}?text={('Hello JessyLife, I would like to ask about ' + c['short_title'] + '.').replace(' ', '%20')}" target="_blank" rel="noopener">{ICON['whatsapp'].replace('<svg', '<svg width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8"')} WhatsApp us</a></div></div>
  <div class="art"><img src="{p}{c['cover_img']}" alt="Illustration for {esc(c['short_title'])} at JessyLife Clinic" width="1200" height="630"></div>
</section>
<div class="a-grid">
  <article class="prose">{fix_links(md(intro) + ''.join(parts), p)}
    <div class="help"><h2 id="contact">Contact JessyLife</h2><p>{contact or 'Contact JessyLife Physiotherapy and Rehabilitation Clinic to ask whether this service is right for you.'}</p>
    <p style="margin-top:14px"><a class="btn pri" href="{BOOK}" target="_blank" rel="noopener">Book an assessment</a> <a class="btn" href="tel:{PHONE_INTL}">Call {PHONE_DISP}</a></p></div>
  </article>
  <aside class="side"><div class="stick"><nav class="svc-nav" aria-label="Clinic services"><h4>JessyLife Clinic</h4>{nav}</nav></div></aside>
</div>
</div>
{related_block(related, p, f'Health articles related to {c["short_title"]}', kicker='Read more')}
{cta_band(p)}'''
    ld = [{"@context": "https://schema.org", "@type": "MedicalWebPage", "name": c['title'], "description": c['meta_description'], "url": url,
           "image": SITE + (c['cover_jpg'] or c['cover_img']), "dateModified": str(c['updated']), "publisher": ORG,
           "about": {"@type": "MedicalTherapy" if 'Clinic' not in c['short_title'] else "MedicalSpecialty", "name": c['short_title']}},
          crumbs_ld(trail)]
    if faqs:
        ld.append(faq_ld(faqs, url))
    write(f'{ROOT}/clinic/{c["slug"]}/index.html',
          shell(p=p, title=f'{c["title"]} in Accra | JessyLife Clinic' if 'Accra' not in c['title'] else c['title'] + ' | JessyLife Clinic',
                desc=c['meta_description'], canonical=url, body=page, active='Clinic', og_img=c['cover_jpg'] or None, jsonld=ld))


# ---------------------------------------------------------------- listing pages
MARK = art.icon('runner', 340).replace('class=', 'data-x=')

def build_blog_index():
    p = rel(1); url = SITE + 'blog/'
    feat = next((x for x in POSTS if x['slug'].startswith('stroke-recovery')), POSTS[0])
    rest = POSTS
    chips = '<button type="button" aria-pressed="true" data-cat="">All topics</button>' + ''.join(
        f'<button type="button" aria-pressed="false" data-cat="{esc(c)}">{esc(c)} <span style="opacity:.55">{sum(1 for x in POSTS if x["category"] == c)}</span></button>' for c in CATS if any(x['category'] == c for x in POSTS))
    page = f'''<div class="wrap">
{crumbs_html([('Home', 'index.html'), ('Health Education', 'blog/')], p)}
<section class="l-hero">
  <div class="mark" aria-hidden="true">{art.icon('brain', 340)}</div>
  <span class="eyebrow">JessyLife Health Education</span>
  <h1>Learn. Move.<br><em>Recover.</em></h1>
  <p class="lede">Practical, clinically reviewed guides from the JessyLife team on pain, stroke recovery, children's development, speech, hearing, wounds, safe movement and returning to work, written for families in Accra and across Ghana.</p>
  <div class="tools"><label class="search"><span class="sr" style="position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)">Search articles</span><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><input id="q" type="search" placeholder="Search e.g. back pain, stroke, hearing" autocomplete="off"></label></div>
  <div class="chips" id="chips" role="group" aria-label="Filter by topic">{chips}</div>
</section>
<a class="feat" href="{p}blog/{feat['slug']}/" id="feat">
  <div class="th"><img src="{p}{feat['cover_img']}" alt="" width="1200" height="630"></div>
  <div class="bd"><span class="eyebrow">Featured &middot; {esc(feat['category'])}</span><h2>{esc(feat['title'])}</h2><p>{esc(feat['meta_description'])}</p>
  <span class="btn pri" style="align-self:flex-start">Read the guide &rarr;</span></div></a>
<p class="count" id="count" aria-live="polite">{len(rest)} articles</p>
<div class="grid" id="posts">{''.join(post_card(x, p) for x in rest)}</div>
<p class="empty" id="empty">No articles match your search. Try another word, or <a href="{WA}" target="_blank" rel="noopener">ask our team on WhatsApp</a>.</p>
</div>
<section class="related"><div class="wrap"><div class="hd"><div><span class="eyebrow">JessyLife Clinic</span><h2>Explore our services</h2></div><a class="btn ghost" href="{p}clinic/">All Clinic services &rarr;</a></div>
<div class="chips" style="margin-top:22px">{''.join(f'<a class="btn" style="min-height:40px;font-size:11px" href="{p}clinic/{c["slug"]}/">{esc(c["short_title"])}</a>' for c in CLINICS)}</div></div></section>
{cta_band(p, 'Have a question about your health?', 'Our physiotherapists and therapists can assess your needs and explain your options, at the clinic in Achimota or at home in Accra where available.')}
<script>
(function(){{
  var q=document.getElementById('q'),chips=document.querySelectorAll('#chips button'),cards=document.querySelectorAll('#posts .pcard'),cnt=document.getElementById('count'),empty=document.getElementById('empty'),feat=document.getElementById('feat'),cat='';
  function run(){{var t=q.value.trim().toLowerCase(),n=0;cards.forEach(function(c){{var ok=(!cat||c.dataset.cat===cat)&&(!t||t.split(/\\s+/).every(function(w){{return c.dataset.text.indexOf(w)>-1}}));c.hidden=!ok;if(ok)n++}});
    cnt.textContent=n+(n===1?' article':' articles')+(cat?' in '+cat:'');empty.style.display=n?'none':'block';feat.style.display=(cat||t)?'none':'';
    var u=new URL(location.href);cat?u.searchParams.set('cat',cat):u.searchParams.delete('cat');history.replaceState(null,'',u)}}
  chips.forEach(function(b){{b.addEventListener('click',function(){{cat=b.dataset.cat;chips.forEach(function(x){{x.setAttribute('aria-pressed',x===b)}});run()}})}});
  q.addEventListener('input',run);
  var c0=new URLSearchParams(location.search).get('cat');if(c0){{chips.forEach(function(b){{if(b.dataset.cat===c0){{cat=c0;chips.forEach(function(x){{x.setAttribute('aria-pressed',x===b)}})}}}});run()}}
}})();
</script>'''
    ld = [{"@context": "https://schema.org", "@type": "Blog", "name": "JessyLife Health Education", "url": url, "publisher": ORG,
           "blogPost": [{"@type": "BlogPosting", "headline": x['title'], "url": f'{SITE}blog/{x["slug"]}/'} for x in POSTS]},
          crumbs_ld([('Home', 'index.html'), ('Health Education', 'blog/')])]
    write(f'{ROOT}/blog/index.html', shell(p=p, title='Health Education Blog | JessyLife Physiotherapy and Rehabilitation Clinic, Accra',
          desc='Clinically reviewed health articles from JessyLife Clinic in Accra on pain, stroke recovery, children, speech, hearing, wound care and safe movement.',
          canonical=url, body=page, active='Health Education', jsonld=ld))

def build_clinic_index():
    p = rel(1); url = SITE + 'clinic/'
    cards = ''.join(f'''<a class="ccard" href="{p}clinic/{c['slug']}/"><span class="ic">{art.icon(c['icon'], 30)}</span><span class="n">{i + 1:02d}</span>
<h3>{esc(c['short_title'])}</h3><p>{esc(c['meta_description'])}</p><span class="go">Learn more &rarr;</span></a>''' for i, c in enumerate(CLINICS))
    page = f'''<div class="wrap">
{crumbs_html([('Home', 'index.html'), ('Clinic', 'clinic/')], p)}
<section class="l-hero">
  <div class="mark" aria-hidden="true">{art.icon('runner', 340)}</div>
  <span class="eyebrow">JessyLife Physiotherapy and Rehabilitation Clinic</span>
  <h1>Our<br><em>Clinic</em></h1>
  <p class="lede">Fifteen services, one coordinated team. From physiotherapy and occupational therapy to our Neuro Clinic, Diet Therapy and home-based care, JessyLife plans each person's care around their assessment, goals and family. Not every patient needs every service, so we help you find the right starting point.</p>
  <div class="tools"><a class="btn pri" href="{BOOK}" target="_blank" rel="noopener">Book an assessment</a><a class="btn ghost" href="{p}blog/">Read our health articles</a></div>
</section>
<div class="cgrid">{cards}</div>
</div>
{related_block(POSTS[:3] if len(POSTS) < 3 else [PBY[s] for s in [x['slug'] for x in POSTS if x['category'] in ('Stroke & Neuro', 'Children', 'Pain & Joints')][:3]], p, 'From our Health Education library', kicker='Read more')}
{cta_band(p, 'Not sure which service you need?', 'Tell us what is happening and the JessyLife team will suggest the right assessment, at the clinic or at home in Accra where available.')}'''
    ld = [{"@context": "https://schema.org", **ORG, "medicalSpecialty": [c['short_title'] for c in CLINICS]},
          crumbs_ld([('Home', 'index.html'), ('Clinic', 'clinic/')])]
    write(f'{ROOT}/clinic/index.html', shell(p=p, title='Our Clinic Services in Accra | JessyLife Physiotherapy and Rehabilitation Clinic',
          desc='Physiotherapy, occupational therapy, speech therapy, Neuro Clinic, Diet Therapy, massage, home-based care and more at JessyLife Clinic in Accra.',
          canonical=url, body=page, active='Clinic', jsonld=ld))


# ---------------------------------------------------------------- sitemap + robots
def build_sitemap():
    urls = [('', '1.0'), ('S.html', '0.9'), ('clinic/', '0.9'), ('blog/', '0.9'), ('jessylife-patient-stories.html', '0.7')]
    urls += [(f'clinic/{c["slug"]}/', '0.8') for c in CLINICS] + [(f'blog/{x["slug"]}/', '0.7') for x in POSTS]
    today = date.today().isoformat()
    body = ''.join(f'  <url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod><priority>{pr}</priority></url>\n' for u, pr in urls)
    write(f'{ROOT}/sitemap.xml', f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}</urlset>\n')
    write(f'{ROOT}/robots.txt', f'User-agent: *\nAllow: /\nDisallow: /content/\nDisallow: /tools/\nDisallow: /docs/\n\nSitemap: {SITE}sitemap.xml\n')


if __name__ == '__main__':
    for x in CLINICS + POSTS:
        ensure_cover(x)
    for c in CLINICS:
        build_clinic(c)
    for x in POSTS:
        build_post(x)
    build_blog_index(); build_clinic_index(); build_sitemap()
    print(f'Built {len(CLINICS)} clinic pages, {len(POSTS)} articles, 2 listing pages, sitemap.xml')
