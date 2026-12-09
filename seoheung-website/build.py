#!/usr/bin/env python3
"""서흥유화 홈페이지 정적 사이트 생성기 (한국어 / English / 中文).

사용법:
  python3 build.py            -> site/          (실제 게시용)
  python3 build.py --staging  -> site-staging/  (shoiler.co.kr/test 미리보기, 검색 제외, 시안 띠 표시)

고칠 곳: data/lang_ko.py, lang_en.py, lang_zh.py (화면 문구, 회사 정보, 연혁, 제품표, 고민별 가이드)
한국어는 루트(/), 영어는 /en/, 중국어는 /zh/ 에 만들어집니다.
새한실리켐 사이트(sscc-website)와 같은 구조이며 base.css를 공유합니다.
"""
import html
import importlib
import json
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "data"))

STAGING = "--staging" in sys.argv or "--3d" in sys.argv
HERO3D = "--3d" in sys.argv  # 메인 상단 three.js 3D 비교판
OUT = os.path.join(ROOT, "site-3d" if HERO3D else "site-staging" if STAGING else "site")
DOMAIN = "https://www.shoiler.co.kr/"
E = html.escape
LANGS = [("ko", ""), ("en", "en/"), ("zh", "zh/")]
LANG_LABEL = {"ko": "KR", "en": "EN", "zh": "中文"}
HTML_LANG = {"ko": "ko", "en": "en", "zh": "zh-Hans"}
FONTS = {"ko": "Noto+Sans+KR:wght@400;500;700", "en": "Noto+Sans:wght@400;500;700", "zh": "Noto+Sans+SC:wght@400;500;700"}


class Ctx:
    def __init__(self, lang, sub):
        self.lang, self.sub = lang, sub
        self.P = "../" if sub else ""
        self.T = importlib.import_module(f"lang_{lang}").T


