import html, json
from content import C

A = "../assets"  # asset path from each design folder


def e(s):
    return html.escape(s, quote=True)


def a(href, text, event, label, cls="", ext=True):
    tgt = ' target="_blank" rel="noopener noreferrer"' if ext and href.startswith("http") else ""
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{e(href)}"{tgt} data-analytics-event="{event}" data-analytics-label="{e(label)}">{text}</a>'


def email(text=None, label="Email", cls=""):
    return a("mailto:" + C["email"], text or e(C["email"]), "contact_email_clicked", label, cls)


def cv(text="Download CV (PDF)", label="CV", cls=""):
    return a(C["cv"], text, "cv_download_clicked", label, cls)


def gh(text="GitHub", label="GitHub", cls=""):
    return a(C["github"], text, "outbound_github_clicked", label, cls)


def li(text="LinkedIn", label="LinkedIn", cls=""):
    return a(C["linkedin"], text, "outbound_linkedin_clicked", label, cls)


LEGAL = ('<a href="/about/">About</a> · <a href="/#contact">Contact</a> · '
         '<a href="/privacy/">Privacy</a>')


def jsonld():
    site = "https://erme2.com"
    person = {
        "@type": "Person", "@id": site + "/#person",
        "name": C["name"], "jobTitle": "Software Engineer", "url": site + "/",
        "email": "mailto:" + C["email"], "image": site + "/images/arduino-di-giosia.png",
        "address": {"@type": "PostalAddress", "addressLocality": "Nottingham", "addressCountry": "GB"},
        "sameAs": [C["github"], C["linkedin"]],
        "knowsAbout": ["Software engineering", "TypeScript", "PHP", "NestJS", "React", "Payments", "Platform reliability", "AI-assisted software delivery"],
    }
    org = {
        "@type": ["Organization", "ProfessionalService"], "@id": site + "/#service",
        "name": C["name"] + ", software engineering", "url": site + "/",
        "description": "Software engineering roles, collaborations and consulting: platform stability, payments and subscriptions, legacy PHP to TypeScript, AI-assisted delivery.",
        "logo": site + "/themes/icons/icon-512.png", "image": site + "/images/arduino-di-giosia.png",
        "email": C["email"], "founder": {"@id": site + "/#person"},
        "address": {"@type": "PostalAddress", "addressLocality": "Nottingham", "addressRegion": "England", "addressCountry": "GB"},
        "areaServed": ["GB", "Worldwide (remote)"],
        "contactPoint": {"@type": "ContactPoint", "contactType": "enquiries", "email": C["email"], "availableLanguage": ["English", "Italian"]},
        "sameAs": [C["github"], C["linkedin"]],
        "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": o["title"], "description": o["body"]}} for o in C["offers"]],
    }
    om = C["omango"]
    app = {"@type": "SoftwareApplication", "name": om["name"], "url": om["site"], "operatingSystem": "macOS",
           "applicationCategory": "UtilitiesApplication", "description": om["body"], "author": {"@id": site + "/#person"},
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "GBP"}}
    page = {"@type": "ProfilePage", "@id": site + "/#page", "url": site + "/", "name": C["title"],
            "description": C["description"], "mainEntity": {"@id": site + "/#person"}, "isPartOf": {"@id": site + "/#website"}}
    web = {"@type": "WebSite", "@id": site + "/#website", "url": site + "/", "name": C["name"], "inLanguage": "en-GB",
           "publisher": {"@id": site + "/#person"}}
    d = {"@context": "https://schema.org", "@graph": [person, org, page, web, app]}
    return '<script type="application/ld+json">' + json.dumps(d) + "</script>"


def head(fonts, css, design):
    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(C['title'])}</title>
