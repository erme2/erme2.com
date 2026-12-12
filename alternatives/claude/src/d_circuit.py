from common import *
import math

S = [7]


def rnd():
    S[0] = S[0] * 16807 % 2147483647
    return S[0] / 2147483647


def board_svg():
    S[0] = 7
    W, H, cx, cy, ch = 600, 540, 300, 270, 210
    g, comps = [], []
    pins = 9
    pitch = ch / (pins + 1)
    for side in range(4):
        for i in range(pins):
            t = -ch / 2 + pitch * (i + 1)
            # start at pin tip, direction outward
            if side == 0: x, y, dx, dy = cx + t, cy - ch / 2 - 14, 0, -1
            elif side == 1: x, y, dx, dy = cx + ch / 2 + 14, cy + t, 1, 0
            elif side == 2: x, y, dx, dy = cx - t, cy + ch / 2 + 14, 0, 1
            else: x, y, dx, dy = cx - ch / 2 - 14, cy - t, -1, 0
            p = [(x, y)]
            l1 = 12 + rnd() * 50
            x, y = x + dx * l1, y + dy * l1
            p.append((x, y))
            # 45 degree bend toward the side's outer half
            s = -1 if i < pins / 2 else 1
            l2 = 10 + rnd() * 40
            bx, by = (s * l2, 0) if dx == 0 else (0, s * l2)
            x, y = x + dx * l2 + bx, y + dy * l2 + by
            p.append((x, y))
            l3 = 90 + rnd() * 260
            x, y = x + dx * l3, y + dy * l3
            x, y = max(-40, min(W + 40, x)), max(-40, min(H + 40, y))
            p.append((x, y))
            d = " ".join(f"{a:.1f},{b:.1f}" for a, b in p)
            g.append(f'<polyline class="tr" points="{d}"/>')
            if 0 < x < W and 0 < y < H:
                g.append(f'<circle class="via" cx="{x:.1f}" cy="{y:.1f}" r="5"/>')
            if rnd() < .28:
                mx, my = p[2][0] + dx * l3 * .45, p[2][1] + dy * l3 * .45
                rot = 90 if dx == 0 else 0
                comps.append((mx, my, rot))
    # chip pins
    for side in range(4):
        for i in range(pins):
            t = -ch / 2 + pitch * (i + 1)
            if side % 2 == 0:
                yy = cy - ch / 2 - 14 if side == 0 else cy + ch / 2
                g.append(f'<rect class="pin" x="{cx+t-3:.1f}" y="{yy:.1f}" width="6" height="14"/>')
            else:
                xx = cx + ch / 2 if side == 1 else cx - ch / 2 - 14
                g.append(f'<rect class="pin" x="{xx:.1f}" y="{cy+t-3:.1f}" width="14" height="6"/>')
    for n, (x, y, r) in enumerate(comps):
        lbl = ("R" if n % 3 else "C") + str(n + 1)
        g.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({r})"><rect class="smd" x="-11" y="-6" width="22" height="12" rx="1.5"/><rect class="pad" x="-11" y="-6" width="6" height="12"/><rect class="pad" x="5" y="-6" width="6" height="12"/></g><text class="silk sm" x="{x+14:.1f}" y="{y-9:.1f}">{lbl}</text>')
    # mounting holes + board outline
    for hx, hy in [(26, 26), (W - 26, 26), (26, H - 26), (W - 26, H - 26)]:
        g.append(f'<circle class="hole" cx="{hx}" cy="{hy}" r="11"/><circle cx="{hx}" cy="{hy}" r="5" fill="#000"/>')
    chip = f'''<rect class="chip" x="{cx-ch/2}" y="{cy-ch/2}" width="{ch}" height="{ch}" rx="6"/>
<circle cx="{cx-ch/2+16}" cy="{cy-ch/2+16}" r="5" fill="#2a2d2c"/>
<clipPath id="cp"><rect x="{cx-62}" y="{cy-74}" width="124" height="124" rx="4"/></clipPath>
<image href="{A}/portrait.png" x="{cx-62}" y="{cy-74}" width="124" height="124" clip-path="url(#cp)"><title>Portrait of Arduino Di Giosia, deliberately rotated 90 degrees</title></image>
<text class="silk chipt" x="{cx}" y="{cy+74}">ARDUINO</text><text class="silk sm" x="{cx}" y="{cy+90}" text-anchor="middle">U1 · rev 2026.12</text>'''
    led = f'<g class="led"><rect x="{W-118}" y="78" width="20" height="12" rx="2" fill="#3a0d0b"/><circle class="glow" cx="{W-108}" cy="84" r="9"/></g><text class="silk sm" x="{W-92}" y="88">D1 READY</text>'
    return f'''<svg class="pcb" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid meet" role="img" aria-labelledby="pt"><title id="pt">A black circuit board whose central chip carries Arduino's portrait and the name ARDUINO, with gold traces running out to components</title>
<defs><radialGradient id="lg"><stop offset="0" stop-color="#ffb3ad"/><stop offset=".35" stop-color="#ff3b30"/><stop offset="1" stop-color="#ff3b3000"/></radialGradient></defs>
{"".join(g)}{chip}{led}</svg>'''


