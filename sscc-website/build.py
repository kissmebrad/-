#!/usr/bin/env python3
"""새한실리켐 홈페이지 정적 사이트 생성기 (한국어 / English / 中文).

사용법:
  python3 build.py            -> site/          (실제 게시용)
  python3 build.py --staging  -> site-staging/  (sscc.kr/test 미리보기, 검색 제외)

고칠 곳:
  data/i18n_ko.py, i18n_en.py, i18n_zh.py  : 화면 문구, 회사 정보, 연혁
  data/products_ko.py, products_en.py, products_zh.py : 제품표
한국어는 루트(/), 영어는 /en/, 중국어는 /zh/ 에 만들어집니다.
"""
import html
import importlib
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "data"))

STAGING = "--staging" in sys.argv
OUT = os.path.join(ROOT, "site-staging" if STAGING else "site")
E = html.escape
LANGS = [("ko", ""), ("en", "en/"), ("zh", "zh/")]
LANG_LABEL = {"ko": "KR", "en": "EN", "zh": "中文"}
CIMG = {"saehan": "lucky105a.jpg", "dow": "drums-blue.jpg", "carbon": "wh-carbon.jpg",
        "afcona": "ibc.jpg", "polybutene": "drums-mixed.jpg", "chemicals": "wh-bags.jpg"}
FONTS = {
    "ko": "Noto+Sans+KR:wght@400;500;700",
    "en": "Noto+Sans:wght@400;500;700",
    "zh": "Noto+Sans+SC:wght@400;500;700",
}
HTML_LANG = {"ko": "ko", "en": "en", "zh": "zh-Hans"}


# 기타 화학제품(기존 page 372 그림표)의 원산지 표기 번역
ORIGIN = {
    "en": {"중국": "China", "한국": "Korea", "국산": "Korea", "일본": "Japan", "미국": "USA", "대만": "Taiwan", "태국": "Thailand",
           "독일": "Germany", "프랑스": "France", "유럽": "Europe", "인도네시아": "Indonesia", "인도": "India", "말레이시아": "Malaysia",
           "호주": "Australia", "네덜란드": "Netherlands", "이스라엘": "Israel", "이탈리아": "Italy", "칠레": "Chile", "스페인": "Spain",
           "캐나다": "Canada", "영국": "UK", "벨기에": "Belgium", "카자흐스탄": "Kazakhstan", "이란": "Iran", "중동": "Middle East",
           "수입": "Imported", "유니드": "Unid", "백광": "Baekkwang", "한국LG": "LG (Korea)", "한화": "Hanwha", "보락": "Bolak"},
    "zh": {"중국": "中国", "한국": "韩国", "국산": "韩国", "일본": "日本", "미국": "美国", "대만": "台湾", "태국": "泰国",
           "독일": "德国", "프랑스": "法国", "유럽": "欧洲", "인도네시아": "印度尼西亚", "인도": "印度", "말레이시아": "马来西亚",
           "호주": "澳大利亚", "네덜란드": "荷兰", "이스라엘": "以色列", "이탈리아": "意大利", "칠레": "智利", "스페인": "西班牙",
           "캐나다": "加拿大", "영국": "英国", "벨기에": "比利时", "카자흐스탄": "哈萨克斯坦", "이란": "伊朗", "중동": "中东",
           "수입": "进口", "유니드": "Unid", "백광": "白光", "한국LG": "LG（韩国）", "한화": "韩华", "보락": "宝乐"},
}
OTHER_T = {"ko": ("기타 화학제품", ["제품명", "영문명", "원산지·메이커", "용도", "포장 단위"]),
           "en": ("Other chemicals", ["Product", "Origin / maker", "Packaging"]),
           "zh": ("其他化工产品", ["产品", "产地/生产商", "包装"])}


def extend_cat(lang, x):
    import dl_products, other_chemicals as oc
    if x["slug"] == "polybutene":
        return dl_products.category(lang, x)
    if x["slug"] == "chemicals":
        x = dict(x)
        title, cols = OTHER_T[lang]
        if lang == "ko":
            rows = [[k, e, o, u, p] for k, e, o, u, p in oc.ROWS]
        else:
            tr = ORIGIN[lang]
            def org(o):
                return (", " if lang == "en" else "、").join(tr.get(w.strip(), w.strip()) for w in o.split(",") if w.strip())
            tank = {"en": "tank lorry", "zh": "槽车"}[lang]
            rows = [[e, org(o), p.replace("탱크운송", tank)] for k, e, o, u, p in oc.ROWS]
        note = {"ko": oc.NOTE_KO, "en": oc.NOTE_EN, "zh": oc.NOTE_ZH}[lang]
        x["tables"] = list(x["tables"]) + [{"title": title, "desc": note, "cols": cols, "rows": rows}]
    return x


