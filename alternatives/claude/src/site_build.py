# Builds the theme documents for the live Astro site (served under /themes/; the Christmas edition is on "/",
# the whiteboard theme is "main").
# Asset paths become absolute, the proposal-only bits go, and each section gets an analytics hook.
import os, re, importlib
import d_whiteboard, d_blueprint, d_flow, d_circuit, d_xmas

THEMES = {
    "main": lambda: d_whiteboard.render(),
    "xmas": lambda: d_xmas.render(),
    "blue": lambda: d_blueprint.render(),
    "purple": lambda: d_blueprint.render("violet"),
    "flowchart": lambda: d_flow.render(),
    "board": lambda: d_circuit.render(),
}
SWITCH = """<script>{const t=new URLSearchParams(location.search).get('theme');const ok=['main','blue','purple','flowchart','board','xmas'];if(t&&ok.includes(t)&&document.documentElement.dataset.siteTheme!==t)location.replace('/themes/'+t+'/');}</script>"""

FONTS = {  # families per theme, and the face to preload (the body text)
    "main": (["Figtree", "Caveat"], "Figtree"),
    "xmas": (["Figtree", "Caveat"], "Figtree"),
    "blue": (["Barlow", "Barlow Condensed"], "Barlow-Regular BarlowCondensed-Bold Barlow-Medium Barlow-SemiBold Barlow-Bold BarlowCondensed-Medium"),
    "purple": (["Barlow", "Barlow Condensed"], "Barlow-Regular BarlowCondensed-Bold Barlow-Medium Barlow-SemiBold Barlow-Bold BarlowCondensed-Medium"),
    "flowchart": (["Space Grotesk", "Inter"], "Inter"),
    "board": (["IBM Plex Sans", "IBM Plex Mono"], "IBMPlexSans"),
}
FACES = [l for l in open("out/fonts/fonts.css") if l.startswith("@font-face")]
WEBP = ("portrait", "omango-mark", "omango-copying", "omango-setup")


def fonts_for(slug):
    fams, pre = FONTS[slug]
    faces = [f.replace(".ttf) format(\"truetype\")", ".woff2) format(\"woff2\")").replace("url(", "url(/themes/fonts/")
             for f in FACES if any(f'font-family:{fam};' in f or f'font-family:"{fam}";' in f for fam in fams)]
    # the variable fonts are trimmed to the weights the themes use (see README): keep the ranges in step
    faces = [f.replace("font-family:Caveat;src:url(/themes/fonts/Caveat.woff2) format(\"woff2\");font-weight:400 700", "font-family:Caveat;src:url(/themes/fonts/Caveat.woff2) format(\"woff2\");font-weight:700")
              .replace("font-family:Inter;src:url(/themes/fonts/Inter.woff2) format(\"woff2\");font-weight:100 900", "font-family:Inter;src:url(/themes/fonts/Inter.woff2) format(\"woff2\");font-weight:300 800")
             for f in faces]
    # every face visible in the first screen is preloaded, so text does not reflow when the fonts arrive
    return ("".join(f'<link rel="preload" as="font" type="font/woff2" crossorigin href="/themes/fonts/{p}.woff2">\n' for p in pre.split())
            + "<style>" + "".join(x.strip() for x in faces) + "</style>")


def anatomy_css(slug):
    css = d_blueprint.KBD_CSS
    if slug == "blue":
        return css.replace(d_blueprint.KBD_PAL, d_blueprint.KBD_PAL_BLUE)
    for o, n in d_blueprint.VIOLET.items():
        css = css.replace(o, n)
    return css