CSS = """/* VOICE   precise and a little cheeky: the man named Arduino, as a circuit board
   IDEA    a matte black PCB: silkscreen labels, gold traces, a status LED
   PICTURE the board, with U1 the chip holding the sideways portrait
   COLOUR  matte black board, gold copper, white silkscreen, red LED, cyan accent
   TYPE    IBM Plex Sans for titles and text, IBM Plex Mono only for silkscreen
   LAYOUT  title in the board's quiet corner, board fills the right; sections are silkscreened blocks */
:root{--bg:#0f1211;--bg2:#151918;--ink:#ecebe4;--mut:#a9aca4;--gold:#d4a64a;--tr:#2b312e;--red:#ff3b30;--cy:#45d0ff}
body{font:17px/1.6 "IBM Plex Sans",system-ui,sans-serif;background:var(--bg);color:var(--ink)}
h1,h2,h3{line-height:1.05;letter-spacing:-.02em;margin:0 0 .45em;font-weight:600}
h2{font-size:clamp(32px,4.4vw,50px);text-wrap:balance}
h3{font-size:24px}
.mono,.ref{font-family:"IBM Plex Mono",ui-monospace,monospace}
.top{position:sticky;top:0;z-index:20;--menu-bg:#0f1211;--menu-line:1px solid #ffffff1f;--burger-r:4px;background:#0f1211ee;border-bottom:1px solid #ffffff1f;backdrop-filter:blur(6px)}
.brand::before{content:"U1";font:500 12px "IBM Plex Mono",monospace;color:var(--bg);background:var(--gold);padding:2px 5px;border-radius:2px}
.navcv{color:var(--bg);background:var(--gold);padding:8px 14px;border-radius:4px;text-decoration:none;font-weight:600}
.btn{display:inline-block;padding:12px 18px;border-radius:4px;background:var(--gold);color:#16130b;font-weight:600;text-decoration:none;border:1.5px solid var(--gold)}
.btn.alt{background:transparent;color:var(--ink);border-color:#ffffff55}
.btn:hover{background:var(--cy);border-color:var(--cy);color:#06222e}
.txt{color:var(--gold);font-weight:600;text-underline-offset:4px}.txt:hover{color:var(--cy)}
section{padding:clamp(56px,7vw,100px) 0}
.hero{padding:0;position:relative;overflow:hidden;border-bottom:1px solid #ffffff1f}
.hg{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);min-height:min(92svh,780px);align-items:center;gap:20px}
.htext{padding:56px 0}
.hero h1{font-size:min(96px,12.7cqi);margin:14px 0 16px}
.status{color:var(--ink);font-weight:500}
.status::before{background:var(--red);box-shadow:0 0 12px var(--red),0 0 0 4px #ff3b3033;animation:blink 2.4s infinite}
@keyframes blink{50%{opacity:.35}}
.tag{font-size:clamp(20px,2vw,24px);line-height:1.35;margin:0 0 14px}
.intro{color:var(--mut);margin:0 0 24px;max-width:56ch}
.cta{display:flex;gap:12px;flex-wrap:wrap}
.pnote{display:flex;gap:10px;margin-top:26px;font-size:14px;color:var(--mut);max-width:46ch}
.pnote .ref{color:var(--gold);flex:none}
.pcb{width:100%;height:100%;min-height:520px;display:block}
.pcb .tr{fill:none;stroke:var(--gold);stroke-width:3;stroke-linejoin:round;stroke-linecap:round;opacity:.9}
.pcb .via{fill:var(--bg);stroke:var(--gold);stroke-width:3}
.pcb .pin{fill:#c9cdd0}
.pcb .chip{fill:#1d2120;stroke:#3a403d;stroke-width:2}
.pcb .smd{fill:#222}.pcb .pad{fill:#cfd2cf}
.pcb .hole{fill:none;stroke:var(--gold);stroke-width:4}
.pcb .silk{fill:var(--ink);font:500 13px "IBM Plex Mono",monospace}
.pcb .chipt{font-size:22px;font-weight:600;text-anchor:middle;letter-spacing:.06em}
.pcb .glow{fill:url(#lg);animation:blink 2.4s infinite}
.pcb image{transition:transform .6s}
@media(max-width:900px){.hg{grid-template-columns:1fr;min-height:0}.htext{padding:40px 0 0}.pcb{min-height:0;height:auto;max-height:520px}}
.figrow{border-top:1px solid #ffffff1f;background:var(--bg2)}
.figs{gap:0}.figs li{padding:24px 20px 28px;border-right:1px solid #ffffff1f}
.figs li:first-child{padding-left:0}.figs li:last-child{border:0}
.figs b{color:var(--gold)}.figs span{font-size:15px;color:var(--mut)}
@media(max-width:900px){.figs li{border-right:0;border-bottom:1px solid #ffffff1f;padding-left:0}}
.blk{position:relative;border:1.5px solid #ecebe455;border-radius:10px;padding:clamp(24px,4vw,48px)}
.blk>.ref{position:absolute;top:-11px;left:24px;background:var(--bg);padding:0 8px;font-size:13px;color:var(--gold)}
.blk::before,.blk::after{content:"";position:absolute;width:14px;height:14px;border:3px solid var(--gold);border-radius:50%;top:12px;right:12px}
.blk::after{top:auto;bottom:12px}
.sub{color:var(--mut);max-width:60ch;margin:0 0 28px}
.offer{background:var(--bg2);border:1px solid #ffffff22;border-radius:8px;padding:22px;position:relative}
.offer::before{content:"";position:absolute;left:22px;top:-1px;width:48px;height:3px;background:var(--gold)}
.offer.fix::before{background:var(--cy)}.offer.build::before{background:var(--red)}
.offer .kick{color:var(--mut);font-size:15px;margin:-6px 0 8px}
.role{padding-top:22px;border-top:1px solid #ffffff22}
.role .co{color:var(--gold)}.role .meta{margin:0;color:var(--mut);font-size:15px;font-family:"IBM Plex Mono",monospace;font-size:13px}
.role li::marker{color:var(--gold)}
.earlier{margin-top:26px;font-size:15px;color:var(--mut);max-width:80ch}
.omango{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:40px;align-items:center;margin:0 0 36px}
.omango h3{font-size:clamp(40px,5vw,58px)}
.om-label{display:flex;align-items:center;gap:10px;color:var(--gold);font-weight:500;margin:0 0 8px}
.om-shot{margin:0;padding:12px;background:#000;border-radius:14px;border:1px solid #ffffff22}
.om-shot img{border-radius:8px}
.om-shot figcaption{font-size:13px;color:var(--mut);margin-top:8px}
.stack{font:13px "IBM Plex Mono",monospace;color:var(--mut)}
@media(max-width:860px){.omango{grid-template-columns:1fr}}
.proj{background:var(--bg2);border:1px solid #ffffff22;border-radius:8px;padding:20px}
.proj .lab{color:var(--gold);margin:-6px 0 8px;font-weight:500}
.mg{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:48px}
.steps{gap:0;margin-top:22px}
.steps li{padding:8px 14px;border:1.5px solid var(--gold);color:var(--gold);font:500 14px "IBM Plex Mono",monospace;margin:0 18px 10px 0;position:relative}
.steps li:not(:last-child)::after{content:"";position:absolute;right:-20px;top:50%;width:18px;border-top:3px solid var(--gold)}
.steps li:nth-child(3),.steps li:nth-child(6){color:var(--cy);border-color:var(--cy)}
.skills dt{color:var(--gold)}
@media(max-width:860px){.mg{grid-template-columns:1fr}}
.contact h2{font-size:clamp(40px,6vw,72px);max-width:15ch}
.cg{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:40px;align-items:center}
.clinks{list-style:none;padding:0;margin:0;display:grid;gap:10px}
.clinks a{display:flex;align-items:center;gap:12px;padding:14px 16px;border:1px solid #ffffff33;border-radius:6px;color:var(--ink);text-decoration:none;font-weight:500}
.clinks a::before{content:"";width:12px;height:12px;border-radius:50%;border:3px solid var(--gold)}
.clinks a:hover{border-color:var(--cy)}.clinks a:hover::before{border-color:var(--cy);background:var(--cy)}
.foot a{color:inherit}.foot{padding:24px 0 40px;color:var(--mut);font:13px "IBM Plex Mono",monospace}
@media(max-width:760px){.cg{grid-template-columns:1fr}}
"""


