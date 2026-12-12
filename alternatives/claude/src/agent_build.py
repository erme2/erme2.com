# Builds the files that make erme2.com readable for search engines and AI agents, from the same content.py
# that feeds the themes: index.md (served for Accept: text/markdown), llms.txt, robots.txt, sitemap.xml,
# and the Markdown bodies of the /about/ and /privacy/ pages.
import os, datetime
from content import C

SITE = "https://erme2.com"
OUT = "site/agent"
os.makedirs(OUT, exist_ok=True)
TODAY = datetime.date.today().isoformat()


def profile_md():
    o = C["omango"]
    L = [f"# {C['name']}", "", f"{C['role']} in {C['location']}. {C['status']}.", "", C["tagline"], "", C["intro"], "",
         f"Contact: [{C['email']}](mailto:{C['email']}) · [CV (PDF)]({SITE}{C['cv']}) · [GitHub]({C['github']}) · [LinkedIn]({C['linkedin']})", "",
         "## Strengths", ""]
    L += [f"- **{t}.** {b}" for t, b in C["figures"]]
    L += ["", "## Ways we could work together", ""]
    L += [f"- **{x['title']}** ({x['kicker']}). {x['body']}" for x in C["offers"]]
    L += ["", "## Experience", ""]
    for r in C["roles"]:
        L += [f"### {r['title']}, {r['company']}", f"{r['dates']} · {r['where']}", ""] + [f"- {p}" for p in r["points"]] + [""]
    L += [C["earlier"], "", "## Projects", "", f"### {o['name']}", o["label"], "", o["body"], "", f"Stack: {o['stack']}. [Website]({o['site']}) · [Repository]({o['repo']})", ""]
    for p in C["projects"]:
        L += [f"### {p['name']}", p["label"], "", p["body"], "", f"Stack: {p['stack']}. [Repository]({p['href']})", ""]
    L += [f"## {C['ai']['title']}", "", C["ai"]["body"], "", "## Skills", ""]
    L += [f"- **{k}:** {v}" for k, v in C["skills"]]
    return "\n".join(L) + "\n"


def llms_txt():
    o = C["omango"]
    return f"""# {C['name']}

> {C['description']}

{C['name']} is a {C['role'].lower()} based in {C['location']}, open to a new role, a collaboration or a consulting engagement. Contact: {C['email']}.

## Profile

- [Full profile in Markdown]({SITE}/index.md): strengths, ways to work together, experience, projects and skills
- [About]({SITE}/about/): the same profile as a plain web page
- [CV (PDF)]({SITE}{C['cv']}): complete work history
- [Contact]({SITE}/#contact): email, LinkedIn and GitHub

## Projects

- [{o['name']}]({o['site']}): {o['label']}. Native Mac app built in Swift with AI writing the code
""" + "".join(f"- [{p['name']}]({p['href']}): {p['label']}\n" for p in C["projects"]) + f"""
## Optional

- [GitHub]({C['github']})
- [LinkedIn]({C['linkedin']})
- [Privacy]({SITE}/privacy/)
"""


def page(title, desc, body):
    return f'---\nlayout: ../layouts/Plain.astro\ntitle: "{title}"\ndescription: "{desc}"\n---\n\n{body}'


about = page(f"About {C['name']}", C["description"], f"# About {C['name']}\n\n" + profile_md().split("\n", 1)[1].lstrip())

privacy = page("Privacy", f"How {C['name']}'s website handles visitor data.", f"""# Privacy

This is the personal website of {C['name']}, a {C['role'].lower()} in {C['location']}. It has no accounts, forms or shop, and it does not sell or share visitor data.

## Analytics

The site uses [PostHog](https://posthog.com) to understand how visitors use it: pages viewed, links clicked, how far a page is scrolled, and anonymised session recordings with text inputs masked. PostHog stores a cookie or local-storage identifier to recognise a returning browser. The data is used only to improve this site.

## Hosting

The site is hosted by Hostinger and served through Cloudflare, which process standard request data (such as IP address and browser type) to deliver and protect the site.

## Email

If you email [{C['email']}](mailto:{C['email']}), your message and address are used only to reply to you.

## Your choices and contact

You can block cookies in your browser or use a tracker blocker, and the site still works. For any question about your data, or to ask for it to be deleted, write to [{C['email']}](mailto:{C['email']}).

Last updated: {TODAY}.
""")

robots = f"""# Search engines and AI agents are welcome to read this site.
User-agent: *
Allow: /
Disallow: /designs/

Sitemap: {SITE}/sitemap.xml
"""

urls = [("/", "1.0"), ("/about/", "0.8"), ("/privacy/", "0.3"), (C["cv"], "0.7"), ("/index.md", "0.5"), ("/llms.txt", "0.5")]
sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f"  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>\n" for u, p in urls) + "</urlset>\n"

for name, text in {"index.md": profile_md(), "llms.txt": llms_txt(), "about.md": about, "privacy.md": privacy,
                   "robots.txt": robots, "sitemap.xml": sitemap}.items():
    open(os.path.join(OUT, name), "w").write(text)
    print(name, len(text))
