#!/usr/bin/env python3
"""
시안 1-1 / 1-2 / 1-3 만들기 (검토용)
draft-f.html 을 바탕으로 같은 내용·목록에 색감만 다른 세 시안을 만듭니다.
사진은 assets/sample/ 의 예시 이미지입니다 (대표님 사진 오면 교체).
실행: python3 tools/build_drafts.py
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
base = open(os.path.join(ROOT, 'draft-f.html'), encoding='utf-8').read()

COMMON_CSS = """
  .hero-img { position: relative; border-radius: 16px; overflow: hidden; aspect-ratio: 4 / 3.2; background: #fff; }
  .hero-img img { width: 100%; height: 100%; object-fit: cover; display: block; }
  .ex { position: absolute; left: 10px; top: 10px; background: rgba(0,0,0,.55); color: #fff; font-size: 11px; padding: 2px 8px; border-radius: 6px; font-style: normal; }
  .cimg { position: relative; aspect-ratio: 4 / 3; background: #fff; border-bottom: 1px solid var(--line); overflow: hidden; }
  .cimg img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: contain; padding: 12px; display: block; }
  .pimg { position: relative; aspect-ratio: 16 / 9; overflow: hidden; }
  .pimg img { width: 100%; height: 100%; object-fit: cover; display: block; }
  .strip { display: none; }
"""

THEMES = {
    '1-1': {
        'name': '시안 1-1 · 시안 1 + 시안 E 조합 (청록)',
        'hero': 'lineup.jpg',
        'css': '',
    },
    '1-2': {
        'name': '시안 1-2 · 시안 1 색감',
        'hero': 'lineup.jpg',
        'css': """
  :root { --ink: #16233F; --sub: #5A6578; --line: #D5DBE3; --bg: #F2F4F7; --dark: #16233F; --dark2: #1f3156; --main: #0E6E73; --main-l: #EAF3F3; }
  body { background: #fff; }
  .topbar { background: #F2F4F7; color: #5A6578; } .topbar b { color: #16233F; }
  .hero { background: #F2F4F7; padding: 28px 0 0; }
  .hero > .wrap { background: #16233F; border-radius: 22px; padding: 56px 48px; }
  .eyebrow { color: #8FD3D6; }
  .btn-main { background: #0E6E73; color: #fff; } .btn-line { border-color: #8FD3D6; }
  .hero-facts { border-top: 0; } .hero-facts .wrap { color: #5A6578; padding-left: 48px; }
  .hero-facts span::before { color: #0E6E73; }
  .path.dark { background: #EAF3F3; border-color: #EAF3F3; color: #16233F; }
  .path.dark p { color: #4A5568; } .path.dark .tag, .path.dark .go { color: #0E6E73; }
  .contact { background: #16233F; } .cbtn { border-color: #33476e; } .cbtn span { color: #9fb0c9; }
  footer { background: #0f1a30; }
  @media (max-width: 900px) { .hero > .wrap { padding: 32px 22px; border-radius: 16px; } .hero-facts .wrap { padding-left: 24px; } }
""",
    },
    '1-3': {
        'name': '시안 1-3 · 시안 E 색감',
        'hero': 'hero-device.jpg',
        'css': """
  :root { --ink: #141C25; --sub: #5d6670; --line: #e3e6e2; --bg: #EEF1ED; --dark: #141C25; --dark2: #1d2834; --main: #141C25; --main-l: #EEF1ED; --lime: #D7E99D; }
  .topbar { background: #141C25; } .topbar .wrap span:first-child { color: #D7E99D; }
  .hd-cta { background: #D7E99D; color: #141C25; }
  .cats a:hover { background: #D7E99D; color: #141C25; }
  .hero { background: #141C25; }
  .hero > .wrap { padding-top: 64px; padding-bottom: 64px; }
  .eyebrow { color: #D7E99D; letter-spacing: .5px; }
  .hero h1 { font-size: 46px; }
  .btn-main { background: #D7E99D; color: #141C25; } .btn-line { border-color: #4b5866; }
  .hero-img { aspect-ratio: 4 / 3.6; background: #3b3f44; }
  .hero-img img { object-position: center 35%; }
  .hero-facts { border-top-color: #2a3540; } .hero-facts span::before { color: #D7E99D; }
  .strip { display: block; background: #D7E99D; color: #141C25; }
  .strip .wrap { display: flex; justify-content: space-between; align-items: center; padding-top: 16px; padding-bottom: 16px; gap: 12px; }
  .strip b { font-size: 16px; } .strip span { font-size: 14px; } .strip a { font-weight: 700; white-space: nowrap; }
  .path .tag, .path .go { color: #141C25; }
  .path { background: #fff; }
  .path.dark { background: #141C25; } .path.dark .tag, .path.dark .go { color: #D7E99D; }
  .paths .path:nth-child(2) { background: #D7E99D; border-color: #D7E99D; } .paths .path:nth-child(2) p { color: #354639; }
  .chip.on { background: #141C25; border-color: #141C25; color: #fff; }
  .card .cat { color: #354639; } .card .ask b { color: #141C25; font-weight: 700; }
  .card .cimg { background: #f3f5f6; }
  .card:nth-child(1) .body, .card:nth-child(4) .body { position: relative; }
  .more button { border-color: #141C25; color: #141C25; }
  .std { background: #EEF1ED; } .std .item { background: #fff; border-top: 0; border-radius: 14px; padding: 22px; }
  .std .num { color: #354639; background: #D7E99D; padding: 2px 8px; border-radius: 6px; }
  .flow { background: #fff; } .step b { color: #354639; }
  .sec-head a, .post small { color: #354639; }
  .contact { background: #141C25; } .cbtn { border-color: #2f3a46; } .cbtn.main { background: #D7E99D; border-color: #D7E99D; color: #141C25; } .cbtn.main span { color: #354639; }
  footer { background: #0d131a; }
  @media (max-width: 900px) { .hero h1 { font-size: 30px; } .strip .wrap { flex-direction: column; align-items: start; } }
""",
    },
}

STRIP = """
<div class="strip"><div class="wrap"><div><b>찾고 계신 장비가 있으신가요?</b><br><span>원하시는 장비를 알려 주시면 입고 소식을 안내해 드립니다.</span></div><a href="#contact">장비 요청하기 →</a></div></div>
"""


def build(key, t):
    s = base
    s = s.replace('<title>시안 F · 시안 1 + 시안 E | InnerLabMed (검토용)</title>',
                  f'<title>{t["name"]} | InnerLabMed (검토용)</title>')
    s = s.replace('content="InnerLabMed 시안 F (검토용)"', f'content="InnerLabMed {t["name"]} (검토용)"')
    s = s.replace('<div class="ph">대표 장비 사진 자리 (대표님 원본 사진)</div>',
                  f'<div class="hero-img"><img src="assets/sample/{t["hero"]}" alt=""><em class="ex">예시 이미지</em></div>')
    s = s.replace("""'<a class="card" href="equipment/' + it.id + '/"><div class="ph">사진 준비 중</div>""",
                  """'<a class="card" href="equipment/' + it.id + '/"><div class="cimg"><img src="' + it.photo + '" alt="">' + (it.sample ? '<em class="ex">예시</em>' : '') + '</div>""")
    for img in ('articles/opening-checklist/images/clinic-opening.jpg', 'articles/purchase-criteria/images/quotation-comparison.jpg', 'articles/closing-buyback/images/clinic-inventory.jpg'):
        s = s.replace('<div class="ph">블로그 대표 사진</div>',
                      f'<div class="pimg"><img src="{img}" alt=""><em class="ex">예시 이미지</em></div>', 1)
    s = s.replace('\n<section id="paths">', STRIP + '\n<section id="paths">', 1)
    s = s.replace('<div class="draft">시안 F · 검토용</div>', f'<div class="draft">{t["name"]} · 검토용</div>')
    s = s.replace('</style>', COMMON_CSS + t['css'] + '</style>', 1)
    out = os.path.join(ROOT, f'draft-{key}.html')
    open(out, 'w', encoding='utf-8').write(s)
    print('만듦:', os.path.basename(out))


for k, t in THEMES.items():
    build(k, t)
