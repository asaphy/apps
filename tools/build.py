import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import APPS, UPDATED, EMAIL
OUT = sys.argv[1]
e = html.escape

def page(title, body, depth, desc=""):
    up = "../" * depth
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="stylesheet" href="{up}style.css">
</head>
<body>
<header class="top"><a class="home" href="{up}">Apps</a></header>
<main>
{body}
</main>
<footer><p>No accounts, no ads, no tracking. Questions? <a href="mailto:{EMAIL}">{EMAIL}</a></p></footer>
</body>
</html>
"""

def write(path, text):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w").write(text)

def mark(a):
    return f'<span class="mark" aria-hidden="true">{e(a["name"][0])}</span>'

cards = "\n".join(f"""<li class="card">
  {mark(a)}
  <div>
    <h2><a href="{a['slug']}/">{e(a['name'])}</a></h2>
    <p class="tag">{e(a['tagline'])}</p>
    <p>{e(a['blurb'])}</p>
    <p class="links"><a href="{a['slug']}/privacy/">Privacy</a> <a href="{a['slug']}/support/">Support</a></p>
  </div>
</li>""" for a in APPS)
write("index.html", page("Apps", f"""<h1>Small apps for everyday life</h1>
<p class="lead">Each one keeps your data on your own device. Coming soon to the App Store.</p>
<ul class="cards">
{cards}
</ul>""", 0, "iPhone apps that keep your data on your device."))

for a in APPS:
    s, n = a["slug"], e(a["name"])
    nav = f'<nav class="sub"><a href="../">{n}</a> <a href="../privacy/">Privacy</a> <a href="../support/">Support</a></nav>'
    write(f"{s}/index.html", page(a["store"], f"""<div class="hero">{mark(a)}<h1>{n}</h1></div>
<p class="tag big">{e(a['tagline'])}</p>
<p>{e(a['blurb'])}</p>
<p>Coming soon to the App Store.</p>
<p class="links"><a href="privacy/">Privacy policy</a> <a href="support/">Support</a></p>""", 1, a["tagline"]))
    secs = "\n".join(f"<h2>{e(h)}</h2>\n<p>{e(t)}</p>" for h, t in a["privacy"])
    write(f"{s}/privacy/index.html", page(f"Privacy policy · {a['name']}", f"""{nav}
<h1>{n} privacy policy</h1>
<p class="date">Last updated {a.get("updated", UPDATED)}</p>
{secs}
<h2>Changes and contact</h2>
<p>If this policy changes, the new version will be posted here with a new date. Questions: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>""", 2, f"How {a['name']} handles your data."))
    faq = "\n".join(f"<details><summary>{e(q)}</summary><p>{e(t)}</p></details>" for q, t in a["faq"])
    write(f"{s}/support/index.html", page(f"Support · {a['name']}", f"""{nav}
<h1>{n} support</h1>
<p>Still stuck after the answers below? Email <a href="mailto:{EMAIL}?subject={e(a['name'])}">{EMAIL}</a> and you'll hear back within a few days.</p>
{faq}""", 2, f"Help with {a['name']}."))

write("404.html", page("Page not found", '<h1>Page not found</h1><p><a href="/apps/">See all the apps</a></p>', 0))
