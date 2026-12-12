from common import *

ME, AI = 135, 340  # lane centre lines


def node(kind, cx, cy, label, w=130, h=52, cls=""):
    lines = label.split("|")
    ty = cy - (len(lines) - 1) * 9 + 5
    txt = "".join(f'<tspan x="{cx}" y="{ty + i*18}">{t}</tspan>' for i, t in enumerate(lines))
    if kind == "term":
        sh = f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="{h/2}"/>'
    elif kind == "dec":
        sh = f'<polygon points="{cx},{cy-h/2} {cx+w/2},{cy} {cx},{cy+h/2} {cx-w/2},{cy}"/>'
    else:
        sh = f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="6"/>'
    return f'<g class="n {kind} {cls}">{sh}<text>{txt}</text></g>'


def arr(x, y, d):
    p = {"r": f"{x},{y} {x-9},{y-5} {x-9},{y+5}", "d": f"{x},{y} {x-5},{y-9} {x+5},{y-9}", "u": f"{x},{y} {x-5},{y+9} {x+5},{y+9}"}[d]
    return f'<polygon class="ah" points="{p}"/>'


def flow_svg():
    main = f"M60 {ME} H430 V{AI} H600 V{ME} H740 V{AI} H1010 V{ME} H1185"
    packets = "".join(
        f'<circle class="pk p{i}" r="6"><animateMotion dur="9s" begin="{i*3}s" repeatCount="indefinite" rotate="auto"><mpath href="#mainp"/></animateMotion></circle>'
        for i in range(3))
    edges = f'''<path id="mainp" class="edge" d="{main}"/>
<path class="edge loop" d="M430 87 V48 H270 V105"/>{arr(270,109,'d')}
<path class="edge loop" d="M900 388 V424 H740 V370"/>{arr(740,366,'u')}
{arr(205,ME,'r')}{arr(355,ME,'r')}{arr(430,314,'d')}{arr(600,182,'u')}{arr(740,314,'d')}{arr(822,AI,'r')}{arr(1010,161,'u')}{arr(1078,ME,'r')}'''
    nodes = "".join([
        node("term", 120, ME, "A problem", 120),
        node("proc", 270, ME, "Understand it", 130),
        node("dec", 430, ME, "Obvious|answer?", 150, 96),
        node("proc", 430, AI, "Draft a plan", 140, 52, "ai"),
        node("dec", 600, ME, "Approve?", 128, 92),
        node("proc", 740, AI, "Build", 120, 52, "ai"),
        node("dec", 900, AI, "Tests|pass?", 140, 96, "ai"),
        node("proc", 1010, ME, "Review", 120),
        node("term", 1130, ME, "Ship", 100),
    ])
    labels = f'''<text class="lb" x="350" y="40">yes: look again</text><text class="lb" x="442" y="218">no</text>
<text class="lb" x="612" y="230">approved</text><text class="lb" x="760" y="440">fix</text><text class="lb" x="958" y="330">pass</text>'''
    lanes = f'''<rect class="lane me" x="0" y="20" width="1200" height="225"/><rect class="lane ai" x="0" y="245" width="1200" height="205"/>
<text class="ln" transform="translate(26 {ME}) rotate(-90)">Me</text><text class="ln" transform="translate(26 {AI}) rotate(-90)">AI agents</text>'''
    return f'''<svg class="fc" viewBox="0 10 1200 450" role="img" aria-labelledby="fct"><title id="fct">Swimlane flowchart: I take a problem, understand it, question the obvious answer, then AI agents draft a plan, I approve, agents build and test, I review and ship</title>
{lanes}{edges}{packets}{nodes}{labels}</svg>'''