LATE = """<script>{
// Background drawings are decoration: none is requested until the page has loaded. The hero keyboard comes
// first; the section drawings wait until their section is about to scroll into view. Each fades in over 0.5 s.
const show=(i)=>{i.addEventListener('load',()=>requestAnimationFrame(()=>i.classList.add('in')),{once:true});i.src=i.dataset.src;i.removeAttribute('data-src');};
const fade=(el)=>{el.classList.add('late');requestAnimationFrame(()=>requestAnimationFrame(()=>el.classList.add('in')));};
const go=()=>{const hero=document.querySelector('[data-svg]');
if(hero)fetch(hero.dataset.svg).then((r)=>r.text()).then((t)=>{hero.insertAdjacentHTML('beforeend',t);const s=hero.querySelector('svg');if(s)fade(s);}).catch(()=>{});
const all=[...document.querySelectorAll('img.late[data-src]')];
if(!('IntersectionObserver' in window)){all.forEach(show);return;}
const io=new IntersectionObserver((es)=>es.forEach((e)=>{if(e.isIntersecting){io.unobserve(e.target);show(e.target);}}),{rootMargin:'300px 0px'});
all.forEach((i)=>io.observe(i));};
const idle=()=>('requestIdleCallback' in window?requestIdleCallback(go,{timeout:1500}):setTimeout(go,200));
document.readyState==='complete'?idle():addEventListener('load',idle,{once:true});}</script>"""


def external_figures(html, slug):
    """Blueprint drawings move out of the page into cacheable SVG files, so the HTML is small and paints sooner."""
    if slug not in ("blue", "purple"):
        return html
    style = "<style>" + re.sub(r"\s+", " ", anatomy_css(slug)) + "</style>"
    n = [0]

    def out(m):
        cls, inner = m.group(1), m.group(2)
        iso, place = cls.split(" ")[1], " ".join(cls.split(" ")[2:])
        name = (re.search(r"bg-(\w+)", place) or [None, "keyboard"])[1]
        svg = re.sub(r'class="', f'class="iso {iso} ', inner, count=1)
        svg = svg.replace(">", ">" + style, 1) if svg.startswith("<svg") else svg
        if 'xmlns="http://www.w3.org/2000/svg"' not in svg[:300]:
            svg = svg.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1)
        open(f"site/assets/{slug}-{name}.svg", "w").write(svg)
        n[0] += 1
        src = f"/themes/assets/{slug}-{name}.svg"
        # every drawing is fetched only after the page has loaded, then faded in (see LATE). The hero keyboard
        # is inserted as inline SVG rather than an image, so it never counts as the page's main content.
        if name == "keyboard":
            return (f'<div class="{place}" aria-hidden="true" data-svg="{src}">'
                    f'<noscript><img src="{src}" alt=""></noscript></div>')
        return (f'<div class="{place}" aria-hidden="true"><img class="late" data-src="{src}" alt="" decoding="async">'
                f'<noscript><img src="{src}" alt=""></noscript></div>')

    html = re.sub(r'<div class="(iso (?:kbd|eng)-iso [^"]*)" aria-hidden="true">(<svg.*?</svg>)</div>', out, html, flags=re.S)
    assert n[0] == 5, (slug, n[0])
    html = html.replace("</style>", ".kbd-bg img,.bgfig img,.kbd-bg>svg{display:block;width:100%;height:100%;object-fit:cover}"
                        ".late{opacity:0;transition:opacity .5s ease}.late.in{opacity:1}"
                        "@media(prefers-reduced-motion:reduce){.late{transition:none}}</style>", 1)
    return html.replace("</body>", LATE + "\n</body>", 1)


import hashlib
_ROOTS = {"fonts": "site/fonts", "assets": "site/assets", "icons": "out/icons"}


def version_assets(html):
    """Add ?v=<content hash> to every font, image and icon URL, so a changed file gets a new URL and
    Cloudflare or a browser can never keep serving the old one (the files are cached for a year)."""
    def tag(m):
        folder, name = m.group(1), m.group(2)
        path = os.path.join(_ROOTS[folder], name)
        if not os.path.exists(path):
            return m.group(0)
        return f"/themes/{folder}/{name}?v=" + hashlib.md5(open(path, "rb").read()).hexdigest()[:8]
    return re.sub(r"/themes/(fonts|assets|icons)/([A-Za-z0-9._-]+\.(?:woff2|webp|svg|png|ico|webmanifest))", tag, html)


