#!/usr/bin/env python3
"""새한실리켐 홈페이지 정적 사이트 생성기.

사용법: python3 build.py  ->  site/ 폴더에 HTML이 만들어집니다.
제품 내용은 data/products_ko.py, 회사 소개 문구는 아래 COMPANY에서 고칩니다.
"""
import html
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "data"))
from products_ko import CATEGORIES, INDUSTRIES  # noqa: E402

CIMG = {'saehan': 'line-1.jpg', 'dow': 'drums.jpg', 'carbon': 'warehouse-2.jpg', 'afcona': 'lab.jpg', 'polybutene': 'aerial-1.jpg', 'chemicals': 'warehouse-1.jpg'}

STAGING = "--staging" in sys.argv  # /test 미리보기용: 검색 제외
OUT = os.path.join(ROOT, "site-staging" if STAGING else "site")
E = html.escape

COMPANY = {
    "name": "새한실리켐(주)",
    "name_en": "Saehan Silichem Co., Ltd.",
    "tel": "031-433-1313",
    "fax": "031-433-1855",
    "email": "info@sscc.kr",
    "addr": "경기도 시흥시 서해안로 208 (시화국가산업단지)",
    "addr_en": "208, Seohaean-ro, Siheung-si, Gyeonggi-do 15087, Korea",
    "zip": "15087",
}

NAV = [
    ("about.html", "회사소개"),
    ("products.html", "제품"),
    ("industries.html", "용도별 찾기"),
    ("contact.html", "문의하기"),
]

HISTORY = [
    ("2020", ["시화 MTV 제3물류센터 부지 매입 (3,300평)"]),
    ("2018", ["대림코퍼레이션(현 DL케미칼) 폴리부텐 대리점 체결"]),
    ("2017", ["시화 제2물류센터 준공 (5,400평)"]),
    ("2015", ["아프코나(Afcona) 대리점 체결"]),
    ("2013", ["위험물 창고 증설 (1,800 드럼)"]),
    ("2010", ["클린사업장 인증"]),
    ("2009", ["실리콘·안료 기술연구소 설립", "식품첨가물 제조 허가 (경인지방식품의약품안전청)"]),
    ("2006", ["국무총리 표창", "시화 공장 및 물류센터 확장 이전 (2,000평)", "ISO 9001, ISO 14001 인증"]),
    ("2003", ["코니시 본드(Konishi Bond) 대리점 체결"]),
    ("2002", ["새한실리켐주식회사로 상호 변경", "콜롬비안 카본블랙(현 비를라 카본) 대리점 체결"]),
    ("1999", ["한국화학물질관리협회 회장 취임 (1999~2006, 연임)"]),
    ("1996", ["다우코닝(현 다우) 실리콘 대리점 체결", "서울시장 표창"]),
    ("1993", ["환경부장관 표창"]),
    ("1991", ["새한화공약품주식회사 법인 전환"]),
    ("1990", ["서울특별시장 표창"]),
    ("1989", ["사옥 이전 (서울 중구 새한빌딩)"]),
    ("1973", ["새한화공약품상사 설립 (유독물 영업 등록 서울 중구 제1호)"]),
]


def page(fname, title, body, desc, active=None):
    nav = "".join(
        f'<a href="{h}"{" class=on aria-current=page" if h == active else ""}>{E(t)}</a>'
        for h, t in NAV
    )
    return f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">{'<meta name="robots" content="noindex, nofollow">' if STAGING else ''}
<meta property="og:site_name" content="새한실리켐">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:type" content="website">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<header class="top">
  <div class="wrap bar">
    <a class="logo" href="index.html" aria-label="새한실리켐 홈"><img src="assets/img/logo-saehan.png" alt="새한실리켐(주) Since 1973" width="185" height="32"></a>
    <button class="menu" aria-label="메뉴 열기" aria-expanded="false" onclick="document.body.classList.toggle('open');this.setAttribute('aria-expanded',document.body.classList.contains('open'))">메뉴</button>
    <nav class="nav">{nav}<span class="lang"><a href="index.html" class="on">KR</a><a href="#" title="준비 중">EN</a><a href="#" title="준비 중">中文</a></span></nav>
  </div>