class Ctx:
    def __init__(self, lang, sub):
        self.lang, self.sub = lang, sub
        self.P = "../" if sub else ""          # path back to site root
        self.T = importlib.import_module(f"i18n_{lang}").T
        m = importlib.import_module(f"products_{lang}")
        # 다우 등 대리점 브랜드를 앞에, 새한 제조품은 그 뒤에 둡니다 (2026-12-01 Brad: 다우 관계상 제조 강조 자제)
        order = ["dow", "carbon", "afcona", "polybutene", "saehan", "chemicals"]
        cats = sorted(m.CATEGORIES, key=lambda x: order.index(x["slug"]))
        self.CATS = [extend_cat(lang, x) for x in cats]
        self.INDS = m.INDUSTRIES


def page(c, fname, title, body, desc, active=None):
    T, P = c.T, c.P
    nav = "".join(
        f'<a href="{h}"{" class=on aria-current=page" if h == active else ""}>{E(t)}</a>' for h, t in T["nav"]
    )
    langs = "".join(
        f'<a href="{P}{sub}{fname}" hreflang="{HTML_LANG[l]}"{" class=on" if l == c.lang else ""}>{LANG_LABEL[l]}</a>'
        for l, sub in LANGS
    )
    alts = "".join(
        f'<link rel="alternate" hreflang="{HTML_LANG[l]}" href="https://www.sscc.kr/{sub}{"" if fname == "index.html" else fname}">'
        for l, sub in LANGS
    )
    C = T["company"]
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
<meta property="og:image" content="https://www.sscc.kr/assets/img/aerial-main.jpg">
<link rel="icon" href="{P}assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family={FONTS[c.lang]}&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{P}assets/style.css">
</head>
<body class="lang-{c.lang}">
<header class="top">
  <div class="wrap bar">
    <a class="logo" href="index.html" aria-label="{E(T['site'])}"><img src="{P}assets/img/logo-saehan.png" alt="{E(C['name'])} Since 1973" width="185" height="32"></a>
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
    <div>{E(C["addr"])}<br>Tel {E(C["tel"])} · Fax {E(C["fax"])}<br><a href="mailto:{C["email"]}">{C["email"]}</a></div>
    <div class="small">© 1973–2026 Saehan Silichem. All rights reserved.</div>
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


def card(c, x, more):
    return (f'<a class="card" href="products-{x["slug"]}.html"><img class="cimg" src="{c.P}assets/img/{CIMG[x["slug"]]}" alt="" loading="lazy">'
            f'<span class="tag">{E(x["group"])}</span><h3>{E(x["name"])}</h3><p>{E(x["summary"])}</p><span class="more">{E(more)}</span></a>')


def phead(c, img, eyebrow, h1, lead=""):
    lead = f'<p class="lead">{lead}</p>' if lead else ""
    return f'<section class="phead" style="background-image:var(--shade),url({c.P}assets/img/{img})"><div class="wrap"><p class="eyebrow">{E(eyebrow)}</p><h1>{E(h1)}</h1>{lead}</div></section>'


def ticks(items):
    return '<ul class="ticks">' + "".join(f"<li>{E(i)}</li>" for i in items) + "</ul>"


def index(c):
    T, P = c.T, c.P
    H = T["home"]
    cats = "".join(card(c, x, T["view"]) for x in c.CATS)
    stats = "".join(f"<div><b>{E(a)}</b><span>{E(b)}</span></div>" for a, b in H["stats"])
    blocks = ""
    imgs = [("aerial-2.jpg", ""), ("lab-room.jpg", " rev"), ("drums-blue.jpg", "")]
    for (img, rev), b in zip(imgs, H["blocks"]):
        extra = ticks(b["ticks"]) if b.get("ticks") else (
            f'<div class="logos"><img src="{P}assets/img/logo-dow.png" alt="Dow"><img src="{P}assets/img/logo-carbon.png" alt="Birla Carbon">'
            f'<img src="{P}assets/img/logo-afcona.png" alt="Afcona"><img src="{P}assets/img/logo-dl.svg" alt="DL Chemical"></div>')
        blocks += (f'<div class="split{rev}"><figure class="ph"><img src="{P}assets/img/{img}" alt="{E(b["alt"])}" loading="lazy"></figure>'
                   f'<div class="splittxt"><h3>{E(b["h"])}</h3><p>{E(b["p"])}</p>{extra}</div></div>')
    gal = "".join(
        f'<figure><img src="{P}assets/img/{img}" alt="{E(cap)}" loading="lazy"><figcaption>{E(cap)}</figcaption></figure>'
        for img, cap in zip(["aerial-1.jpg", "front.jpg", "courtyard.jpg", "lab-room.jpg", "wh-ibc.jpg", "drums-blue.jpg", "wh-bags.jpg", "ibc.jpg"], H["gallery"])
    )
    body = f"""
<section class="hero" style="background-image:var(--shade),url({P}assets/img/aerial-main.jpg)"><div class="wrap">
  <p class="eyebrow">Since 1973 · Chemical Distributor &amp; Manufacturer</p>
  <h1>{H['h1']}</h1>
  <p class="lead">{E(H['lead'])}</p>
  <div class="herobtn"><a class="btn" href="products.html">{E(H['btn1'])}</a><a class="btn ghost light" href="contact.html">{E(H['btn2'])}</a></div>
</div></section>
<section class="stats"><div class="wrap sgrid">{stats}</div></section>
<section class="sec"><div class="wrap">
  <p class="eyebrow">Why Saehan</p>
  <h2 class="h">{E(H['why'])}</h2>
  {blocks}
</div></section>
<section class="gallery"><div class="gtrack">{gal}</div></section>
<section class="sec alt"><div class="wrap">
  <h2 class="h">{E(H['cats'])}</h2>
  <div class="cards">{cats}</div>
</div></section>
{cta(c)}
"""
    return page(c, "index.html", H["title"], body, H["desc"])