<meta name="claude:search" content="A personal website proposal for a software engineer, in the {design} direction. Visitors read a profile, ways to work together, career history, personal software projects and contact links. One of four design alternatives.">
<meta name="description" content="{e(C['description'])}">
<meta name="robots" content="noindex">
<link rel="canonical" href="https://erme2.com/">
<meta property="og:type" content="profile">
<meta property="og:title" content="{e(C['name'])} | Software Engineer">
<meta property="og:description" content="{e(C['description'])}">
<meta property="og:image" content="https://erme2.com/images/arduino-di-giosia.png">
<link href="../fonts/fonts.css" rel="stylesheet">
<link rel="icon" href="../icons/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="../icons/favicon-32.png"><link rel="apple-touch-icon" href="../icons/apple-touch-icon.png"><link rel="manifest" href="../icons/site.webmanifest">
{jsonld()}
<style>
{BASE}
{css}
</style>
</head>
"""

BASE = """*{box-sizing:border-box;min-width:0}
html{scroll-behavior:smooth;scroll-padding-top:76px;-webkit-text-size-adjust:100%}
body{margin:0;overflow-x:clip}
img{max-width:100%;height:auto;display:block}
.wrap{width:min(1200px,100% - 2*max(4vw,16px));margin-inline:auto}
.vh{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.skip{position:absolute;left:-999px;top:8px;z-index:99;padding:10px 14px;background:#fff;color:#000}
.skip:focus{left:8px}
a:focus-visible,button:focus-visible{outline:3px solid currentColor;outline-offset:3px}
.nav{display:flex;align-items:center;gap:20px;min-height:64px;flex-wrap:wrap}
.nav .brand{font-weight:700;text-decoration:none;color:inherit;margin-right:auto;display:flex;align-items:center;gap:10px}
.nav ul{display:flex;gap:4px 20px;list-style:none;margin:0;padding:0;flex-wrap:wrap}
.nav ul a{color:inherit;text-decoration:none}
.nav ul a:hover{text-decoration:underline;text-underline-offset:4px}
.burger{display:none}
@media(max-width:820px){
.nav{gap:12px}
.burger{display:inline-flex;flex-direction:column;justify-content:center;gap:5px;width:40px;height:38px;padding:0 10px;border:1.5px solid currentColor;border-radius:var(--burger-r,8px);background:none;color:inherit;cursor:pointer}
.burger span{display:block;height:2px;background:currentColor;border-radius:2px;transition:transform .25s,opacity .2s}
.nav.open .burger span:nth-child(1){transform:translateY(7px) rotate(45deg)}.nav.open .burger span:nth-child(2){opacity:0}.nav.open .burger span:nth-child(3){transform:translateY(-7px) rotate(-45deg)}
.nav ul{display:none;position:absolute;left:0;right:0;top:100%;flex-direction:column;gap:0;padding:6px max(4vw,16px) 14px;background:var(--menu-bg,#fff);color:var(--menu-fg,inherit);border-bottom:var(--menu-line,1px solid #0002);box-shadow:0 12px 24px #0000001f}
.nav.open ul{display:flex}
.nav ul li+li{border-top:1px solid color-mix(in srgb,currentColor 15%,transparent)}
.nav ul a{display:block;padding:13px 2px;font-size:17px}
}
@media(max-width:820px) and (prefers-reduced-motion:reduce){.burger span{transition:none}}
.status{display:inline-flex;align-items:center;gap:8px}
.status::before{content:"";width:9px;height:9px;border-radius:50%;background:currentColor;box-shadow:0 0 0 4px color-mix(in srgb,currentColor 25%,transparent)}
.figs{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));gap:20px;margin:0;padding:0;list-style:none}
.figs{grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr))}
.figs b{display:block;font-size:clamp(24px,2.4vw,30px);line-height:1.1;letter-spacing:-.01em;margin-bottom:8px}
.offers{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:20px}
.roles{display:grid;gap:0}
.role summary{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,240px) 34px;gap:6px 32px;align-items:center;padding:18px 0;cursor:pointer;list-style:none}
.role summary::-webkit-details-marker{display:none}
.role summary:focus-visible{outline:3px solid currentColor;outline-offset:4px}
.role h3{margin:0}
.role summary:hover h3{text-decoration:underline;text-underline-offset:5px;text-decoration-thickness:2px}
.role .meta{margin:0}
.chev{width:34px;height:34px;border:1.5px solid currentColor;border-radius:50%;display:grid;place-items:center;transition:transform .25s}
.chev::before{content:"";width:9px;height:9px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:translateY(-2px) rotate(45deg)}
.role[open] .chev{transform:rotate(180deg)}
.role ul{margin:0;padding:0 0 22px 1.1em;max-width:82ch}
.role li{margin:0 0 6px}
@media(max-width:720px){.role summary{grid-template-columns:minmax(0,1fr) 34px}.role .meta{grid-row:2;grid-column:1}.chev{grid-row:1/3;grid-column:2}}
.projs{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr));gap:20px}
.links{display:flex;flex-wrap:wrap;gap:10px 18px}
.skills{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,210px),1fr));gap:20px;margin:0}
.skills dt{font-weight:700;margin-bottom:4px}.skills dd{margin:0}
.steps{display:flex;flex-wrap:wrap;gap:8px;list-style:none;padding:0;margin:0}
.portrait-note{font-size:14px}
*:has(> h1){container-type:inline-size}
h1{white-space:nowrap}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
"""


def nav(extra_cls="", brand_html=None):
    items = [("work", "Work with me"), ("experience", "Experience"), ("projects", "Projects"), ("method", "Method"), ("contact", "Contact")]
    lis = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in items)
    b = brand_html or e(C["name"])
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="top {extra_cls}"><nav class="nav wrap" aria-label="Primary">
<a class="brand" href="#top">{b}</a><ul id="navlist">{lis}</ul>{cv('CV', 'Nav CV', 'navcv')}<button class="burger" type="button" aria-expanded="false" aria-controls="navlist" aria-label="Menu"><span></span><span></span><span></span></button></nav></header>"""