</header>
<main>
{body}
</main>
<footer class="foot">
  <div class="wrap fgrid">
    <div><b>{E(COMPANY["name"])}</b><br>{E(COMPANY["name_en"])}</div>
    <div>{E(COMPANY["addr"])}<br>Tel {E(COMPANY["tel"])} · Fax {E(COMPANY["fax"])}<br><a href="mailto:{COMPANY["email"]}">{COMPANY["email"]}</a></div>
    <div class="small">© 1973–2026 Saehan Silichem. All rights reserved.</div>
  </div>
</footer>
</body>
</html>
"""


def cta():
    return f"""<section class="cta"><div class="wrap ctain">
<div><h2>필요한 원료나 MSDS가 있으신가요?</h2><p>제품명이나 용도만 알려 주시면 담당자가 자료와 견적을 보내 드립니다.</p></div>
<div class="ctabtn"><a class="btn" href="contact.html">문의하기</a><a class="btn ghost" href="tel:{COMPANY['tel']}">{COMPANY['tel']}</a></div>
</div></section>"""


def index():
    cats = "".join(
        f'<a class="card" href="products-{c["slug"]}.html"><img class="cimg" src="assets/img/{CIMG[c["slug"]]}" alt="" loading="lazy"><span class="tag">{E(c["group"])}</span><h3>{E(c["name"])}</h3><p>{E(c["summary"])}</p><span class="more">제품 보기 →</span></a>'
        for c in CATEGORIES
    )
    body = f"""
<section class="hero" style="background-image:var(--shade),url(assets/img/aerial-main.jpg)"><div class="wrap">
  <p class="eyebrow">Since 1973 · Chemical Distributor & Manufacturer</p>
  <h1>50년 넘게 쌓은 신뢰로<br>산업 현장에 꼭 맞는 화학 원료를 공급합니다</h1>
  <p class="lead">새한실리켐은 다우 실리콘, 비를라 카본블랙, 아프코나, DL케미칼 폴리부텐의 국내 대리점이자, 실리콘 소포제와 이형제를 직접 만드는 제조사입니다.</p>
  <div class="herobtn"><a class="btn" href="products.html">제품 둘러보기</a><a class="btn ghost light" href="contact.html">자료·견적 요청</a></div>
</div></section>

<section class="stats"><div class="wrap sgrid">
  <div><b>1973</b><span>창업</span></div>
  <div><b>4개</b><span>글로벌 브랜드 대리점</span></div>
  <div><b>자체 생산</b><span>소포제·이형제</span></div>
  <div><b>식품첨가물</b><span>제조업 등록</span></div>
</div></section>

<section class="sec"><div class="wrap">
  <p class="eyebrow">Why Saehan</p>
  <h2 class="h">새한이 잘하는 일</h2>
  <div class="split">
    <figure class="ph"><img src="assets/img/aerial-2.jpg" alt="시화국가산업단지에 있는 새한실리켐 공장과 물류센터 항공 사진" loading="lazy"></figure>
    <div class="splittxt">
      <h3>시화 공장과 물류센터</h3>
      <p>시화국가산업단지에 생산 공장과 대형 물류센터, 위험물 창고를 함께 두고 있습니다. 상시 재고를 확보해 주문부터 납품까지 빠르게 처리합니다.</p>
      <ul class="ticks"><li>제조·보관·출고를 한곳에서</li><li>위험물·유독물 취급 등록 창고</li><li>소량(1kg)부터 벌크(1톤 IBC)까지</li></ul>
    </div>
  </div>
  <div class="split rev">
    <figure class="ph"><img src="assets/img/line-1.jpg" alt="새한실리켐 생산 설비" loading="lazy"></figure>
    <div class="splittxt">
      <h3>직접 만드는 소포제·이형제</h3>
      <p>럭키·SHA 실리콘 소포제와 비실리콘 소포제, 이형·광택제를 직접 생산합니다. 식품첨가물 제조업 등록으로 두부 등 식품 공정용 소포제도 만듭니다.</p>
      <ul class="ticks"><li>고객 공정에 맞춘 배합</li><li>2009년 실리콘·안료 기술연구소 설립</li><li>ISO 9001·14001 인증</li></ul>
    </div>
  </div>
  <div class="split">
    <figure class="ph"><img src="assets/img/drums.jpg" alt="물류센터에 보관 중인 다우 실리콘 드럼" loading="lazy"></figure>
    <div class="splittxt">
      <h3>글로벌 브랜드 대리점</h3>
      <p>1996년 다우코닝(현 다우)을 시작으로 비를라 카본, 아프코나, DL케미칼과 오랜 기간 대리점 관계를 이어 오고 있습니다. 제조사 기술 자료와 국내 재고를 함께 제공합니다.</p>
      <div class="logos"><img src="assets/img/logo-dow.png" alt="Dow"><img src="assets/img/logo-carbon.png" alt="Birla Carbon"><img src="assets/img/logo-afcona.png" alt="Afcona"><img src="assets/img/logo-dl.svg" alt="DL Chemical"></div>
    </div>
  </div>
