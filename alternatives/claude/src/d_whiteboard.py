from common import *
import math

S = [11]


def r(a=1):
    S[0] = S[0] * 16807 % 2147483647
    return (S[0] / 2147483647 * 2 - 1) * a


def line(x1, y1, x2, y2, cls="b", j=2.2):
    out = ""
    for _ in range(2):
        mx, my = (x1 + x2) / 2 + r(j * 1.6), (y1 + y2) / 2 + r(j * 1.6)
        out += f'<path class="{cls}" d="M{x1+r(j):.1f} {y1+r(j):.1f} Q{mx:.1f} {my:.1f} {x2+r(j):.1f} {y2+r(j):.1f}"/>'
    return out


def rect(x, y, w, h, cls="k"):
    return line(x, y, x + w, y, cls) + line(x + w, y, x + w, y + h, cls) + line(x + w, y + h, x, y + h, cls) + line(x, y + h, x, y, cls)


def ell(cx, cy, rx, ry, cls="red", turns=1.12):
    pts = []
    n = 26
    for i in range(int(n * turns) + 1):
        t = i / n * 2 * math.pi - .4
        k = 1 + r(.05)
        pts.append(f"{cx + math.cos(t)*rx*k:.1f} {cy + math.sin(t)*ry*k:.1f}")
    return f'<path class="{cls}" d="M{" L".join(pts)}"/>'


def arrow(x1, y1, x2, y2, cls="k"):
    a = math.atan2(y2 - y1, x2 - x1)
    h = 13
    p1 = (x2 - h * math.cos(a - .45), y2 - h * math.sin(a - .45))
    p2 = (x2 - h * math.cos(a + .45), y2 - h * math.sin(a + .45))
    return line(x1, y1, x2, y2, cls) + line(*p1, x2, y2, cls, 1) + line(*p2, x2, y2, cls, 1)


def label(x, y, t, cls="lbl"):
    return f'<text class="{cls}" x="{x}" y="{y}">{t}</text>'


def box(x, y, w, h, t, cls="k"):
    return rect(x, y, w, h, cls) + label(x + w / 2, y + h / 2 + 8, t)


def sketch_svg():
    S[0] = 11
    g = []
    g.append(box(30, 40, 120, 54, "Users"))
    g.append(box(220, 40, 150, 54, "Edge / CDN"))
    g.append(box(220, 170, 150, 58, "API (NestJS)"))
    g.append(box(450, 170, 150, 58, "Payments"))
    # db cylinder
    g.append(ell(295, 318, 62, 14, "k", 1.02) + line(233, 318, 233, 382, "k") + line(357, 318, 357, 382, "k"))
    g.append(f'<path class="k" d="M233 382 Q295 {402+r(2):.1f} 357 382"/>' + label(295, 362, "Postgres"))
    g.append(box(450, 300, 140, 52, "Queue"))
    for i in (2, 1, 0):
        g.append(rect(450 + i * 8, 400 - i * 8, 150, 52, "k"))
    g.append(label(525, 434, "Workers ×n"))
    g.append(box(30, 300, 130, 52, "S3 archive"))
    g.append(arrow(150, 67, 216, 67))
    g.append(arrow(295, 94, 295, 166))
    g.append(arrow(370, 199, 446, 199))
    g.append(arrow(295, 228, 295, 300))
    g.append(arrow(370, 220, 446, 310))
    g.append(arrow(520, 352, 520, 384))
    g.append(f'<path class="k" d="M450 430 Q200 470 98 356"/>' + arrow(110, 372, 97, 355))
    # annotations
    g.append(ell(525, 199, 108, 50, "red"))
    g.append(label(472, 280, "rebuilt this", "hand red"))
    g.append(label(40, 130, "5–10M clicks a week", "hand blue"))
    g.append(arrow(70, 106, 216, 74, "blue"))
    g.append(label(40, 230, "what if we turn", "hand blue") + label(40, 256, "it 90°?", "hand blue"))
    g.append(f'<path class="green" d="M624 424 l10 14 l20 -32"/>' + label(596, 474, "scaled", "hand green"))
    return f'''<svg class="sk" viewBox="0 0 660 480" role="img" aria-labelledby="skt"><title id="skt">Whiteboard sketch of a web platform: users, edge, NestJS API, payments, Postgres, queue, workers and S3, with marker notes</title>{"".join(g)}</svg>'''


