#!/usr/bin/env python3
"""Generate single-page homepage mockups for prospects.

Run: python3 mockups/_build/build.py
Every link that would lead to another page points at PORTFOLIO (these are demos).
"""
import html, json, os, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PORTFOLIO = os.environ.get("PORTFOLIO_URL", "https://portfolio-smoky-two-iui7nu9sed.vercel.app")
DATA = json.loads((Path(__file__).parent / "sites.json").read_text())

e = html.escape


def a(label, cls="", href=None, extra=""):
    href = href or PORTFOLIO
    return f'<a class="{cls}" href="{e(href)}" {extra}>{label}</a>'


def stars(r):
    full = int(float(r) + 0.25)
    return "★" * full + "☆" * (5 - full)


def img(src, alt, w, h, cls="", lazy=True):
    return (f'<img class="{cls}" src="{e(src)}" alt="{e(alt)}" width="{w}" height="{h}"'
            f'{" loading=\"lazy\"" if lazy else " fetchpriority=\"high\""} decoding="async">')


def page(s):
    t = s["theme"]
    nav = "".join(f"<li>{a(e(n))}</li>" for n in s["nav"])
    hero = s["hero"]
    h_main, h_sub = hero["photo"], hero.get("photo2")
    cta = s["cta"]
    phone = s.get("phone")
    tel = f'tel:{phone["tel"]}' if phone else None

    secondary = (a(e(hero["secondary"]), "btn btn-ghost", tel) if hero.get("secondary_tel") and tel
                 else a(e(hero["secondary"]), "btn btn-ghost"))

    proof_items = "".join(
        f'<figure class="quote"><blockquote>“{e(q["text"])}”</blockquote>'
        f'<figcaption>{e(q["who"])}</figcaption></figure>' for q in s["reviews"])

    def card(c):
        ph = (f'<div class="card-photo">{img(c["photo"]["src"], c["photo"]["alt"], c["photo"]["w"], c["photo"]["h"])}</div>'
              if c.get("photo") else "")
        tag = f'<span class="tag">{e(c["tag"])}</span>' if c.get("tag") else ""
        return (f'<article class="card">{ph}<div class="card-body">{tag}<h3>{e(c["title"])}</h3>'
                f'<p>{e(c["text"])}</p></div></article>')

    cards = "".join(card(c).replace('<div class="card-body">', f'<div class="card-body"><span class="num">{i+1:02d}</span>', 1) for i, c in enumerate(s["offers"]["items"]))

    pricing = ""
    if s.get("pricing"):
        p = s["pricing"]
        rows = "".join(
            f'<div class="price{" price-hl" if it.get("hl") else ""}"><p class="price-name">{e(it["name"])}</p>'
            f'<p class="price-amt">{e(it["amount"])}</p><p class="price-note">{e(it["note"])}</p>'
            f'{a(e(it["cta"]), "btn " + ("btn-primary" if it.get("hl") else "btn-ghost"))}</div>'
            for it in p["items"])
        pricing = (f'<section class="section" id="pricing"><div class="wrap"><div class="section-head">'
                   f'<p class="eyebrow">{e(p["eyebrow"])}</p><h2>{e(p["title"])}</h2><p class="lead">{e(p["lead"])}</p></div>'
                   f'<div class="prices">{rows}</div></div></section>')

    hours = "".join(f"<tr><th>{e(d)}</th><td>{e(h)}</td></tr>" for d, h in s["visit"]["hours"])
    v = s["visit"]
    vphoto = v.get("photo")
    visit_photo = (f'<div class="visit-photo frame">{img(vphoto["src"], vphoto["alt"], vphoto["w"], vphoto["h"])}</div>'
                   if vphoto else "")
    phone_line = (f'<p><span class="lbl">Phone</span><a href="{tel}">{e(phone["display"])}</a></p>' if phone else "")
    extra_line = "".join(f'<p><span class="lbl">{e(k)}</span>{e(val)}</p>' for k, val in v.get("extra", []))

    logo = (f'<img src="{e(s["logo"]["src"])}" alt="{e(s["name"])} logo" width="{s["logo"]["w"]}" height="{s["logo"]["h"]}" class="logo-img">'
            if s.get("logo") else "")
    brand = f'{logo}<span class="wordmark">{e(s["wordmark"])}</span>'

    sub_photo = (f'<div class="hero-photo-2 frame">{img(h_sub["src"], h_sub["alt"], h_sub["w"], h_sub["h"], lazy=False)}</div>'
                 if h_sub else "")

    credits = f'<p class="credit">{e(s["credit"])}</p>' if s.get("credit") else ""

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(s["title"])}</title>
<meta name="description" content="{e(s["description"])}">
<meta name="robots" content="noindex">
<meta property="og:title" content="{e(s["title"])}">
<meta property="og:description" content="{e(s["description"])}">
<meta property="og:image" content="{e(h_main["src"])}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{t["fonts"]}&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../_shared/base.css">
<style>
:root {{
  --bg: {t["bg"]}; --surface: {t["surface"]}; --ink: {t["ink"]}; --muted: {t["muted"]};
  --line: {t["line"]}; --accent: {t["accent"]}; --accent-ink: {t["accent_ink"]};
  --display: {t["display"]}; --body: {t["body"]}; --display-weight: {t.get("display_weight", 600)};
  --display-case: {t.get("display_case", "none")}; --display-track: {t.get("display_track", "-0.02em")};
}}
</style>
</head>
<body>
<div class="ribbon"><div class="wrap">Homepage concept for {e(s["name"])} by Adonai Romero · {a("See more work →")}</div></div>
<header class="site-header">
  <div class="wrap header-row">
    {a(brand, "brand")}
    <nav aria-label="Main"><ul class="nav">{nav}</ul></nav>
    {a(e(s.get("cta_short", cta)), "btn btn-primary btn-sm")}
  </div>