</div></section>

<section class="gallery"><div class="gtrack">
  <figure><img src="assets/img/aerial-1.jpg" alt="공장 전경" loading="lazy"><figcaption>시화 공장 전경</figcaption></figure>
  <figure><img src="assets/img/warehouse-1.jpg" alt="물류센터 내부" loading="lazy"><figcaption>물류센터</figcaption></figure>
  <figure><img src="assets/img/line-2.jpg" alt="소포장 생산 라인" loading="lazy"><figcaption>소포장 생산 라인</figcaption></figure>
  <figure><img src="assets/img/warehouse-2.jpg" alt="랙 창고" loading="lazy"><figcaption>상시 재고</figcaption></figure>
</div></section>

<section class="sec alt"><div class="wrap">
  <h2 class="h">제품 분야</h2>
  <div class="cards">{cats}</div>
</div></section>
{cta()}
"""
    return page("index.html", "새한실리켐 | 실리콘·카본블랙·화학원료 전문 공급", body,
                "1973년 창업한 화학원료 전문 기업. 다우 실리콘, 비를라 카본블랙, 아프코나 첨가제, DL케미칼 폴리부텐 대리점이자 실리콘 소포제·이형제 제조사입니다.")


def about():
    hist = "".join(
        f'<li><b>{y}</b><div>{"".join(f"<p>{E(x)}</p>" for x in items)}</div></li>' for y, items in HISTORY
    )
    body = f"""
<section class="phead" style="background-image:var(--shade),url(assets/img/aerial-2.jpg)"><div class="wrap"><p class="eyebrow">About</p><h1>회사소개</h1></div></section>
<section class="sec"><div class="wrap narrow">
  <h2 class="h">인사말</h2>
  <p>새한실리켐은 1973년 새한화공약품상사로 시작해 50년 넘게 산업 현장에 화학 원료를 공급해 온 종합 화학제품 기업입니다.</p>
  <p>실리콘, 카본블랙, 도료 첨가제, 폴리부텐 등 세계적인 제품의 대리점권을 갖추고 있으며, 실리콘 소포제와 이형제를 직접 생산합니다. 식품첨가물 제조업 등록과 위험물 창고를 갖춰 식품, 화학, 고무, 도료, 섬유, 화장품 등 다양한 산업의 고객과 함께하고 있습니다.</p>
  <p>품질과 가격, 그리고 서비스에서 누구에게도 뒤지지 않겠다는 마음으로 다음 50년도 고객과 함께 성장하겠습니다.</p>
  <p class="sign">새한실리켐 임직원 일동</p>
</div></section>
<section class="sec"><div class="wrap">
  <h2 class="h">시설</h2>
  <div class="pgrid">
    <figure><img src="assets/img/aerial-main.jpg" alt="공장·물류센터 항공 사진" loading="lazy"><figcaption>시화 공장·물류센터 전경</figcaption></figure>
    <figure><img src="assets/img/line-1.jpg" alt="생산 설비" loading="lazy"><figcaption>생산 설비</figcaption></figure>
    <figure><img src="assets/img/warehouse-1.jpg" alt="물류센터" loading="lazy"><figcaption>물류센터</figcaption></figure>
    <figure><img src="assets/img/drums.jpg" alt="드럼 보관" loading="lazy"><figcaption>위험물·드럼 보관</figcaption></figure>
  </div>
</div></section>
<section class="sec alt"><div class="wrap narrow">
  <h2 class="h">연혁</h2>
  <ul class="hist">{hist}</ul>
</div></section>
<section class="sec"><div class="wrap narrow">
  <h2 class="h">인증·등록</h2>
  <ul class="chips"><li>ISO 9001</li><li>ISO 14001</li><li>식품첨가물 제조업</li><li>유독물 영업 등록</li><li>클린사업장</li><li>기술연구소</li></ul>