def about(c):
    T, P = c.T, c.P
    A = T["about"]
    hist = "".join(
        f'<li><b>{y}</b><div>{"".join(f"<p>{E(x)}</p>" for x in items)}</div></li>' for y, items in A["history"]
    )
    greet = "".join(f"<p>{E(p)}</p>" for p in A["greeting"])
    figs = "".join(
        f'<figure><img src="{P}assets/img/{img}" alt="{E(cap)}" loading="lazy"><figcaption>{E(cap)}</figcaption></figure>'
        for img, cap in zip(["aerial-main.jpg", "front.jpg", "courtyard.jpg", "lab-room.jpg", "wh-ibc.jpg", "drums-loading.jpg", "lucky105a.jpg"], A["facilities"])
    )
    chips = "".join(f"<li>{E(x)}</li>" for x in A["certs"])
    body = f"""
{phead(c, "front.jpg", "About", A["h1"])}
<section class="sec"><div class="wrap narrow">
  <h2 class="h">{E(A['greet_h'])}</h2>
  {greet}
  <p class="sign">{E(A['sign'])}</p>
</div></section>
<section class="sec"><div class="wrap">
  <h2 class="h">{E(A['fac_h'])}</h2>
  <div class="pgrid">{figs}</div>
</div></section>
<section class="sec alt"><div class="wrap narrow">
  <h2 class="h">{E(A['hist_h'])}</h2>
  <ul class="hist">{hist}</ul>
</div></section>
<section class="sec"><div class="wrap narrow">
  <h2 class="h">{E(A['cert_h'])}</h2>
  <ul class="chips">{chips}</ul>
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
    intro = ""
    if x.get("intro"):
        intro = '<ul class="intro">' + "".join(f"<li>{E(i)}</li>" for i in x["intro"]) + "</ul>"
    tabs = "".join(
        f'<a href="products-{y["slug"]}.html"{" class=on" if y is x else ""}>{E(y["name"])}</a>' for y in c.CATS
    )
    body = f"""
{phead(c, CIMG[x['slug']], x["group"], x["name"], E(x["summary"]))}
<nav class="subnav"><div class="wrap">{tabs}</div></nav>
<section class="sec"><div class="wrap">
{intro}
{"".join(table_html(t) for t in x["tables"])}
<p class="note">{T['msds_note']}</p>
</div></section>
{cta(c)}
"""
    return page(c, f'products-{x["slug"]}.html', f'{x["name"]} | {T["site"]}', body, x["summary"], "products.html")


def products(c):
    T = c.T
    cats = "".join(card(c, x, T["items"].format(n=sum(len(t["rows"]) for t in x["tables"]))) for x in c.CATS)
    body = f"""
{phead(c, "wh-ibc.jpg", "Products", T["prod"]["h1"], T["prod"]["lead"])}
<section class="sec"><div class="wrap"><div class="cards">{cats}</div></div></section>
{cta(c)}
"""
    return page(c, "products.html", T["prod"]["title"], body, T["prod"]["desc"], "products.html")


def industries(c):
    T = c.T
    by = {x["slug"]: x for x in c.CATS}
    items = "".join(
        f'<div class="ind"><h3>{E(n)}</h3><p>{E(d)}</p><div class="links">'
        + "".join(f'<a href="products-{s}.html">{E(by[s]["name"])}</a>' for s in slugs)
        + "</div></div>"
        for n, d, slugs in c.INDS
    )
    body = f"""
{phead(c, "wh-bags2.jpg", "Industries", T["ind"]["h1"], E(T["ind"]["lead"]))}
<section class="sec"><div class="wrap"><div class="g2">{items}</div></div></section>
{cta(c)}
"""
    return page(c, "industries.html", T["ind"]["title"], body, T["ind"]["desc"], "industries.html")


def contact(c):
    T = c.T
    K = T["contact"]
    C = T["company"]
    opts = "".join(f"<option>{E(x['name'])}</option>" for x in c.CATS)
    types = "".join(f"<option>{E(x)}</option>" for x in K["types"])
    L = K["labels"]
    body = f"""
{phead(c, "aerial-1.jpg", "Contact", K["h1"], E(K["lead"]))}
<section class="sec"><div class="wrap g2c">
  <form class="form" id="f" onsubmit="return send(event)">
    <label>{L['type']}<select name="type">{types}</select></label>
    <label>{L['cat']}<select name="cat"><option>{E(K['unsure'])}</option>{opts}</select></label>
    <label>{L['product']}<input name="product" required placeholder="{E(K['ph'])}"></label>
    <div class="row2"><label>{L['company']}<input name="company" required></label><label>{L['person']}<input name="person" required></label></div>
    <div class="row2"><label>{L['phone']}<input name="phone" type="tel" required></label><label>{L['email']}<input name="email" type="email" required></label></div>
    <label>{L['msg']}<textarea name="msg" rows="5"></textarea></label>
    <label class="agree"><input type="checkbox" required> {E(K['agree'])}</label>
    <button class="btn" type="submit">{E(K['send'])}</button>
    <p class="small">{E(K['private'])}</p>
  </form>
  <div class="info">
    <h3>{E(K['hq'])}</h3><p>{E(C["addr"])}<br><span class="small">{E(C["addr2"])}</span></p>
    <h3>{E(K['reach'])}</h3><p>Tel <a href="tel:{C['tel_link']}">{C['tel']}</a><br>Fax {C['fax']}<br><a href="mailto:{C['email']}">{C['email']}</a></p>
    <h3>{E(K['map'])}</h3><p>{K['map_links']}</p>
  </div>