CSS = """/* VOICE   friendly, curious, thinking out loud; a colleague at the whiteboard
   IDEA    the office whiteboard after a good design session: sketches, stickies, magnets
   PICTURE a hand-drawn platform architecture with red and blue marker notes, photo taped on
   COLOUR  whiteboard white, black marker, blue, red, green markers, three sticky-note colours
   TYPE    Figtree for titles and text, Caveat for the handwriting
   LAYOUT  name and intro left, the sketch right with the taped photo; stickies and index cards below */
:root{--bg:#fbfbf8;--ink:#1c1c1e;--mut:#5c5e66;--bl:#1f4fd1;--red:#e0352b;--gr:#1e9e5a;--sy:#ffe066;--sp:#ffadc0;--sb:#a8dcff;--frame:#c9ccd2}
body{font:17px/1.6 Figtree,system-ui,sans-serif;color:var(--ink);background:var(--bg) radial-gradient(1200px 500px at 80% 10%,#eef0f3 0,transparent 60%) no-repeat}
h1,h2,h3{line-height:1.05;letter-spacing:-.02em;margin:0 0 .45em;font-weight:800}
h2{font-size:clamp(34px,4.6vw,52px);text-wrap:balance}
h3{font-size:24px}
.hand{font-family:Caveat,"Comic Sans MS",cursive;font-weight:700}
.top{position:sticky;top:0;z-index:20;--menu-bg:#fbfbf8;--menu-line:6px solid var(--frame);--burger-r:10px;background:#fbfbf8ee;border-bottom:6px solid var(--frame);backdrop-filter:blur(6px)}
.brand::before{content:"";width:22px;height:22px;border-radius:50%;background:var(--red);box-shadow:inset -4px -4px 0 #0003}
.navcv{background:var(--ink);color:#fff;padding:8px 14px;border-radius:10px;text-decoration:none;font-weight:700}
.btn{display:inline-block;padding:12px 18px;border-radius:12px;background:var(--bl);color:#fff;font-weight:700;text-decoration:none;border:2px solid var(--bl)}
.btn.alt{background:#fff;color:var(--ink);border-color:var(--ink)}
.btn:hover{transform:rotate(-1.5deg)}
.txt{color:var(--bl);font-weight:700;text-underline-offset:4px;text-decoration-thickness:2px}
section{padding:clamp(56px,7vw,100px) 0}
.hero{padding:clamp(28px,4vw,56px) 0 clamp(40px,5vw,72px)}
.hg{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:28px 48px;align-items:center}
.hero h1{font-size:min(100px,12.6cqi);margin:10px 0 14px}
.status{font:700 26px/1 Caveat,cursive;color:var(--gr)}
.status::before{background:var(--gr)}
.tag{font-size:clamp(20px,2vw,24px);line-height:1.35;margin:0 0 14px;font-weight:600}
.intro{color:var(--mut);margin:0 0 24px;max-width:54ch}
.cta{display:flex;gap:12px;flex-wrap:wrap}
.board{position:relative;background:#fff;border:10px solid var(--frame);border-radius:12px;box-shadow:0 2px 0 #aeb2b9,0 18px 40px #0000001a;padding:12px}
.board::after{content:"";position:absolute;left:12%;right:12%;bottom:-26px;height:12px;background:#b9bdc4;border-radius:0 0 6px 6px}
.sk{width:100%;height:auto;display:block}
.sk path{fill:none;stroke-linecap:round;stroke-linejoin:round}
.sk .k{stroke:var(--ink);stroke-width:2.2}.sk .red{stroke:var(--red);stroke-width:3}.sk .blue{stroke:var(--bl);stroke-width:2.6}.sk .green{stroke:var(--gr);stroke-width:4}
.sk text{text-anchor:middle;font:700 22px Caveat,cursive;fill:var(--ink)}
.sk text.hand{text-anchor:start;font-size:24px;stroke:none}.sk text.red{fill:var(--red)}.sk text.blue{fill:var(--bl)}.sk text.green{fill:var(--gr)}
.tape{position:absolute;right:-18px;top:-34px;width:150px;padding:8px 8px 10px;background:#fff;box-shadow:0 6px 16px #0002;transform:rotate(6deg)}
.tape img{width:134px;height:134px}
.tape::before,.tape::after{content:"";position:absolute;width:64px;height:22px;background:#f3e3a4cc;top:-10px;left:-14px;transform:rotate(-30deg)}
.tape::after{left:auto;right:-14px;transform:rotate(30deg)}
.tnote{position:absolute;right:160px;top:-58px;font:700 24px/1.05 Caveat,cursive;color:var(--red);width:190px;text-align:right}
@media(max-width:960px){.hg{grid-template-columns:1fr}.tape{width:110px;right:4px;top:-30px}.tape img{width:94px;height:94px}.tnote{display:none}}
.figs li{background:#fff;border:2px solid var(--ink);border-radius:14px;padding:16px 18px;transform:rotate(-.6deg)}
.figs li:nth-child(even){transform:rotate(.7deg)}
.figs b{color:var(--bl)}.figs li:nth-child(2) b{color:var(--red)}.figs li:nth-child(3) b{color:var(--gr)}
.figs span{font-size:15px;color:var(--mut)}
.figwrap{margin-top:60px}
.sub{color:var(--mut);max-width:60ch;margin:0 0 30px}
.h2note{font:700 26px Caveat,cursive;color:var(--red);margin:-8px 0 20px}
.offers{gap:28px}
.offer{padding:28px 24px 26px;box-shadow:0 10px 18px #0000001f;transform:rotate(-1.2deg);background:var(--sy)}
.offer.fix{background:var(--sp);transform:rotate(1deg)}.offer.build{background:var(--sb);transform:rotate(-.4deg)}
.offer h3{font:700 34px/1 Caveat,cursive;margin-bottom:6px}
.offer .kick{font-weight:700;margin:0 0 8px}
.roles{gap:0}
.role{position:relative;padding:22px 0 26px 40px}
.role::before{content:"";position:absolute;left:8px;top:0;bottom:0;border-left:3px solid var(--ink);border-radius:2px}
.role::after{content:"";position:absolute;left:-2px;top:28px;width:20px;height:20px;border:3px solid var(--bl);border-radius:50%;background:var(--bg)}
.role:nth-child(2)::after{border-color:var(--red)}.role:nth-child(3)::after{border-color:var(--gr)}
.role .co{color:var(--bl)}.role .meta{margin:0;font:700 22px/1.1 Caveat,cursive;color:var(--red)}
.earlier{margin:16px 0 0 40px;font-size:15px;color:var(--mut);max-width:80ch}
.omango{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:40px;align-items:center;margin:0 0 40px;background:#fff;border:2px solid var(--ink);border-radius:18px;padding:clamp(20px,3vw,36px);position:relative}
.omango::before{content:"new!";position:absolute;top:-22px;left:24px;font:700 30px Caveat,cursive;color:var(--red);transform:rotate(-6deg)}
.omango h3{font-size:clamp(40px,5vw,58px)}
.om-label{display:flex;align-items:center;gap:10px;font-weight:700;margin:0 0 8px}
.om-shot{margin:0;transform:rotate(1.2deg)}.om-shot img{border-radius:10px;box-shadow:0 12px 24px #0002}
.om-shot figcaption{font:700 20px Caveat,cursive;color:var(--mut);margin-top:6px}
.stack{font-size:14px;color:var(--mut)}
@media(max-width:860px){.omango{grid-template-columns:1fr}}
.projs{gap:26px}
.proj{position:relative;background:#fff;border-radius:6px;padding:26px 20px 18px;box-shadow:0 8px 16px #0000001a;background-image:linear-gradient(transparent 46px,#e04f4f55 46px,#e04f4f55 48px,transparent 48px),repeating-linear-gradient(transparent 0 27px,#9fc4ee66 27px 28px);background-position:0 0,0 20px}
.proj::before{content:"";position:absolute;top:-10px;left:50%;width:22px;height:22px;margin-left:-11px;border-radius:50%;background:var(--red);box-shadow:inset -4px -4px 0 #0003}
.proj:nth-child(2)::before{background:var(--bl)}.proj:nth-child(3)::before{background:var(--gr)}.proj:nth-child(4)::before{background:#f2b705}
.proj .lab{font:700 22px/1.1 Caveat,cursive;color:var(--bl);margin:0 0 8px}
.mg{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:48px}
.steps{gap:12px 30px;margin-top:22px}
.steps li{position:relative;font:700 26px/1 Caveat,cursive;border:2.5px solid var(--ink);border-radius:46% 54% 50% 50%/60% 44% 56% 40%;padding:8px 16px}
.steps li:nth-child(3),.steps li:nth-child(6){border-color:var(--red);color:var(--red)}
.steps li:not(:last-child)::after{content:"→";position:absolute;right:-26px;top:6px;color:var(--bl)}
.skills dt{font:700 26px/1 Caveat,cursive;color:var(--bl)}
@media(max-width:860px){.mg{grid-template-columns:1fr}}
.contact .wrap{background:#fff;border:10px solid var(--frame);border-radius:14px;padding:clamp(24px,4vw,56px)}
.contact h2{font:700 clamp(52px,8vw,96px)/.95 Caveat,cursive;color:var(--bl)}
.cg{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:40px;align-items:center}
.clinks{list-style:none;padding:0;margin:0;display:grid;gap:12px}
.clinks a{display:block;padding:12px 16px;border:2.5px solid var(--ink);border-radius:255px 15px 225px 15px/15px 225px 15px 255px;color:var(--ink);text-decoration:none;font-weight:700}
.clinks a:hover{background:var(--sy)}
.foot a{color:inherit}.foot{padding:28px 0 44px;color:var(--mut);font-size:14px}
@media(max-width:760px){.cg{grid-template-columns:1fr}}
"""


