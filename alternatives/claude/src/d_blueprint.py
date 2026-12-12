from common import *

# ---------- exploded isometric keyboard (static SVG) ----------
def iso(x, y, z):
    return ((x - y) * 0.866, (x + y) * 0.5 - z)


def pts(*p):
    return " ".join(f"{iso(*q)[0]:.1f},{iso(*q)[1]:.1f}" for q in p)


def box(x, y, z, w, d, h, cls="k"):
    t = pts((x, y, z + h), (x + w, y, z + h), (x + w, y + d, z + h), (x, y + d, z + h))
    r = pts((x + w, y, z), (x + w, y + d, z), (x + w, y + d, z + h), (x + w, y, z + h))
    l = pts((x, y + d, z), (x + w, y + d, z), (x + w, y + d, z + h), (x, y + d, z + h))
    return f'<g class="{cls}"><polygon class="s1" points="{r}"/><polygon class="s2" points="{l}"/><polygon class="tp" points="{t}"/></g>'


ROWS = [[1] * 13 + [2], [1.5] + [1] * 12 + [1.5], [1.75] + [1] * 11 + [2.25], [2.25] + [1] * 10 + [2.75], [1.25] * 3 + [6.25] + [1.25] * 4]
U = 19


def keys():
    ks = []
    for r, row in enumerate(ROWS):
        x = 0
        for w in row:
            ks.append((x * U, r * U, w * U))
            x += w
    ks.sort(key=lambda k: k[0] + k[1])
    return ks


def keyboard_svg():
    W, D = 15 * U, 5 * U
    ks = keys()
    g = []
    # assembly guide lines (corners)
    for (cx, cy) in [(0, D), (W, D), (W, 0)]:
        x1, y1 = iso(cx, cy, 14)
        x2, y2 = iso(cx, cy, 210)
        g.append(f'<line class="guide" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>')
    g.append(box(-8, -8, 0, W + 16, D + 16, 14, "case"))
    g.append(box(-2, -2, 55, W + 4, D + 4, 3, "pcb"))
    # pcb traces on top face
    for i in range(9):
        y = 6 + i * 10
        g.append(f'<polyline class="trace" points="{pts((10, y, 58), (60 + i * 18, y, 58), (70 + i * 18, y + 6, 58), (W - 12, y + 6, 58))}"/>')
    g.append(box(-1, -1, 100, W + 2, D + 2, 2, "plate"))
    sw = "".join(box(x + w / 2 - 7, y + 2.5, 135, 14, 14, 11, "sw") for x, y, w in ks)
    g.append(f'<g>{sw}</g>')
    caps = "".join(box(x + 1.5, y + 1.5, 190, w - 3, U - 3, 9, "cap") for x, y, w in ks)
    g.append(f'<g>{caps}</g>')
    # leaders + labels
    labels = [(195, "Keycaps ×61"), (141, "Switches ×61"), (101, "Plate, 1.5 mm"), (56, "PCB, 1.6 mm"), (6, "Case")]
    for z, t in labels:
        x1, y1 = iso(W + 2, 0, z)
        g.append(f'<polyline class="lead" points="{x1:.1f},{y1:.1f} {x1+22:.1f},{y1-14:.1f} 300,{y1-14:.1f}"/><circle class="dot" cx="{x1:.1f}" cy="{y1:.1f}" r="2.2"/><text x="304" y="{y1-10:.1f}">{t}</text>')
    # width dimension
    a1, b1 = iso(0, D + 26, 0)
    a2, b2 = iso(W, D + 26, 0)
    g.append(f'<line class="dim" x1="{a1:.1f}" y1="{b1:.1f}" x2="{a2:.1f}" y2="{b2:.1f}" marker-start="url(#ar)" marker-end="url(#ar)"/><text class="dimt" transform="translate({(a1+a2)/2+6:.1f},{(b1+b2)/2+18:.1f}) rotate(30)">285 mm</text>')
    return f'''<svg class="kb" viewBox="-100 -235 490 445" role="img" aria-labelledby="kbt"><title id="kbt">Exploded technical drawing of a 61-key keyboard: keycaps, switches, plate, circuit board and case</title>
<defs><marker id="ar" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9z" fill="currentColor"/></marker></defs>{"".join(g)}</svg>'''