</div></section>
<script>
function send(e){{e.preventDefault();const f=new FormData(document.getElementById('f'));
const L={{type:"{L['type']}",cat:"{L['cat']}",product:"{L['product']}",company:"{L['company']}",person:"{L['person']}",phone:"{L['phone']}",email:"{L['email']}"}};
const t=`[{K['subject']}] ${{f.get('type')}} - ${{f.get('company')}}`;
let b='';for(const k in L)b+=L[k]+': '+f.get(k)+'\\n';b+='\\n'+f.get('msg');
location.href='mailto:{C['email']}?subject='+encodeURIComponent(t)+'&body='+encodeURIComponent(b);return false}}
</script>
"""
    return page(c, "contact.html", K["title"], body, K["desc"], "contact.html")


def build_lang(lang, sub):
    c = Ctx(lang, sub)
    out = os.path.join(OUT, sub)
    os.makedirs(out, exist_ok=True)
    pages = {
        "index.html": index(c), "about.html": about(c), "products.html": products(c),
        "industries.html": industries(c), "contact.html": contact(c),
    }
    for x in c.CATS:
        pages[f'products-{x["slug"]}.html'] = category(c, x)
    if STAGING and lang == "ko":
        # 비교용: 메인 상단에 three.js 3D 장면을 넣은 버전 (/test/index-3d.html)
        h = pages["index.html"].replace('<section class="hero"', f'<section class="hero h3d" data-three="{c.P}assets/vendor/three.module.min.js"', 1)
        h = h.replace("</body>", f'<script src="{c.P}assets/hero3d.js" defer></script>\n</body>', 1)
        pages["index-3d.html"] = h
    for name, content in pages.items():
        with open(os.path.join(out, name), "w", encoding="utf-8") as fh:
            fh.write(content)
    return [sub + n for n in pages]


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(OUT, "assets"))
    allp = []
    for lang, sub in LANGS:
        allp += build_lang(lang, sub)
    if not STAGING:
        urls = "".join(f"<url><loc>https://www.sscc.kr/{p.replace('index.html', '')}</loc></url>" for p in allp)
        with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as fh:
            fh.write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
        with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as fh:
            fh.write("User-agent: *\nAllow: /\nSitemap: https://www.sscc.kr/sitemap.xml\n")
    print(f"{len(allp)} pages -> {OUT}{' (staging, noindex)' if STAGING else ''}")


if __name__ == "__main__":
    main()