# Polish layer (plans/2026-12-15-unslop-main-theme.yaml), on top of CSS. The Christmas edition gets it too.
POLISH = """
body{background:var(--bg)}
h1,h2,h3{font-weight:600}
h3{letter-spacing:0}
.brand::before,.proj::before{box-shadow:none}
.top{background:var(--bg);backdrop-filter:none}
.navcv,.btn{border-radius:8px;font-weight:500}
.navcv{padding:8px 16px}
.btn{padding:12px 16px;transition:background-color .15s,border-color .15s}
.btn:hover{transform:none;background:#17399c;border-color:#17399c}
.btn.alt:hover{background:var(--sy);border-color:var(--ink)}
.figs li,.proj{border-radius:12px}
.board,.omango,.contact .wrap{border-radius:16px}
.om-shot img{border-radius:12px}
.figs li{padding:16px}
.offer{padding:28px 24px 24px}
.projs{gap:24px}
.proj{padding:28px 20px 16px}
.role{padding:24px 0 24px 40px}
.steps{gap:12px 32px}
.foot{padding-bottom:48px}
.status{font:600 18px/1.2 Figtree,system-ui,sans-serif;color:var(--bl)}
.role .meta{font:500 15px/1.4 Figtree,system-ui,sans-serif;color:var(--mut)}
.proj .lab{font:600 15px/1.3 Figtree,system-ui,sans-serif}
.steps li{font:600 16px/1.2 Figtree,system-ui,sans-serif}
.steps li:nth-child(3),.steps li:nth-child(6){border-color:var(--ink);color:var(--ink)}
.skills dt{font:600 18px/1.2 Figtree,system-ui,sans-serif}
.contact h2{font:600 clamp(40px,6vw,64px)/1.05 Figtree,system-ui,sans-serif;color:var(--ink)}
.figs li:nth-child(2) b,.figs li:nth-child(3) b{color:var(--bl)}
.role:nth-child(2)::after,.role:nth-child(3)::after{border-color:var(--bl)}
.omango::before{content:"new";font-size:24px;color:var(--bl)}
"""