def page(c, fname, title, body, desc, active=None):
    T, P, C = c.T, c.P, c.T["company"]
    nav = "".join(
        f'<a href="{h}"{" class=on aria-current=page" if h == active else ""}>{E(t)}</a>' for h, t in T["nav"])
    langs = "".join(
        f'<a href="{P}{sub}{fname}" hreflang="{HTML_LANG[l]}"{" class=on" if l == c.lang else ""}>{LANG_LABEL[l]}</a>'
        for l, sub in LANGS)
    alts = "".join(
        f'<link rel="alternate" hreflang="{HTML_LANG[l]}" href="{DOMAIN}{sub}{"" if fname == "index.html" else fname}">'
        for l, sub in LANGS)
    # 중국에서는 Google Fonts가 막히므로 중문은 시스템 글꼴만 사용
    font = "" if c.lang == "zh" else (
        '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        f'<link href="https://fonts.googleapis.com/css2?family={FONTS[c.lang]}&display=swap" rel="stylesheet">')
    banner = f'<div class="draft">{E(T["draft"])}</div>' if STAGING else ""
    return f"""<!doctype html>
<html lang="{HTML_LANG[c.lang]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">{'<meta name="robots" content="noindex, nofollow">' if STAGING else ''}
{alts}
<meta property="og:site_name" content="{E(T['site'])}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:type" content="website">
<link rel="icon" href="{P}assets/favicon.svg" type="image/svg+xml">
{font}
<link rel="stylesheet" href="{P}assets/base.css">
<link rel="stylesheet" href="{P}assets/seoheung.css">
</head>
<body class="lang-{c.lang}">
{banner}
<header class="top">
  <div class="wrap bar">
    <a class="logo" href="index.html" aria-label="{E(T['site'])}"><span class="mark">SH</span><span><b>{E(C['short'])}</b><small>DIE CASTING LUBRICANTS</small></span></a>
    <button class="menu" aria-label="Menu" aria-expanded="false" onclick="document.body.classList.toggle('open');this.setAttribute('aria-expanded',document.body.classList.contains('open'))">{E(T['menu'])}</button>
    <nav class="nav">{nav}<span class="lang">{langs}</span></nav>
  </div>
</header>
<main>
{body}
</main>
<footer class="foot">
  <div class="wrap fgrid">
    <div><b>{E(C["name"])}</b><br>{E(C["name2"])}</div>
    <div>{E(C["addr"])}<br>Tel {E(C["tel"])} · Fax {E(C["fax"])}<br><a href="mailto:{C["email"]}">{C["email"]}</a><br><span class="small">{E(C["bizno"])}</span></div>
    <div class="small">© 2026 {E(C["name2"])} All rights reserved.</div>
  </div>
</footer>
</body>
</html>
"""


def cta(c):
    T = c.T
    return f"""<section class="cta"><div class="wrap ctain">
<div><h2>{E(T['cta_h'])}</h2><p>{E(T['cta_p'])}</p></div>
<div class="ctabtn"><a class="btn" href="contact.html">{E(T['cta_btn'])}</a><a class="btn ghost" href="tel:{T['company']['tel_link']}">{T['company']['tel']}</a></div>
</div></section>"""


def phead(eyebrow, h1, lead=""):
    lead = f'<p class="lead">{lead}</p>' if lead else ""
    return f'<section class="phead sh"><div class="wrap"><p class="eyebrow">{E(eyebrow)}</p><h1>{E(h1)}</h1>{lead}</div></section>'


def ticks(items):
    return '<ul class="ticks">' + "".join(f"<li>{E(i)}</li>" for i in items) + "</ul>"


def shot_svg():
    """다이캐스팅 샷 구간(금형·슬리브·플런저 팁)과 서흥 제품이 쓰이는 위치를 그린 그림."""
    return """<svg class="shot" viewBox="0 0 640 260" role="img" aria-labelledby="shotT">
<title id="shotT">die casting shot end</title>
<rect x="20" y="40" width="150" height="180" rx="6" class="s-die"/><rect x="170" y="40" width="150" height="180" rx="6" class="s-die"/>
<path d="M120 90 h100 v80 h-100 z" class="s-cav"/>
<rect x="300" y="150" width="250" height="44" rx="4" class="s-sleeve"/>
<rect x="320" y="156" width="70" height="32" class="s-metal"/>
<rect x="390" y="154" width="22" height="36" rx="3" class="s-tip"/><rect x="412" y="166" width="190" height="12" class="s-rod"/>
<g class="s-spray"><path d="M95 20 l20 60 M115 20 l0 60 M135 20 l-20 60"/></g>
<g class="s-drop"><circle cx="401" cy="140" r="5"/><circle cx="418" cy="132" r="4"/></g>
<text x="20" y="252" class="s-lbl">1</text><text x="36" y="252" class="s-txt" id="l1"></text>
<text x="380" y="252" class="s-lbl">2</text><text x="396" y="252" class="s-txt" id="l2"></text>
</svg>"""


def index(c):
    T, H = c.T, c.T["home"]
    stats = "".join(f"<div><b>{E(a)}</b><span>{E(b)}</span></div>" for a, b in H["stats"])
    feats = "".join(f'<div class="feat"><h3>{E(h)}</h3><p>{E(p)}</p></div>' for h, p in H["why_items"])
    cats = "".join(
        f'<a class="card" href="products-{x["slug"]}.html"><span class="tag">{E(x["group"])}</span><h3>{E(x["name"])}</h3>'
        f'<p>{E(x["summary"])}</p><span class="more">{E(T["view"])}</span></a>' for x in T["cats"])
    probs = "".join(f'<a class="pill" href="solutions.html#{k}">{E(t)}</a>' for k, t, *_ in T["sol"]["problems"])
    hero3d = f'<script defer src="{c.P}assets/hero3d.js"></script>' if HERO3D else ""
    svg = shot_svg().replace('id="l1"></text>', f'id="l1">{E(H["shot"][0])}</text>').replace('id="l2"></text>', f'id="l2">{E(H["shot"][1])}</text>')
    body = f"""
<section class="hero sh"><div class="wrap herogrid">
  <div>
    <p class="eyebrow">{E(H['eyebrow'])}</p>
    <h1>{H['h1']}</h1>
    <p class="lead">{E(H['lead'])}</p>
    <div class="herobtn"><a class="btn" href="solutions.html">{E(H['btn1'])}</a><a class="btn ghost light" href="contact.html">{E(H['btn2'])}</a></div>
  </div>
  <figure class="heroart">{svg}</figure>{hero3d}
</div></section>
<section class="stats"><div class="wrap sgrid">{stats}</div></section>
<section class="sec"><div class="wrap">
  <p class="eyebrow">Why Seheung</p>
  <h2 class="h">{E(H['why'])}</h2>
  <div class="g2 why">{feats}</div>
</div></section>
<section class="sec alt"><div class="wrap">
  <h2 class="h">{E(H['cats'])}</h2>
  <div class="cards">{cats}</div>
</div></section>
<section class="sec"><div class="wrap narrow center">
  <h2 class="h">{E(H['prob_h'])}</h2>
  <p class="mute">{E(H['prob_p'])}</p>
  <div class="pills">{probs}</div>
</div></section>
{cta(c)}
"""
    return page(c, "index.html", H["title"], body, H["desc"])


def about(c):
    T, A = c.T, c.T["about"]
    greet = "".join(f"<p>{E(p)}</p>" for p in A["greeting"])
    hist = "".join(f'<li><b>{E(y)}</b><div>{"".join(f"<p>{E(x)}</p>" for x in items)}</div></li>' for y, items in A["history"])
    chips = "".join(f"<li>{E(x)}</li>" for x in A["certs"])
    sites = "".join(f'<div class="ind"><h3>{E(n)}</h3><p>{E(d)}</p></div>' for n, d in A["sites"])
    body = f"""
{phead("About", A["h1"])}
<section class="sec"><div class="wrap narrow">
  <h2 class="h">{E(A['greet_h'])}</h2>{greet}<p class="sign">{E(A['sign'])}</p>
</div></section>
<section class="sec alt"><div class="wrap narrow">
  <h2 class="h">{E(A['hist_h'])}</h2><ul class="hist">{hist}</ul>
</div></section>
<section class="sec"><div class="wrap">
  <h2 class="h">{E(A['site_h'])}</h2><div class="g2">{sites}</div>
  <h2 class="h" style="margin-top:56px">{E(A['cert_h'])}</h2><ul class="chips">{chips}</ul>
</div></section>
{cta(c)}
"""
    return page(c, "about.html", A["title"], body, A["desc"], "about.html")


def table_html(t):
    head = "".join(f"<th>{E(x)}</th>" for x in t["cols"])
    rows = "".join("<tr>" + "".join(f"<td>{E(x)}</td>" for x in r) + "</tr>" for r in t["rows"])
    desc = f'<p class="tdesc">{E(t["desc"])}</p>' if t.get("desc") else ""
    return f'<div class="tblock"><h3>{E(t["title"])}</h3>{desc}<div class="tscroll"><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div></div>'


def category(c, x):
    T = c.T
    tabs = "".join(f'<a href="products-{y["slug"]}.html"{" class=on" if y is x else ""}>{E(y["name"])}</a>' for y in T["cats"])
    body = f"""
{phead(x["group"], x["name"], E(x["summary"]))}
<nav class="subnav"><div class="wrap">{tabs}</div></nav>
<section class="sec"><div class="wrap">
<div class="g2 why">{"".join(f'<div class="feat"><h3>{E(h)}</h3><p>{E(p)}</p></div>' for h, p in x["points"])}</div>
<div style="height:40px"></div>
{"".join(table_html(t) for t in x["tables"])}
<p class="note">{T['docs_note']}</p>
</div></section>
{cta(c)}
"""
    return page(c, f'products-{x["slug"]}.html', f'{x["name"]} | {T["site"]}', body, x["summary"], "products.html")


def products(c):
    T = c.T
    cats = "".join(
        f'<a class="card" href="products-{x["slug"]}.html"><span class="tag">{E(x["group"])}</span><h3>{E(x["name"])}</h3>'
        f'<p>{E(x["summary"])}</p><span class="more">{E(T["view"])}</span></a>' for x in T["cats"])
    body = f"""
{phead("Products", T["prod"]["h1"], T["prod"]["lead"])}
<section class="sec"><div class="wrap"><div class="cards">{cats}</div></div></section>
{cta(c)}
"""
    return page(c, "products.html", T["prod"]["title"], body, T["prod"]["desc"], "products.html")


def solutions(c):
    T, S = c.T, c.T["sol"]
    Q = S["finder"]
    opts = lambda key: "".join(f'<label class="opt"><input type="radio" name="{key}" value="{v}"{" checked" if i == 0 else ""}><span>{E(t)}</span></label>' for i, (v, t) in enumerate(Q[key]))
    probs = "".join(
        f'<div class="prob" id="{k}"><h3>{E(t)}</h3><p><b>{E(S["cause"])}</b> {E(cause)}</p><p><b>{E(S["fix"])}</b> {E(fix)}</p>'
        f'<div class="links">' + "".join(f'<a href="products-{s}.html">{E(next(x["name"] for x in T["cats"] if x["slug"] == s))}</a>' for s in slugs) + "</div></div>"
        for k, t, cause, fix, slugs in S["problems"])
    rec = json.dumps(Q["rec"], ensure_ascii=False)
    body = f"""
{phead("Solutions", S["h1"], E(S["lead"]))}
<section class="sec"><div class="wrap narrow">
  <h2 class="h">{E(Q['h'])}</h2>
  <form class="finder" onsubmit="return pick(event)">
    <fieldset><legend>1. {E(Q['q1'])}</legend>{opts('proc')}</fieldset>
    <fieldset><legend>2. {E(Q['q2'])}</legend>{opts('metal')}</fieldset>
    <fieldset><legend>3. {E(Q['q3'])}</legend>{opts('issue')}</fieldset>
    <button class="btn" type="submit">{E(Q['btn'])}</button>
  </form>
  <div class="result" id="res" hidden></div>
</div></section>
<section class="sec alt"><div class="wrap">
  <h2 class="h">{E(S['prob_h'])}</h2>
  <div class="g2">{probs}</div>
  <p class="note" style="margin-top:28px">{E(S['note'])}</p>
</div></section>
{cta(c)}
<script>
const REC={rec};
function pick(e){{e.preventDefault();const f=new FormData(e.target);
const r=REC[f.get('issue')]||REC['none'];const el=document.getElementById('res');
el.innerHTML='<h3>'+r.t+'</h3><p>'+r.p+'</p><p class="small">{E(Q['tail'])}</p><a class="btn" href="contact.html">{E(Q['ask'])}</a>';
el.hidden=false;el.scrollIntoView({{behavior:'smooth',block:'center'}});return false}}
</script>
"""
    return page(c, "solutions.html", S["title"], body, S["desc"], "solutions.html")


def quality(c):
    T, Qy = c.T, c.T["quality"]
    steps = "".join(f'<li><b>{E(h)}</b><span>{E(p)}</span></li>' for h, p in Qy["steps"])
    docs = "".join(f'<div class="feat"><h3>{E(h)}</h3><p>{E(p)}</p></div>' for h, p in Qy["docs"])
    body = f"""
{phead("Quality", Qy["h1"], E(Qy["lead"]))}
<section class="sec"><div class="wrap">
  <h2 class="h">{E(Qy['flow_h'])}</h2>
  <ol class="flow">{steps}</ol>
</div></section>
<section class="sec alt"><div class="wrap">
  <h2 class="h">{E(Qy['docs_h'])}</h2>
  <div class="g3">{docs}</div>
</div></section>
{cta(c)}
"""
    return page(c, "quality.html", Qy["title"], body, Qy["desc"], "quality.html")


def contact(c):
    T, K, C = c.T, c.T["contact"], c.T["company"]
    L = K["labels"]
    opts = "".join(f"<option>{E(x['name'])}</option>" for x in T["cats"])
    types = "".join(f"<option>{E(x)}</option>" for x in K["types"])
    extra = f'<h3>{E(K["wechat_h"])}</h3><p>{E(K["wechat"])}</p>' if K.get("wechat") else ""
    body = f"""
{phead("Contact", K["h1"], E(K["lead"]))}
<section class="sec"><div class="wrap g2c">
  <form class="form" id="f" onsubmit="return send(event)">
    <label>{L['type']}<select name="type">{types}</select></label>
    <label>{L['cat']}<select name="cat"><option>{E(K['unsure'])}</option>{opts}</select></label>
    <div class="row2"><label>{L['proc']}<input name="proc" placeholder="{E(K['ph_proc'])}"></label><label>{L['metal']}<input name="metal" placeholder="{E(K['ph_metal'])}"></label></div>
    <div class="row2"><label>{L['company']}<input name="company" required></label><label>{L['person']}<input name="person" required></label></div>
    <div class="row2"><label>{L['phone']}<input name="phone" type="tel" required></label><label>{L['email']}<input name="email" type="email" required></label></div>
    <label>{L['msg']}<textarea name="msg" rows="5" placeholder="{E(K['ph_msg'])}"></textarea></label>
    <label class="agree"><input type="checkbox" required> {E(K['agree'])}</label>
    <button class="btn" type="submit">{E(K['send'])}</button>
    <p class="small">{E(K['private'])}</p>
  </form>
  <div class="info">
    <h3>{E(K['hq'])}</h3><p>{E(C["addr"])}<br><span class="small">{E(C["addr2"])}</span></p>
    <h3>{E(K['reach'])}</h3><p>Tel <a href="tel:{C['tel_link']}">{C['tel']}</a><br>Fax {C['fax']}<br><a href="mailto:{C['email']}">{C['email']}</a></p>
    {extra}
    <h3>{E(K['map'])}</h3><p>{K['map_links']}</p>
  </div>
</div></section>
<script>
function send(e){{e.preventDefault();const f=new FormData(document.getElementById('f'));
const L={json.dumps({k: L[k] for k in ['type','cat','proc','metal','company','person','phone','email']}, ensure_ascii=False)};
const t=`[{K['subject']}] ${{f.get('type')}} - ${{f.get('company')}}`;
let b='';for(const k in L)b+=L[k]+': '+(f.get(k)||'')+'\\n';b+='\\n'+f.get('msg');
location.href='mailto:{C['email']}?subject='+encodeURIComponent(t)+'&body='+encodeURIComponent(b);return false}}
</script>
"""
    return page(c, "contact.html", K["title"], body, K["desc"], "contact.html")


def build_lang(lang, sub):
    c = Ctx(lang, sub)
    out = os.path.join(OUT, sub)
    os.makedirs(out, exist_ok=True)
    pages = {"index.html": index(c), "about.html": about(c), "products.html": products(c),
             "solutions.html": solutions(c), "quality.html": quality(c), "contact.html": contact(c)}
    for x in c.T["cats"]:
        pages[f'products-{x["slug"]}.html'] = category(c, x)
    for name, content in pages.items():
        with open(os.path.join(out, name), "w", encoding="utf-8") as fh:
            fh.write(content)
    return [sub + n for n in pages]


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    skip = None if HERO3D else shutil.ignore_patterns("vendor", "hero3d.js")
    shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(OUT, "assets"), ignore=skip)
    allp = []
    for lang, sub in LANGS:
        allp += build_lang(lang, sub)
    if STAGING:
        with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as fh:
            fh.write("User-agent: *\nDisallow: /\n")
    else:
        urls = "".join(f"<url><loc>{DOMAIN}{p.replace('index.html', '')}</loc></url>" for p in allp)
        with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as fh:
            fh.write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
        with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as fh:
            fh.write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}sitemap.xml\n")
    print(f"{len(allp)} pages -> {OUT}{' (staging, noindex)' if STAGING else ''}")


if __name__ == "__main__":
    main()