</header>
<main>
<section class="hero"><div class="hero-bg" aria-hidden="true"></div>
  <div class="wrap hero-grid{' hero-wide' if h_main['w'] > h_main['h'] * 1.2 else ''}">
    <div class="hero-copy">
      <p class="eyebrow">{e(hero["eyebrow"])}</p>
      <h1{' class="h1-long"' if len(hero["h1"]) > 40 else ''}>{hero["h1"]}</h1>
      <p class="lead">{e(hero["sub"])}</p>
      <div class="cta-row">{a(e(cta), "btn btn-primary")}{secondary}</div>
      <p class="meta"><span class="dot" aria-hidden="true"></span>{e(hero["meta"])}</p>
    </div>
    <div class="hero-art">
      <div class="hero-plate" aria-hidden="true"></div>
      <div class="hero-photo frame">{img(h_main["src"], h_main["alt"], h_main["w"], h_main["h"], lazy=False)}</div>
      {sub_photo}
      <div class="float-card float-rating"><span class="fc-score">{e(s["rating"]["score"])}</span><span class="fc-body"><span class="stars" aria-hidden="true">{stars(s["rating"]["score"])}</span><span class="fc-sub">{e(s["rating"]["count"])} Google reviews</span></span></div>
    </div>
  </div>
</section>

<section class="proof" aria-label="What customers say">
  <div class="wrap proof-grid">
    <div class="proof-score"><p class="big-score">{e(s["rating"]["score"])}</p><p class="stars" aria-hidden="true">{stars(s["rating"]["score"])}</p><p class="proof-head">{e(s["rating"]["count"])} reviews on Google</p></div>
    <div class="quotes">{proof_items}</div>
  </div>
</section>

<section class="section" id="offer">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">{e(s["offers"]["eyebrow"])}</p><h2>{e(s["offers"]["title"])}</h2><p class="lead">{e(s["offers"]["lead"])}</p></div>
    <div class="cards cards-{len(s["offers"]["items"])}">{cards}</div>
    <div class="center">{a(e(s["offers"]["cta"]), "btn btn-primary")}</div>
  </div>
</section>
{pricing}
<section class="section visit" id="visit">
  <div class="wrap visit-grid">
    <div>
      <p class="eyebrow">{e(v["eyebrow"])}</p>
      <h2>{e(v["title"])}</h2>
      <div class="visit-info panel">
        <p><span class="lbl">{e(v.get("address_label", "Address"))}</span>{e(v["address"])}</p>
        {phone_line}{extra_line}
      </div>
      <table class="hours"><caption>Hours</caption><tbody>{hours}</tbody></table>
      <div class="cta-row">{a("Get directions", "btn btn-primary")}{a(e(cta), "btn btn-ghost")}</div>
    </div>
    {visit_photo}
  </div>
</section>

<section class="band"><div class="band-glow" aria-hidden="true"></div>
  <div class="wrap band-row">
    <h2>{e(s["band"]["title"])}</h2>
    <div class="cta-row">{a(e(cta), "btn btn-light")}{a(e(s["band"]["secondary"]), "btn btn-outline-light", tel if s["band"].get("secondary_tel") else None)}</div>
  </div>
</section>
</main>
<footer class="site-footer">
  <div class="wrap footer-row">
    <div><p class="wordmark">{e(s["wordmark"])}</p><p>{e(v["address"])}</p>{f'<p><a href="{tel}">{e(phone["display"])}</a></p>' if phone else ""}</div>
    <ul class="footer-links">{nav}</ul>
    <div class="footer-note"><p>Concept homepage designed by {a("Adonai Romero")}.</p>{credits}</div>
  </div>
</footer>
<div class="sticky-cta">{a(e(cta), "btn btn-primary")}</div>
</body>
</html>
"""


def main():
    # The four live mockups are now hand-built, one-off designs (each slug's index.html).
    # This template is kept only as a fallback; it will not overwrite them unless FORCE=1.
    if os.environ.get("FORCE") != "1":
        print("Pages are hand-built now. Set FORCE=1 to regenerate from the old shared template.")
        return
    for s in DATA:
        out = ROOT / s["slug"]
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(page(s))
        print("built", s["slug"])


if __name__ == "__main__":
    main()