def render():
    o = C
    return head("family=Caveat:wght@600;700&family=Figtree:wght@400;600;700;800", CSS + POLISH, "whiteboard sketch") + f"""<body id="top">
{nav()}
<main id="main">
<section class="hero"><div class="wrap">
<div class="hg">
<div>
<p class="status">{e(o['status'])}</p>
<h1>{e(o['name'])}</h1>
<p class="tag">{e(o['role'])}. {e(o['tagline'])}</p>
<p class="intro">{e(o['intro'])}</p>
<div class="cta">{email('Email me', 'Hero email', 'btn')}{cv('Download CV', 'Hero CV', 'btn alt')}</div>
</div>
<div class="board">{sketch_svg()}
<figure class="tape"><img src="{A}/portrait.png" width="300" height="300" alt="Portrait of Arduino Di Giosia, deliberately rotated 90 degrees"><figcaption class="vh">{e(o['photo_note'])}</figcaption></figure>
<p class="tnote" aria-hidden="true">yes, sideways. on purpose ↘</p>
</div>
</div>
<div class="figwrap"><h2 class="vh">What I bring</h2>{figures()}</div>
</div></section>

<section id="work"><div class="wrap">
<h2>What I'm looking for</h2>
<p class="h2note">a challenge, not a title</p>
<p class="sub">I am spending this time on projects I never had room for, and I am open to the right next thing, in any of these shapes.</p>
{offers()}
</div></section>

<section id="experience" style="padding-top:0"><div class="wrap">
<h2>Experience</h2>
{roles()}
</div></section>

<section id="projects" style="padding-top:0"><div class="wrap">
<h2>On my desk right now</h2>
<p class="sub">Small projects, finally explored properly.</p>
{omango_block()}
{projects()}
</div></section>

<section id="method" style="padding-top:0"><div class="wrap mg">
<div>{ai_text()}</div>
<div><h2>Toolbox</h2>{skills()}</div>
</div></section>

<section id="contact" class="contact" style="padding-top:0"><div class="wrap cg">
<div><h2>Get in touch</h2><p class="sub">Role, collaboration or consulting. Bring the problem; I will bring a marker.</p></div>
{contact_links()}
</div></section>
</main>
<footer class="foot wrap">{e(o['name'])} · {e(o['location'])} · drawn in the open on GitHub · {LEGAL}</footer>
""" + tail()
