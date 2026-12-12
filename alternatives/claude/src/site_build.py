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

def site(html):
    for a, b in (("../assets/", "/themes/assets/"), ("../fonts/", "/themes/fonts/"), ("../icons/", "/themes/icons/")):
        html = html.replace(a, b)
    html = html.replace('<meta name="robots" content="noindex">\n', "")
    html = re.sub(r'<meta name="claude:search"[^>]*>\n', "", html)
    # the live site loads PostHog itself; drop the proposal's placeholder click hook
    html = re.sub(r"<script>\{document\.querySelectorAll\('a\[data-analytics-event\]'\).*?</script>", "", html, flags=re.S)
    html = re.sub(r'<section id="(work|experience|projects|method|contact)"', r'<section data-analytics-section="\1" id="\1"', html)
    html = html.replace("<head>\n", "<head>\n" + SWITCH + "\n", 1)
    return html

os.makedirs("site/themes", exist_ok=True)
for slug, fn in THEMES.items():
    h = site(fn())
    assert "../" not in re.sub(r"<svg.*?</svg>", "", h, flags=re.S), slug
    open(f"site/themes/{slug}.html", "w").write(h)
    print(slug, len(h), h.count("data-analytics-section"))