CSS = """/* VOICE   confident, clear, a bit of wit; an engineer explaining how he works
   IDEA    a whiteboard-tool flowchart with swimlanes: the page is the process
   PICTURE swimlane flowchart, me and AI agents, data packets moving through it
   COLOUR  white with dot grid, ink, flowchart yellow, cobalt, coral, lilac
   TYPE    Space Grotesk titles, Inter text
   LAYOUT  title row across the top, the flowchart full width beneath; sections hang off a connector */
:root{--bg:#fff;--ink:#14161f;--mut:#555b6e;--y:#ffd23f;--b:#2f5bea;--c:#ff6b57;--l:#c4b5ff;--dot:#d9dce6}
body{font:17px/1.6 Inter,system-ui,sans-serif;background:var(--bg);color:var(--ink);background-image:radial-gradient(var(--dot) 1.2px,transparent 1.3px);background-size:22px 22px}
h1,h2,h3{font-family:"Space Grotesk",system-ui,sans-serif;line-height:1.05;letter-spacing:-.02em;margin:0 0 .45em}
h2{font-size:clamp(32px,4.4vw,50px);text-wrap:balance}
h3{font-size:24px}
.top{position:sticky;top:0;z-index:20;--menu-bg:#fff;--menu-line:2px solid var(--ink);--burger-r:999px;background:#fffffff0;border-bottom:2px solid var(--ink)}
.brand::before{content:"";width:14px;height:14px;background:var(--c);border-radius:50%;box-shadow:18px 0 0 var(--y),36px 0 0 var(--b);margin-right:44px}
.navcv{background:var(--ink);color:#fff;padding:8px 14px;border-radius:999px;text-decoration:none;font-weight:600}
.btn{display:inline-block;padding:13px 20px;border:2px solid var(--ink);border-radius:999px;background:var(--y);color:var(--ink);font-weight:700;text-decoration:none;box-shadow:3px 3px 0 var(--ink)}
.btn.alt{background:#fff}
.btn:hover{transform:translate(-1px,-1px);box-shadow:5px 5px 0 var(--ink)}
.txt{color:var(--b);font-weight:600;text-underline-offset:4px}
section{padding:clamp(56px,7vw,100px) 0}
.hero{padding:clamp(32px,5vw,64px) 0 clamp(36px,5vw,64px)}
.hrow{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr) auto;gap:24px 40px;align-items:end}
.hrow>div:first-child{grid-column:1/-1}
.hero h1{font-size:min(112px,12.5cqi);margin:10px 0 0}
.status{font-weight:600;color:#c4302a;background:#fff;border:2px solid var(--ink);border-radius:999px;padding:4px 14px 4px 12px}
.tag{font:500 clamp(20px,2vw,24px)/1.3 "Space Grotesk",sans-serif;margin:0 0 12px}
.intro{margin:0 0 20px;color:var(--mut)}
.cta{display:flex;gap:12px;flex-wrap:wrap}
.me{position:relative;width:170px;padding:10px;background:#fff;border:2px solid var(--ink);border-radius:14px;box-shadow:5px 5px 0 var(--l)}
.me img{width:148px;height:148px;border-radius:8px}
.me figcaption{font:600 14px/1.3 "Space Grotesk",sans-serif;margin-top:8px}
.me figcaption span{display:block;font:400 13px Inter,sans-serif;color:var(--mut)}
.chart{margin-top:clamp(28px,4vw,48px);overflow-x:auto;border:2px solid var(--ink);border-radius:16px;background:#fff;box-shadow:6px 6px 0 var(--ink)}
.fc{display:block;width:100%;min-width:880px;height:auto}
.fc .lane.me{fill:#fff}.fc .lane.ai{fill:#f3efff}
.fc .ln{font:600 15px "Space Grotesk",sans-serif;fill:var(--mut);text-anchor:middle}
.fc .edge{fill:none;stroke:var(--ink);stroke-width:2.2}.fc .loop{stroke-dasharray:6 5}
.fc .ah{fill:var(--ink)}
.fc .n rect,.fc .n polygon{stroke:var(--ink);stroke-width:2.2}
.fc .term rect{fill:var(--c)}.fc .proc rect{fill:var(--b)}.fc .dec polygon{fill:var(--y)}.fc .ai rect{fill:var(--l)}
.fc .n text{font:600 15px "Space Grotesk",sans-serif;text-anchor:middle;fill:var(--ink)}
.fc .proc:not(.ai) text{fill:#fff}
.fc .lb{font:500 14px Inter,sans-serif;fill:var(--mut)}
.fc .pk{fill:var(--ink);stroke:#fff;stroke-width:2}.fc .p1{fill:var(--c)}.fc .p2{fill:var(--b)}
.figbar{margin-top:28px}
.figs li{border-left:4px solid var(--y);padding-left:16px}.figs li:nth-child(2){border-color:var(--c)}.figs li:nth-child(3){border-color:var(--b)}.figs li:nth-child(4){border-color:var(--l)}
.figs b{font-family:"Space Grotesk",sans-serif}.figs span{font-size:15px;color:var(--mut)}
@media(max-width:900px){.hrow{grid-template-columns:1fr}.me{order:-1;transform:rotate(-2deg);display:flex;gap:14px;align-items:center;width:auto;max-width:360px}.me img{width:96px;height:96px;flex:none}.me figcaption{margin:0}}
.hang h2{display:inline-block;background:#fff;border:2px solid var(--ink);border-radius:12px;padding:10px 20px;position:relative;box-shadow:4px 4px 0 var(--ink)}
.hang h2::before{content:"";position:absolute;left:32px;top:-58px;height:56px;border-left:2.2px solid var(--ink)}
.hang h2::after{content:"";position:absolute;left:27px;top:-11px;border:6px solid transparent;border-top:9px solid var(--ink)}
.hang h2.plain{box-shadow:none;border:0;padding:0;background:none}.hang h2.plain::before,.hang h2.plain::after{display:none}
.sub{max-width:60ch;color:var(--mut);margin:0 0 28px}
.decide{position:relative;height:150px;margin-bottom:6px}
.decide svg{position:absolute;inset:0;width:100%;height:100%}
.decide svg path{fill:none;stroke:var(--ink);stroke-width:2.2;vector-effect:non-scaling-stroke}
.dia{position:absolute;left:50%;top:6px;width:96px;height:96px;margin-left:-48px;background:var(--y);border:2.2px solid var(--ink);transform:rotate(45deg)}
.dia span{position:absolute;inset:0;display:grid;place-items:center;transform:rotate(-45deg);font:700 14px/1.15 "Space Grotesk",sans-serif;text-align:center}
@media(max-width:860px){.decide{display:none}}
.offer{background:#fff;border:2.2px solid var(--ink);border-radius:14px;padding:22px 22px 18px;border-top-width:12px}
.offer.lead{border-top-color:var(--b)}.offer.fix{border-top-color:var(--c)}.offer.build{border-top-color:var(--l)}
.offer .kick{font-weight:600;color:var(--mut);margin:-6px 0 8px;font-size:15px}
.roles{gap:0;position:relative}
.role{position:relative;padding:24px 0 24px 36px;border-left:2.2px solid var(--ink);margin-left:10px}
.role::before{content:"";position:absolute;left:-12px;top:30px;width:20px;height:20px;background:var(--b);border:2.2px solid var(--ink);border-radius:5px}
.role:nth-child(2)::before{background:var(--y);transform:rotate(45deg)}.role:nth-child(3)::before{background:var(--c);border-radius:50%}
.role .co{color:var(--b)}.role .meta{margin:0;color:var(--mut);font-size:15px}
.earlier{margin:18px 0 0 46px;font-size:15px;color:var(--mut);max-width:80ch}
.omango{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:40px;align-items:center;background:#fff;border:2.2px solid var(--ink);border-radius:18px;padding:clamp(20px,3vw,40px);box-shadow:8px 8px 0 var(--c);margin:8px 0 36px}
.omango h3{font-size:clamp(40px,5vw,58px)}
.om-label{display:flex;align-items:center;gap:10px;font-weight:600;margin:0 0 8px}
.om-shot{margin:0}.om-shot img{border-radius:12px;border:2px solid var(--ink)}
.om-shot figcaption{font-size:13px;color:var(--mut);margin-top:8px}
.stack{font-size:14px;color:var(--mut)}
@media(max-width:860px){.omango{grid-template-columns:1fr}}
.proj{background:#fff;border:2.2px solid var(--ink);border-radius:14px;padding:20px}
.proj .lab{font-weight:600;color:var(--b);margin:-6px 0 8px}
.mgrid{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:48px}
.steps{gap:12px 28px;margin-top:22px}
.steps li{position:relative;background:var(--l);border:2.2px solid var(--ink);border-radius:8px;padding:8px 14px;font-weight:600}
.steps li:nth-child(odd){background:#fff}.steps li:nth-child(3),.steps li:nth-child(6){background:var(--y);border-radius:2px}
.steps li:not(:last-child)::after{content:"";position:absolute;right:-24px;top:50%;width:18px;border-top:2.2px solid var(--ink)}
.skills dt{font-family:"Space Grotesk",sans-serif;font-size:19px}
@media(max-width:860px){.mgrid{grid-template-columns:1fr}}
.contact{background:var(--ink);color:#fff;background-image:radial-gradient(#ffffff22 1.2px,transparent 1.3px)}
.contact h2{font-size:clamp(40px,6vw,72px);max-width:15ch}
.cg{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:40px;align-items:center}
.end{display:inline-block;background:var(--c);color:var(--ink);border:2px solid #fff;border-radius:999px;padding:6px 18px;font-weight:700;margin-bottom:18px}
.clinks{list-style:none;padding:0;margin:0;display:grid;gap:12px}
.clinks a{display:block;background:#fff;color:var(--ink);border-radius:999px;padding:13px 22px;font-weight:600;text-decoration:none;border:2px solid #fff}
.clinks li:nth-child(1) a{background:var(--y)}.clinks a:hover{background:var(--l)}
.foot a{color:inherit}.foot{padding:22px 0;font-size:14px;color:var(--mut)}
@media(max-width:760px){.cg{grid-template-columns:1fr}}
"""


