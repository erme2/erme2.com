# Builds the five theme documents for the live Astro site (served under /themes/, whiteboard on "/").
# Asset paths become absolute, the proposal-only bits go, and each section gets an analytics hook.
import os, re, importlib
import d_whiteboard, d_blueprint, d_flow, d_circuit

THEMES = {
    "whiteboard": lambda: d_whiteboard.render(),
    "blue": lambda: d_blueprint.render(),
    "purple": lambda: d_blueprint.render("violet"),
    "flowchart": lambda: d_flow.render(),
    "board": lambda: d_circuit.render(),
}
SWITCH = """<script>{const t=new URLSearchParams(location.search).get('theme');const ok=['blue','purple','flowchart','board'];if(t&&ok.includes(t)&&!location.pathname.startsWith('/themes/'))location.replace('/themes/'+t+'/');}</script>"""

FONTS = {  # families per theme, and the face to preload (the body text)
    "whiteboard": (["Figtree", "Caveat"], "Figtree"),
    "blue": (["Barlow", "Barlow Condensed"], "Barlow-Regular"),
    "purple": (["Barlow", "Barlow Condensed"], "Barlow-Regular"),
    "flowchart": (["Space Grotesk", "Inter"], "Inter"),
    "board": (["IBM Plex Sans", "IBM Plex Mono"], "IBMPlexSans"),
}
FACES = [l for l in open("out/fonts/fonts.css") if l.startswith("@font-face")]
WEBP = ("portrait", "omango-mark", "omango-copying", "omango-setup")


def fonts_for(slug):
    fams, pre = FONTS[slug]
    faces = [f.replace(".ttf) format(\"truetype\")", ".woff2) format(\"woff2\")").replace("url(", "url(/themes/fonts/")
             for f in FACES if any(f'font-family:{fam};' in f or f'font-family:"{fam}";' in f for fam in fams)]
    return (f'<link rel="preload" as="font" type="font/woff2" crossorigin href="/themes/fonts/{pre}.woff2">\n'
            "<style>" + "".join(x.strip() for x in faces) + "</style>")


def anatomy_css(slug):
    css = d_blueprint.KBD_CSS
    if slug == "blue":
        return css.replace(d_blueprint.KBD_PAL, d_blueprint.KBD_PAL_BLUE)
    for o, n in d_blueprint.VIOLET.items():
        css = css.replace(o, n)
    return css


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
        lazy = 'fetchpriority="high"' if name == "keyboard" else 'loading="lazy"'
        return f'<div class="{place}" aria-hidden="true"><img src="/themes/assets/{slug}-{name}.svg" alt="" {lazy} decoding="async"></div>'

    html = re.sub(r'<div class="(iso (?:kbd|eng)-iso [^"]*)" aria-hidden="true">(<svg.*?</svg>)</div>', out, html, flags=re.S)
    assert n[0] == 5, (slug, n[0])
    return html.replace("</style>", ".kbd-bg img,.bgfig img{display:block;width:100%;height:100%;object-fit:cover}</style>", 1)


def site(html, slug):
    html = external_figures(html, slug)
    for a, b in (("../assets/", "/themes/assets/"), ("../fonts/", "/themes/fonts/"), ("../icons/", "/themes/icons/")):
        html = html.replace(a, b)
    html = html.replace('<link href="/themes/fonts/fonts.css" rel="stylesheet">', fonts_for(slug))
    for n in WEBP:
        html = html.replace(f"/themes/assets/{n}.png", f"/themes/assets/{n}.webp")
    # a blurred sticky header is costly to repaint on phones: use a solid bar instead
    html = html.replace("backdrop-filter:blur(6px)", "").replace("background:#fbfbf8ee", "background:#fbfbf8").replace("background:#0f1211ee", "background:#0f1211")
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