import os as _os
_K = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "kbd")
KBD_SVG = open(_os.path.join(_K, "keyboard.min.svg")).read().replace("<svg ", '<svg preserveAspectRatio="xMidYMid slice" ', 1)
COVER = lambda svg: svg.replace("<svg ", '<svg preserveAspectRatio="xMidYMid slice" ', 1)
FIG = {n: COVER(open(_os.path.join(_K, n + ".min.svg")).read()) for n in ("engine", "camera", "gpu", "phone")}
GRAY = open(_os.path.join(_K, "gray.css")).read()
KBD_PAL = """--anatomy-paper:#33234d;--anatomy-face:#3b2a58;--anatomy-top:#4a3670;--anatomy-shade-0:#24183a;--anatomy-shade-1:#2b1e44;--anatomy-shade-2:#33244f;--anatomy-shade-3:#3b2a5a;--anatomy-lit-top:#ffd447;--anatomy-lit-shade:#c9a237;--anatomy-hi:#f3ecff;--anatomy-mid:#c3b2e2;--anatomy-lo:#9783bb;--anatomy-faint:#6e5c94;--anatomy-lit:#ffffff;--anatomy-halo:#150d22;--anatomy-halo-opacity:.6;--anatomy-dot:#f3ecff;--anatomy-weight:.7px;--anatomy-mono:Barlow,sans-serif"""
KBD_PAL_BLUE = KBD_PAL
for _old, _new in {"#33234d": "#1a4486", "#3b2a58": "#1e4c95", "#4a3670": "#2660b0", "#24183a": "#11346a", "#2b1e44": "#153c78", "#33244f": "#194486", "#3b2a5a": "#1d4c94", "#f3ecff": "#e8f1ff", "#c3b2e2": "#b5cdf0", "#9783bb": "#86a6d6", "#6e5c94": "#5d80b8", "#150d22": "#0a1f42"}.items():
    KBD_PAL_BLUE = KBD_PAL_BLUE.replace(_old, _new)
KBD_CSS = open(_os.path.join(_K, "iso.css")).read() + """
.kbd-iso{%s}
.kbd-bg,.bgfig{position:absolute;inset:0;z-index:-1;opacity:.25;pointer-events:none}
.kbd-bg svg,.bgfig svg{display:block;width:100%%;height:100%%}
.has-bg{position:relative;isolation:isolate;overflow:hidden}
""" % KBD_PAL + GRAY

def projects_accordion():
    """Projects as independent expandable rows: name and subtitle visible, details on click."""
    o = C["omango"]
    rows = [(o["name"], o["label"], f'''<div class="pj-om"><div><p>{e(o["body"])}</p><p class="stack">{e(o["stack"])}</p>
<p class="links">{a(o["site"], "Visit omango.erme2.com", "project_site_clicked", "Omango site", "btn")}{a(o["repo"], "View repository", "project_repository_clicked", "Omango", "txt")}</p></div>
<figure class="om-shot"><img src="{A}/omango-copying.png" width="1600" height="1280" loading="lazy" alt="Omango window copying originals from a Photos library to an external disk, with progress and Copy, Verify, Complete steps"><figcaption>Omango design reference, sample values</figcaption></figure></div>''', f'<img class="pj-mark" src="{A}/omango-mark.png" alt="" width="28" height="25">')]
    for p in C["projects"]:
        demo = a(p["demo"], "Live demo", "pane_demo_clicked", p["name"], "txt") if p.get("demo") else ""
        rows.append((p["name"], p["label"], f'<p>{e(p["body"])}</p><p class="stack">{e(p["stack"])}</p><p class="links">{a(p["href"], "Repository", "project_repository_clicked", p["name"], "txt")}{demo}</p>', ""))
    out = '<div class="roles pj">'
    for name, label, body, mark in rows:
        out += (f'<details class="role pjr"><summary><h3>{mark}{e(name)}<br><span class="co">{e(label)}</span></h3>'
                f'<span class="chev" aria-hidden="true"></span></summary><div class="pj-body">{body}</div></details>')
    return out + "</div>"