def render():
    o = C
    return head("family=IBM+Plex+Mono:wght@500;600&family=IBM+Plex+Sans:wght@400;500;600", CSS, "circuit board") + f"""<body id="top">
{nav()}
<main id="main">
<section class="hero"><div class="wrap hg">
<div class="htext">
<p class="status">{e(o['status'])}</p>
<h1>{e(o['name'])}</h1>
<p class="tag">{e(o['role'])}. {e(o['tagline'])}</p>
<p class="intro">{e(o['intro'])}</p>
<div class="cta">{email('Email me', 'Hero email', 'btn')}{cv('Download CV', 'Hero CV', 'btn alt')}{li('LinkedIn', 'Hero LinkedIn', 'btn alt')}</div>
<p class="pnote"><span class="ref">U1 note</span><span>{e(o['photo_note'])} And yes, the chip shares my name.</span></p>
</div>
<div>{board_svg()}</div>
</div>
<div class="figrow"><div class="wrap"><h2 class="vh">What I bring</h2>{figures()}</div></div>
</section>

<section id="work"><div class="wrap blk"><span class="ref">J1 · next challenge</span>
<h2>Looking for a challenge, not a title</h2>
<p class="sub">Any of these shapes can fit. What matters is a problem worth solving.</p>
{offers()}
</div></section>

<section id="experience" style="padding-top:0"><div class="wrap blk"><span class="ref">J2 · experience</span>
<h2>Experience</h2>
{roles()}
</div></section>

<section id="projects" style="padding-top:0"><div class="wrap blk"><span class="ref">J3 · side projects</span>
<h2>Small projects I finally have time for</h2>
<p class="sub">Built to explore ideas properly, and to keep my hands in the code.</p>
{omango_block()}
{projects()}
</div></section>

<section id="method" style="padding-top:0"><div class="wrap blk mg"><span class="ref">J4 · method</span>
<div>{ai_text()}</div>
<div><h2>Toolbox</h2>{skills()}</div>
</div></section>

<section id="contact" style="padding-top:0"><div class="wrap blk cg"><span class="ref">J5 · contact</span>
<div><p class="status">{e(o['status'])}</p><h2>Plug me into the next problem.</h2><p class="sub">Role, collaboration or consulting. Tell me what you are building or what is breaking.</p></div>
{contact_links()}
</div></section>
</main>
<footer class="foot wrap">{e(o['name'])} · {e(o['location'])} · board rev 2026.12 · {LEGAL}</footer>
""" + tail()