def render():
    o = C
    return head("family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700", CSS, "flowchart") + f"""<body id="top">
{nav()}
<main id="main">
<section class="hero"><div class="wrap">
<div class="hrow">
<div><span class="status">{e(o['status'])}</span><h1>{e(o['name'])}</h1></div>
<div><p class="tag">{e(o['role'])}. {e(o['tagline'])}</p><p class="intro">{e(o['intro'])}</p>
<div class="cta">{email('Email me', 'Hero email', 'btn')}{cv('Download CV', 'Hero CV', 'btn alt')}{gh('GitHub', 'Hero GitHub', 'btn alt')}</div></div>
<figure class="me"><img src="{A}/portrait.png" width="300" height="300" alt="Portrait of Arduino Di Giosia, deliberately rotated 90 degrees"><figcaption>The human in the loop<span>{e(o['photo_note'])}</span></figcaption></figure>
</div>
<div class="chart" tabindex="0" aria-label="How I work, as a flowchart">{flow_svg()}</div>
<div class="figbar"><h2 class="vh">What I bring</h2>{figures()}</div>
</div></section>

<section id="work" class="hang"><div class="wrap">
<h2>What's the next challenge?</h2>
<p class="sub">I am looking for an interesting problem more than a job title. It could arrive in any of these shapes.</p>
<div class="decide" aria-hidden="true"><div class="dia"><span>Which<br>shape?</span></div>
<svg viewBox="0 0 100 100" preserveAspectRatio="none"><path d="M50 72 V86 H16.5 V100 M50 86 H83.5 V100 M50 72 V100"/></svg></div>
{offers()}
</div></section>

<section id="experience" class="hang"><div class="wrap">
<h2>Experience</h2>
{roles()}
</div></section>

<section id="projects" class="hang"><div class="wrap">
<h2>Small projects, finally</h2>
<p class="sub">The things I never had time to explore. Now I do.</p>
{omango_block()}
{projects()}
</div></section>

<section id="method" class="hang"><div class="wrap mgrid">
<div>{ai_text()}</div>
<div><h2 class="plain">Toolbox</h2>{skills()}</div>
</div></section>

<section id="contact" class="contact"><div class="wrap cg">
<div><span class="end">End: start something</span><h2>Send me the challenge.</h2><p>Role, collaboration or consulting. Tell me what you are building or what is breaking, and I will reply.</p></div>
{contact_links()}
</div></section>
</main>
<footer class="foot wrap">{e(o['name'])} · {e(o['location'])} · Built in the open on GitHub · {LEGAL}</footer>
""" + tail()