</div></section>
{cta()}
"""
    return page("about.html", "회사소개 | 새한실리켐", body,
                "1973년 창업한 새한실리켐의 인사말, 연혁, 인증 현황입니다.", "about.html")


def table_html(t):
    head = "".join(f"<th>{E(c)}</th>" for c in t["cols"])
    rows = "".join("<tr>" + "".join(f"<td>{E(c)}</td>" for c in r) + "</tr>" for r in t["rows"])
    desc = f'<p class="tdesc">{E(t["desc"])}</p>' if t.get("desc") else ""
    return f'<div class="tblock"><h3>{E(t["title"])}</h3>{desc}<div class="tscroll"><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div></div>'


def category(c):
    intro = ""
    if c.get("intro"):
        intro = '<ul class="intro">' + "".join(f"<li>{E(x)}</li>" for x in c["intro"]) + "</ul>"
    tabs = "".join(
        f'<a href="products-{x["slug"]}.html"{" class=on" if x is c else ""}>{E(x["name"])}</a>' for x in CATEGORIES
    )
    body = f"""
<section class="phead" style="background-image:var(--shade),url(assets/img/{CIMG[c['slug']]})"><div class="wrap"><p class="eyebrow">{E(c["group"])}</p><h1>{E(c["name"])}</h1><p class="lead">{E(c["summary"])}</p></div></section>
<nav class="subnav"><div class="wrap">{tabs}</div></nav>
<section class="sec"><div class="wrap">
{intro}
{"".join(table_html(t) for t in c["tables"])}
<p class="note">MSDS, TDS, 성적서(COA)가 필요하시면 <a href="contact.html">문의하기</a>로 제품명을 알려 주세요.</p>
</div></section>
{cta()}
"""
    return page(f'products-{c["slug"]}.html', f'{c["name"]} | 새한실리켐', body, c["summary"], "products.html")


def products():
    cats = "".join(
        f'<a class="card" href="products-{c["slug"]}.html"><img class="cimg" src="assets/img/{CIMG[c["slug"]]}" alt="" loading="lazy"><span class="tag">{E(c["group"])}</span><h3>{E(c["name"])}</h3><p>{E(c["summary"])}</p><span class="more">{sum(len(t["rows"]) for t in c["tables"])}개 품목 →</span></a>'
        for c in CATEGORIES
    )
    body = f"""
<section class="phead" style="background-image:var(--shade),url(assets/img/drums.jpg)"><div class="wrap"><p class="eyebrow">Products</p><h1>제품</h1><p class="lead">브랜드와 제품군별로 정리했습니다. 용도로 찾으시려면 <a href="industries.html">용도별 찾기</a>를 이용해 주세요.</p></div></section>
<section class="sec"><div class="wrap"><div class="cards">{cats}</div></div></section>
{cta()}
"""
    return page("products.html", "제품 | 새한실리켐", body, "새한실리켐이 공급하는 실리콘, 소포제, 카본블랙, 첨가제, 폴리부텐, 화학원료 목록입니다.", "products.html")


def industries():
    by = {c["slug"]: c for c in CATEGORIES}
    items = "".join(
        f'<div class="ind"><h3>{E(n)}</h3><p>{E(d)}</p><div class="links">'
        + "".join(f'<a href="products-{s}.html">{E(by[s]["name"])}</a>' for s in slugs)
        + "</div></div>"
        for n, d, slugs in INDUSTRIES
    )
    body = f"""
<section class="phead" style="background-image:var(--shade),url(assets/img/warehouse-2.jpg)"><div class="wrap"><p class="eyebrow">Industries</p><h1>용도별 찾기</h1><p class="lead">고객사의 산업과 공정에 맞는 제품군을 바로 찾아보세요.</p></div></section>
<section class="sec"><div class="wrap"><div class="g2">{items}</div></div></section>
{cta()}
"""
    return page("industries.html", "용도별 찾기 | 새한실리켐", body, "폐수처리, 식품, 고무, 도료, 섬유, 화장품 등 산업별로 새한실리켐 제품을 찾아보세요.", "industries.html")


def contact():
    opts = "".join(f"<option>{E(c['name'])}</option>" for c in CATEGORIES)
    body = f"""