def figures(cls="figs"):
    return f'<ul class="{cls}">' + "".join(
        f"<li><b>{e(n)}</b><span>{e(t)}</span></li>" for n, t in C["figures"]
    ) + "</ul>"


def offers(card_cls="offer"):
    return '<div class="offers">' + "".join(
        f'<article class="{card_cls} {o["key"]}"><h3>{e(o["title"])}</h3><p class="kick">{e(o["kicker"])}</p><p>{e(o["body"])}</p></article>'
        for o in C["offers"]
    ) + "</div>"


def roles(cls="role"):
    # One expandable panel per job: native <details>, so each opens and closes on its own,
    # works without JavaScript and keeps the bullets in the page for search engines.
    out = '<div class="roles">'
    for r in C["roles"]:
        pts = "".join(f"<li>{e(p)}</li>" for p in r["points"])
        out += (f'<details class="{cls}"><summary><h3>{e(r["title"])}<br><span class="co">{e(r["company"])}</span></h3>'
                f'<p class="meta"><time>{e(r["dates"])}</time><br>{e(r["where"])}</p><span class="chev" aria-hidden="true"></span></summary>'
                f'<ul>{pts}</ul></details>')
    return out + f'</div><p class="earlier">{e(C["earlier"])}</p>'


def omango_block(cls="omango", img="copying"):
    o = C["omango"]
    return f"""<article class="{cls}">
<div class="om-text"><p class="om-label"><img src="{A}/omango-mark.png" alt="" width="40" height="36"> {e(o['label'])}</p>
<h3>{e(o['name'])}</h3><p>{e(o['body'])}</p><p class="stack">{e(o['stack'])}</p>
<p class="links">{a(o['site'], 'Visit omango.erme2.com', 'project_site_clicked', 'Omango site', 'btn')}{a(o['repo'], 'View repository', 'project_repository_clicked', 'Omango', 'txt')}</p></div>
<figure class="om-shot"><img src="{A}/omango-{img}.png" width="1600" height="1280" loading="lazy" alt="Omango window copying originals from a Photos library to an external disk, with progress and Copy, Verify, Complete steps"><figcaption>Omango design reference, sample values</figcaption></figure>
</article>"""


