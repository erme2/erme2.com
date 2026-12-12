# Christmas edition of the whiteboard theme: same page and content, with seasonal marker doodles.
# Fairy lights along the top bar, light snowfall, a Santa hat on the taped photo, a tree drawn on the
# whiteboard ("code freeze"), festive sticky notes. Animations stop for visitors who prefer reduced motion.
import d_whiteboard
from d_whiteboard import line, label, S

XCSS = """
/* CHRISTMAS EDITION  same whiteboard, seasonal markers: red, pine green and gold; lights, snow, a hat */
:root{--red:#c8102e;--gr:#16794a;--gold:#d4a017;--sy:#ffe9a8;--sp:#ffc2c9;--sb:#c9ecd6}
.top{border-bottom-color:#d9dce1}
.lights{position:absolute;left:0;right:0;bottom:-20px;height:26px;pointer-events:none;overflow:hidden}
.lights svg{display:block;width:100%;height:26px}
.lights .wire{fill:none;stroke:#3b4a3f;stroke-width:1.6}
.lights circle{filter:drop-shadow(0 0 3px currentColor);animation:twinkle 2.4s ease-in-out infinite}
.lights circle:nth-of-type(3n){animation-delay:.8s}.lights circle:nth-of-type(3n+1){animation-delay:1.6s}
@keyframes twinkle{0%,100%{opacity:1}50%{opacity:.45}}
.snow{position:fixed;inset:-100vh 0 0;height:200vh;z-index:30;pointer-events:none;opacity:.8;
background-image:radial-gradient(3px 3px at 20px 30px,#fff 50%,transparent 51%),radial-gradient(2px 2px at 140px 90px,#fff 50%,transparent 51%),
radial-gradient(3px 3px at 260px 170px,#fff 50%,transparent 51%),radial-gradient(2px 2px at 340px 40px,#fff 50%,transparent 51%),
radial-gradient(2.5px 2.5px at 80px 220px,#fff 50%,transparent 51%),radial-gradient(2px 2px at 200px 280px,#fff 50%,transparent 51%);
background-size:380px 320px;filter:drop-shadow(0 0 1px #9aa7b8);animation:snow 26s linear infinite}
@keyframes snow{to{transform:translateY(50%)}}
.hat{position:absolute;right:-60px;top:22px;width:96px;transform:rotate(96deg);pointer-events:none}
@media(max-width:960px){.hat{width:66px;right:-42px;top:12px}}
.sk .pine{stroke:var(--gr);stroke-width:3}.sk .gold{stroke:var(--gold);stroke-width:3}
.sk circle.bauble{stroke:none}.sk text.gold{fill:var(--gold)}
.offer{background:var(--sy)}.offer.fix{background:var(--sp)}.offer.build{background:var(--sb)}
.omango::before{content:"new for Xmas!"}
.proj:nth-child(4)::before{background:var(--gold)}
.figs li:first-child b{color:var(--red)}.figs li:nth-child(2) b{color:var(--gr)}.figs li:nth-child(3) b{color:#9c6f00}
.xmas-note{font:700 26px/1.1 Caveat,cursive;color:var(--red);margin:0 0 4px}
@media(prefers-reduced-motion:reduce){.snow{display:none}.lights circle{animation:none}}
"""


def lights_svg(n=28):
    cols = ["#c8102e", "#16794a", "#d4a017", "#1f4fd1"]
    w = 1200
    out = ['<path class="wire" d="M0 6 ' + " ".join(f"Q{(i + .5) * w / n:.0f} 16 {(i + 1) * w / n:.0f} 6" for i in range(n)) + '"/>']
    for i in range(n):
        x = (i + .5) * w / n
        out.append(f'<circle cx="{x:.0f}" cy="16" r="5" fill="{cols[i % 4]}"/>')
    return f'<div class="lights" aria-hidden="true"><svg viewBox="0 0 {w} 26" preserveAspectRatio="none">{"".join(out)}</svg></div>'


HAT = """<svg class="hat" viewBox="0 0 120 100" aria-hidden="true">
<path d="M14 74 C30 30 62 8 92 14 C104 17 110 34 108 50 C96 40 84 38 72 44 C60 52 50 64 46 76 Z" fill="#c8102e" stroke="#1c1c1e" stroke-width="2.4" stroke-linejoin="round"/>
<path d="M8 74 C30 66 54 66 76 76 C78 84 74 92 70 94 C50 86 28 86 10 92 C4 88 4 80 8 74 Z" fill="#fff" stroke="#1c1c1e" stroke-width="2.4" stroke-linejoin="round"/>
<circle cx="110" cy="54" r="10" fill="#fff" stroke="#1c1c1e" stroke-width="2.4"/>
</svg>"""


def tree_svg():
    """A small marker-drawn tree in the free gap between "S3 archive" and "Postgres", with baubles and a star."""
    S[0] = 29
    g = []
    cx, top = 197, 268
    for y0, half, y1 in ((top + 10, 13, 30), (top + 26, 19, 50), (top + 44, 25, 72)):
        g.append(line(cx, y0 - 10, cx - half, top + y1, "pine", .9) + line(cx, y0 - 10, cx + half, top + y1, "pine", .9)
                 + line(cx - half, top + y1, cx + half, top + y1, "pine", .9))
    g.append(line(cx - 5, top + 72, cx - 5, top + 84, "k", .6) + line(cx + 5, top + 72, cx + 5, top + 84, "k", .6) + line(cx - 5, top + 84, cx + 5, top + 84, "k", .6))
    g.append(f'<path class="gold" d="M{cx} {top - 14} l3 7 l8 1 l-6 5 l2 8 l-7 -4 l-7 4 l2 -8 l-6 -5 l8 -1 z"/>')
    for bx, by, col in ((cx - 5, top + 22, "#c8102e"), (cx + 9, top + 40, "#1f4fd1"), (cx - 13, top + 58, "#d4a017"), (cx + 14, top + 64, "#c8102e"), (cx, top + 50, "#d4a017")):
        g.append(f'<circle class="bauble" cx="{bx}" cy="{by}" r="3.6" fill="{col}"/>')
    g.append(label(176, 472, "code freeze till Jan ❄", "hand red"))
    return "".join(g)


def render():
    html = d_whiteboard.render()
    html = html.replace("</style>", XCSS + "</style>", 1)
    # lights hang from the bottom edge of the sticky top bar; snow falls over everything, clicks pass through
    html = html.replace('</nav></header>', '</nav>' + lights_svg() + '</header>\n<div class="snow" aria-hidden="true"></div>', 1)
    # tree in the sketch, hat on the photo
    html = html.replace('</svg>\n<figure class="tape">', tree_svg() + '</svg>\n<figure class="tape">', 1)
    html = html.replace('<figure class="tape">', '<figure class="tape">' + HAT, 1)
    html = html.replace('<p class="status">', '<p class="xmas-note">Merry Christmas! 🎄</p>\n<p class="status">', 1)
    html = html.replace("Let's sketch it together →", "Let's sketch 2027 together →", 1)
    html = html.replace("· drawn in the open on GitHub ·", "· drawn in the open on GitHub · Merry Christmas and a happy 2027 ·", 1)
    return html