<section class="phead" style="background-image:var(--shade),url(assets/img/aerial-1.jpg)"><div class="wrap"><p class="eyebrow">Contact</p><h1>문의하기</h1><p class="lead">자료 요청, 견적, 기술 상담 모두 이곳에서 받습니다. 영업일 기준 하루 안에 담당자가 연락드립니다.</p></div></section>
<section class="sec"><div class="wrap g2c">
  <form class="form" id="f" onsubmit="return send(event)">
    <label>문의 종류<select name="type"><option>MSDS·TDS·성적서 요청</option><option>견적 요청</option><option>기술 상담</option><option>기타</option></select></label>
    <label>제품 분야<select name="cat"><option>잘 모르겠음</option>{opts}</select></label>
    <label>제품명 또는 용도<input name="product" required placeholder="예: 럭키 105A, 폐수처리용 소포제"></label>
    <div class="row2"><label>회사명<input name="company" required></label><label>담당자<input name="person" required></label></div>
    <div class="row2"><label>연락처<input name="phone" type="tel" required></label><label>이메일<input name="email" type="email" required></label></div>
    <label>내용<textarea name="msg" rows="5"></textarea></label>
    <label class="agree"><input type="checkbox" required> 문의 답변을 위해 회사명, 담당자, 연락처, 이메일을 수집하는 데 동의합니다. (답변 후 1년 보관)</label>
    <button class="btn" type="submit">문의 보내기</button>
    <p class="small">문의 내용은 공개되지 않으며 담당자에게만 전달됩니다.</p>
  </form>
  <div class="info">
    <h3>본사·공장</h3><p>{E(COMPANY["addr"])}<br><span class="small">{E(COMPANY["addr_en"])}</span></p>
    <h3>연락처</h3><p>Tel <a href="tel:{COMPANY['tel']}">{COMPANY['tel']}</a><br>Fax {COMPANY['fax']}<br><a href="mailto:{COMPANY['email']}">{COMPANY['email']}</a></p>
    <h3>오시는 길</h3><p><a href="https://map.kakao.com/?q=%EC%8B%9C%ED%9D%A5%EC%8B%9C%20%EC%84%9C%ED%95%B4%EC%95%88%EB%A1%9C%20208" target="_blank" rel="noopener">카카오맵에서 보기</a> · <a href="https://map.naver.com/p/search/%EC%8B%9C%ED%9D%A5%EC%8B%9C%20%EC%84%9C%ED%95%B4%EC%95%88%EB%A1%9C%20208" target="_blank" rel="noopener">네이버 지도에서 보기</a></p>
  </div>
</div></section>
<script>
function send(e){{e.preventDefault();const f=new FormData(document.getElementById('f'));
const t=`[홈페이지 문의] ${{f.get('type')}} - ${{f.get('company')}}`;
const b=`문의 종류: ${{f.get('type')}}\\n제품 분야: ${{f.get('cat')}}\\n제품명/용도: ${{f.get('product')}}\\n회사명: ${{f.get('company')}}\\n담당자: ${{f.get('person')}}\\n연락처: ${{f.get('phone')}}\\n이메일: ${{f.get('email')}}\\n\\n${{f.get('msg')}}`;
location.href='mailto:{COMPANY['email']}?subject='+encodeURIComponent(t)+'&body='+encodeURIComponent(b);return false}}
</script>
"""
    return page("contact.html", "문의하기 | 새한실리켐", body, "새한실리켐 제품 자료(MSDS·TDS) 요청, 견적, 기술 상담 문의", "contact.html")


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(OUT, "assets"))
    pages = {
        "index.html": index(),
        "about.html": about(),
        "products.html": products(),
        "industries.html": industries(),
        "contact.html": contact(),
    }
    for c in CATEGORIES:
        pages[f'products-{c["slug"]}.html'] = category(c)
    for name, content in pages.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
            fh.write(content)
    if STAGING:
        print(f"{len(pages)} pages -> {OUT} (staging, noindex)")
        return
    urls = "".join(f"<url><loc>https://www.sscc.kr/{n if n != 'index.html' else ''}</loc></url>" for n in pages)
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as fh:
        fh.write("User-agent: *\nAllow: /\nSitemap: https://www.sscc.kr/sitemap.xml\n")
    print(f"{len(pages)} pages -> {OUT}")


if __name__ == "__main__":
    main()