def projects(card_cls="proj"):
    out = '<div class="projs">'
    for p in C["projects"]:
        demo = a(p["demo"], "Live demo", "pane_demo_clicked", p["name"], "txt") if p.get("demo") else ""
        out += f'<article class="{card_cls}"><h3>{e(p["name"])}</h3><p class="lab">{e(p["label"])}</p><p>{e(p["body"])}</p><p class="stack">{e(p["stack"])}</p><p class="links">{a(p["href"], "Repository", "project_repository_clicked", p["name"], "txt")}{demo}</p></article>'
    return out + "</div>"


def ai_text():
    ai = C["ai"]
    steps = "".join(f"<li>{e(s)}</li>" for s in ai["steps"])
    return f'<h2>{e(ai["title"])}</h2><p>{e(ai["body"])}</p><ol class="steps" aria-label="Delivery steps">{steps}</ol>'


def skills():
    return '<dl class="skills">' + "".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in C["skills"]) + "</dl>"


def contact_links(cls="clinks"):
    return f"""<ul class="{cls}">
<li>{email(label='Contact email')}</li><li>{li('linkedin.com/in/arduinodigiosia', 'Contact LinkedIn')}</li>
<li>{gh('github.com/erme2', 'Contact GitHub')}</li><li>{cv('Download CV (PDF)', 'Contact CV')}</li></ul>"""


def tail():
    # Same lightweight hooks as the live site; PostHog itself is wired in Astro.
    return """<script>{
// Mobile menu: the burger opens the section list under the top bar; a link, Escape or a click elsewhere closes it.
const nav = document.querySelector('.nav'), burger = nav && nav.querySelector('.burger');
if (burger) {
  const set = (open) => { nav.classList.toggle('open', open); burger.setAttribute('aria-expanded', open); burger.setAttribute('aria-label', open ? 'Close menu' : 'Menu'); };
  burger.addEventListener('click', () => set(!nav.classList.contains('open')));
  nav.querySelectorAll('ul a').forEach((l) => l.addEventListener('click', () => set(false)));
  document.addEventListener('keydown', (ev) => { if (ev.key === 'Escape' && nav.classList.contains('open')) { set(false); burger.focus(); } });
  document.addEventListener('click', (ev) => { if (!nav.contains(ev.target)) set(false); });
}
// Accordion: 0.5s slide down on open, 0.3s slide up on close; each panel independent; off with reduced motion.
const still = matchMedia('(prefers-reduced-motion: reduce)');
document.querySelectorAll('details.role').forEach((d) => {
  const s = d.querySelector('summary'), b = s && s.nextElementSibling;
  if (!b) return;
  let anim = null, closing = false;
  s.addEventListener('click', (ev) => {
    if (still.matches) return;
    ev.preventDefault();
    const from = d.open ? b.getBoundingClientRect().height : 0;
    if (anim) anim.cancel();
    b.style.overflow = 'hidden';
    if (!d.open || closing) {
      closing = false;
      d.open = true;
      anim = b.animate([{ height: from + 'px', opacity: from ? 1 : 0 }, { height: b.scrollHeight + 'px', opacity: 1 }], { duration: 500, easing: 'cubic-bezier(.2,.7,.2,1)' });
    } else {
      closing = true;
      anim = b.animate([{ height: from + 'px', opacity: 1 }, { height: '0px', opacity: 0 }], { duration: 300, easing: 'ease-in' });
    }
    anim.onfinish = () => { if (closing) { d.open = false; closing = false; } b.style.overflow = ''; anim = null; };
  });
});
}</script>
<script>{document.querySelectorAll('a[data-analytics-event]').forEach(l=>l.addEventListener('click',()=>{const p=window.posthog;if(p&&p.capture)p.capture(l.dataset.analyticsEvent,{label:l.dataset.analyticsLabel})}))}</script>
</body></html>"""