CSS = """/* VOICE   personal site as a technical drawing: precise, a little playful
   IDEA    an engineering blueprint sheet, with redline markup from the reviewer
   PICTURE exploded isometric keyboard, every part labelled
   COLOUR  blueprint blue, white line, paper, safety yellow, redline red
   TYPE    Barlow Condensed for titles, Barlow for text
   LAYOUT  hero: title + portrait left, drawing right; sections alternate paper and blueprint */
:root{--bp:#1a4a8c;--bp2:#123a72;--line:#e8f1ff;--paper:#f3f6fa;--ink:#10284d;--y:#ffd447;--red:#e5483c}
body{font:17px/1.6 Barlow,system-ui,sans-serif;background:var(--paper);color:var(--ink)}
h1,h2,h3{font-family:"Barlow Condensed","Arial Narrow",Barlow,sans-serif;line-height:1.05;letter-spacing:-.01em;margin:0 0 .4em}
h2{font-size:clamp(34px,4.6vw,52px);text-wrap:balance}
h3{font-size:26px}
.grid{background-color:var(--bp);background-image:linear-gradient(#ffffff12 1px,transparent 1px),linear-gradient(90deg,#ffffff12 1px,transparent 1px),linear-gradient(#ffffff08 1px,transparent 1px),linear-gradient(90deg,#ffffff08 1px,transparent 1px);background-size:100px 100px,100px 100px,20px 20px,20px 20px;color:var(--line)}
.paper{background-color:var(--paper);background-image:linear-gradient(#1a4a8c10 1px,transparent 1px),linear-gradient(90deg,#1a4a8c10 1px,transparent 1px);background-size:24px 24px}
.top{position:sticky;top:0;z-index:20;--menu-bg:var(--bp2);--menu-line:1px solid #ffffff40;--burger-r:0;background:color-mix(in srgb,var(--bp2) 92%,transparent);color:var(--line);backdrop-filter:blur(6px);border-bottom:1px solid #ffffff26}
.top .brand img{width:30px;height:30px;border:1.5px solid var(--line)}
.navcv{color:var(--bp2);background:var(--y);padding:8px 14px;text-decoration:none;font-weight:700}
.btn{display:inline-block;padding:12px 18px;background:var(--y);color:#13213a;font-weight:700;text-decoration:none;border:2px solid var(--y)}
.btn.ghost{background:transparent;color:inherit;border-color:currentColor}
.btn:hover{transform:translate(-2px,-2px);box-shadow:4px 4px 0 var(--red)}
.txt{color:inherit;font-weight:600;text-underline-offset:4px}
section{padding:clamp(56px,7vw,104px) 0}
.hero{padding:clamp(32px,5vw,72px) 0 0;position:relative;isolation:isolate;overflow:hidden}
""" + KBD_CSS + """
.hero-g{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:24px 40px;align-items:center}
.hero h1{font-size:min(104px,16.4cqi);margin:14px 0 14px;color:#fff}
.hero .tag{font-size:clamp(20px,2.1vw,26px);font-family:"Barlow Condensed","Arial Narrow",sans-serif;font-weight:500;margin:0 0 16px;max-width:30ch;color:#fff}
.hero .intro{max-width:56ch;margin:0 0 24px}
.status{color:var(--y);font-weight:600}
.cta{display:flex;gap:12px;flex-wrap:wrap}
.kb{width:100%;height:auto;color:var(--line);overflow:visible}
.kb polygon{stroke:var(--line);stroke-width:.7;stroke-linejoin:round}
.kb .tp{fill:#1e56a0}.kb .s1{fill:#174382}.kb .s2{fill:#123a72}
.kb .sw .tp{fill:#2a64b0}.kb .pcb .tp{fill:#1b4f96}
.kb .trace{fill:none;stroke:var(--y);stroke-width:.8;opacity:.8}
.kb .guide{stroke:var(--line);stroke-dasharray:4 4;stroke-width:.6;opacity:.6}
.kb .lead{fill:none;stroke:var(--line);stroke-width:.7}.kb .dot{fill:var(--line)}
.kb text{fill:var(--line);font:600 12px Barlow,sans-serif}
.kb .dim{stroke:var(--line);stroke-width:.7}.kb .dimt{font-size:11px}
.kb .cap{transition:transform .5s cubic-bezier(.3,1.4,.5,1)}
.hero:hover .kb .cap{transform:translateY(-6px)}
.pin{display:flex;gap:18px;align-items:center;margin:28px 0 0}
.photo{position:relative;flex:none;width:150px;padding:8px 8px 26px;background:#fff;box-shadow:0 8px 0 #0002;transform:rotate(-3deg)}
.photo img{width:134px;height:134px}
.photo::after{content:"90°";position:absolute;right:-40px;top:-10px;color:var(--red);font:700 22px "Barlow Condensed",sans-serif;}
.photo::before{content:"";position:absolute;right:-30px;top:16px;width:46px;height:46px;border:2px solid var(--red);border-radius:50%;border-left-color:transparent;border-bottom-color:transparent}
.portrait-note{color:#fff;max-width:28ch;font-family:"Barlow Condensed","Arial Narrow",sans-serif;font-size:19px;line-height:1.25}
.portrait-note::before{content:"Redline:";color:var(--red);background:#fff;padding:0 4px;margin-right:.45em;font-weight:700}
.spec{margin-top:clamp(28px,4vw,48px);border-top:1.5px solid #ffffff55}
.spec .figs{gap:0}.spec .figs li{padding:20px 20px 26px 0;border-right:1px solid #ffffff33}
.spec .figs li+li{padding-left:20px}.spec .figs li:last-child{border:0}
.spec .figs b{color:#fff;font-family:"Barlow Condensed"}.spec .figs span{font-size:15px}
@media(max-width:900px){.hero-g{grid-template-columns:1fr}.kb{max-width:560px;margin:auto}.spec .figs li{border-right:0;border-bottom:1px solid #ffffff33;padding-left:0!important}}
.lead-p{max-width:60ch;font-size:19px;margin:0 0 36px}
.offer{position:relative;background:#fff;border:1.5px solid var(--ink);padding:56px 24px 22px}
.offer::before{position:absolute;top:14px;left:20px;width:34px;height:34px;border:1.5px solid var(--ink);border-radius:50%;display:grid;place-items:center;font:700 16px "Barlow Condensed",sans-serif;content:"A"}
.offer.fix::before{content:"B"}.offer.build::before{content:"C"}
.offer::after{content:"Detail";position:absolute;top:20px;left:64px;font-size:14px;color:#4a5f80}
.offer .kick{font-weight:600;color:#c4302a;margin:-6px 0 8px}
.offer.lead{box-shadow:8px 8px 0 var(--y)}.offer.fix{box-shadow:8px 8px 0 var(--red)}.offer.build{box-shadow:8px 8px 0 var(--bp)}
.role{border-top:1.5px solid var(--ink)}.roles{border-bottom:1.5px solid var(--ink)}
.role .chev{color:var(--bp)}.role[open] .chev{background:var(--y);border-color:var(--y);color:#241638}
.role .co{color:var(--bp)}.role .meta{margin:0;color:#4a5f80;font-size:15px}
.earlier{margin-top:28px;font-size:15px;color:#4a5f80;max-width:80ch}
.omango{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:40px;align-items:center;margin:28px 0 48px}
.omango h3{font-size:clamp(40px,5vw,60px);color:#fff}
.om-label{display:flex;align-items:center;gap:10px;font-weight:600;color:var(--y);margin:0}
.om-shot{margin:0;position:relative;padding:18px;border:1.5px dashed #ffffff80}
.om-shot img{border-radius:10px;box-shadow:0 18px 40px #0005}
.om-shot figcaption{font-size:13px;margin-top:10px;opacity:.8}
.om-shot::before{content:"Assembly 1";position:absolute;top:-12px;left:16px;background:var(--bp);padding:0 8px;font-size:14px}
.stack{font-size:14px;opacity:.85}
@media(max-width:860px){.omango{grid-template-columns:1fr}}
.pj{border-color:#ffffff66}.pj .role{border-top-color:#ffffff66}
.pj summary{grid-template-columns:minmax(0,1fr) 34px}
.pj h3{color:#fff;display:block}.pj h3 .co{color:var(--y);font:600 18px Barlow,sans-serif}
.pj-mark{display:inline-block;vertical-align:-3px;margin-right:10px}
.pj .chev{color:var(--line)}.pj .role[open] .chev{color:#241638}
.pj-body{padding:0 0 28px;max-width:100%}
.pj-body p{max-width:70ch}
.pj-om{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:36px;align-items:start}
.pj-om .om-shot{margin:6px 0 0}
@media(max-width:860px){.pj-om{grid-template-columns:1fr}}
.proj{border:1.5px solid #ffffff70;padding:22px;background:#ffffff08}
.proj h3{color:#fff}.proj .lab{color:var(--y);font-weight:600;margin:-4px 0 8px}
.method{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:40px}
.steps li{position:relative;padding:10px 16px;border:1.5px solid var(--ink);background:#fff;font-weight:600}
.steps li:not(:last-child)::after{content:"→";position:absolute;right:-14px;top:9px;color:var(--red);font-weight:700}
.steps{gap:10px 22px;margin-top:20px}
.skills dt{font-family:"Barlow Condensed","Arial Narrow",sans-serif;font-size:21px;color:var(--bp)}
@media(max-width:860px){.method{grid-template-columns:1fr}}
.contact h2{color:#fff;font-size:clamp(40px,6vw,76px);max-width:16ch}
.cg{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:40px;align-items:end}
.clinks{list-style:none;padding:0;margin:0;display:grid;gap:10px}
.clinks a{display:block;padding:14px 16px;border:1.5px solid #ffffff80;color:#fff;text-decoration:none;font-weight:600}
.clinks a:hover{background:var(--y);color:var(--bp2);border-color:var(--y)}
.tblock{margin-top:56px;display:grid;grid-template-columns:2fr 1fr 1fr 1fr;border:1.5px solid #ffffff80;font-size:14px}
.tblock div{padding:10px 12px;border-left:1px solid #ffffff55}.tblock div:first-child{border:0}
.tb-links a{color:inherit}.tblock b{display:block;font-size:12px;opacity:.75;font-weight:500}
@media(max-width:760px){.cg{grid-template-columns:1fr}.tblock{grid-template-columns:1fr 1fr}.tblock div{border-left:0;border-top:1px solid #ffffff55}}
"""