# Fallback faces sized like Barlow, so the page keeps the same line breaks while the web fonts load
# (no layout shift when they swap in). Measured against Arial on the hero copy.
BARLOW_FB = ('@font-face{font-family:"Barlow fb";src:local("Arial"),local("Helvetica"),local("Liberation Sans");'
             'size-adjust:97.6%;ascent-override:102.5%;descent-override:20.5%;line-gap-override:0%}'
             '@font-face{font-family:"Barlow Condensed fb";src:local("Arial"),local("Helvetica"),local("Liberation Sans");'
             'size-adjust:82.2%;ascent-override:121.6%;descent-override:24.3%;line-gap-override:0%}')


def barlow_fallbacks(html):
    for a, b in (('"Barlow Condensed","Arial Narrow"', '"Barlow Condensed","Barlow Condensed fb","Arial Narrow"'),
                 ('"Barlow Condensed",sans-serif', '"Barlow Condensed","Barlow Condensed fb",sans-serif'),
                 ('Barlow,system-ui', 'Barlow,"Barlow fb",system-ui'), ('Barlow,sans-serif', 'Barlow,"Barlow fb",sans-serif')):
        html = html.replace(a, b)
    html = re.sub(r'font-family:"Barlow Condensed"(?=[;}])', 'font-family:"Barlow Condensed","Barlow Condensed fb"', html)
    html = re.sub(r'font-family:Barlow(?=[;}])', 'font-family:Barlow,"Barlow fb"', html)
    return html.replace("</style>", BARLOW_FB + "</style>", 1)


def site(html, slug):
    html = external_figures(html, slug)
    for a, b in (("../assets/", "/themes/assets/"), ("../fonts/", "/themes/fonts/"), ("../icons/", "/themes/icons/")):
        html = html.replace(a, b)
    if slug in ("blue", "purple"):
        html = barlow_fallbacks(html)
    html = html.replace('<link href="/themes/fonts/fonts.css" rel="stylesheet">', fonts_for(slug))
    for n in WEBP:
        html = html.replace(f"/themes/assets/{n}.png", f"/themes/assets/{n}.webp")
    # a blurred sticky header is costly to repaint on phones: use a solid bar instead
    html = html.replace("backdrop-filter:blur(6px)", "").replace("background:#fbfbf8ee", "background:#fbfbf8").replace("background:#0f1211ee", "background:#0f1211")
    # the portrait is shown at 30-150 px: let the browser pick a file that size
    html = html.replace('<img src="/themes/assets/portrait.webp" alt="" width="30" height="30">',
                        '<img src="/themes/assets/portrait-64.webp" alt="" width="30" height="30">')
    html = html.replace('<img src="/themes/assets/portrait.webp" width="300" height="300"',
                        '<img src="/themes/assets/portrait.webp" srcset="/themes/assets/portrait-128.webp 128w, /themes/assets/portrait-200.webp 200w, /themes/assets/portrait.webp 300w" '
                        'sizes="(max-width: 820px) 104px, 150px" width="300" height="300"')
    html = version_assets(html)
    html = html.replace('<meta name="robots" content="noindex">\n', "")
    html = re.sub(r'<meta name="claude:search"[^>]*>\n', "", html)
    # the live site loads PostHog itself; drop the proposal's placeholder click hook
    html = re.sub(r"<script>\{document\.querySelectorAll\('a\[data-analytics-event\]'\).*?</script>", "", html, flags=re.S)
    html = re.sub(r'<section id="(work|experience|projects|method|contact)"', r'<section data-analytics-section="\1" id="\1"', html)
    html = html.replace("<head>\n", "<head>\n" + SWITCH + "\n", 1)
    return html

os.makedirs("site/themes", exist_ok=True)
for slug, fn in THEMES.items():
    h = site(fn(), slug)
    assert "../" not in re.sub(r"<svg.*?</svg>", "", h, flags=re.S), slug
    open(f"site/themes/{slug}.html", "w").write(h)
    print(slug, len(h), h.count("data-analytics-section"))