VIOLET = {"#1a4a8c10": "#3a275612", "#1a4a8c": "#3a2756", "#123a72": "#2a1c40", "#e8f1ff": "#f3ecff", "#f3f6fa": "#f8f5fb",
    "#10284d": "#2a1a40", "#e5483c": "#ff7a59", "#c4302a": "#b8461f", "#13213a": "#241638", "#1e56a0": "#4a336f", "#174382": "#3c295c", "#1b4f96": "#45306a",
    "#2a64b0": "#56407e", "#4a5f80": "#6a5a82",
    "IDEA    an engineering blueprint sheet": "IDEA    a violet whiteprint, the drawing engineers actually worked from, in the portrait's purple",
    "COLOUR  blueprint blue": "COLOUR  violet from the photo backdrop"}


def render(variant=""):
    o = C
    css = CSS.replace(KBD_PAL, KBD_PAL_BLUE)
    if variant == "violet":
        css = CSS
        for _old, _new in VIOLET.items():
            css = css.replace(_old, _new)
    brand = f'<img src="{A}/portrait.png" alt="" width="30" height="30">{e(o["name"])}'
    return head("", css, "violet blueprint" if variant else "blueprint") + f"""<body id="top">
{nav(brand_html=brand)}
<main id="main">
<section class="hero grid" aria-labelledby="h1">
<div class="iso kbd-iso kbd-bg" aria-hidden="true">{KBD_SVG}</div>
<div class="wrap hero-g">
<div>
<p class="status">{e(o['status'])}</p>
<h1 id="h1">{e(o['name'])}</h1>
<p class="tag">{e(o['role'])}. {e(o['tagline'])}</p>
<p class="intro">{e(o['intro'])}</p>
<div class="cta">{email('Email me', 'Hero email', 'btn')}{cv('Download CV', 'Hero CV', 'btn ghost')}{li('LinkedIn', 'Hero LinkedIn', 'btn ghost')}</div>
<div class="pin"><div class="photo"><img src="{A}/portrait.png" width="300" height="300" alt="Portrait of Arduino Di Giosia, deliberately rotated 90 degrees"></div><p class="portrait-note">{e(o['photo_note'])}</p></div>
</div>
<div>{keyboard_svg()}</div>
</div>
<div class="wrap spec"><h2 class="vh">What I bring</h2>{figures()}</div>
</section>

<section id="work" class="paper has-bg"><div class="iso eng-iso bgfig bg-eng" aria-hidden="true">{FIG["engine"]}</div><div class="wrap">
<h2>Three ways we could work together</h2>
<p class="lead-p">I am after an interesting problem more than a title. Any of these can be it.</p>
{offers()}
</div></section>

<section id="experience" class="paper" style="padding-top:0"><div class="wrap">
<h2>Experience</h2>
{roles()}
</div></section>

<section id="projects" class="grid has-bg"><div class="iso kbd-iso bgfig bg-cam" aria-hidden="true">{FIG["camera"]}</div><div class="wrap">
<h2 style="color:#fff">Things I build when nobody asks</h2>
<p class="lead-p">Personal projects keep my hands in the code and let me try ideas properly.</p>
{projects_accordion()}
</div></section>

<section id="method" class="paper has-bg"><div class="iso eng-iso bgfig bg-gpu" aria-hidden="true">{FIG["gpu"]}</div><div class="wrap method">
<div>{ai_text()}</div>
<div><h2>Toolbox</h2>{skills()}</div>
</div></section>

<section id="contact" class="grid has-bg"><div class="iso kbd-iso bgfig bg-phone" aria-hidden="true">{FIG["phone"]}</div><div class="wrap">
<div class="cg"><div><p class="status">{e(o['status'])}</p><h2>Got a challenge worth looking at sideways?</h2><p>Tell me what you are building or what is breaking. I reply to every serious message.</p></div>
{contact_links()}</div>
<div class="tblock" role="contentinfo"><div><b>Drawing</b>{e(o['name'])}, software engineer</div><div><b>Location</b>Nottingham, UK</div><div><b>Revision</b>2026.12</div><div class="tb-links"><b>Index</b>{LEGAL}</div></div>
</div></section>
</main>
""" + tail()
