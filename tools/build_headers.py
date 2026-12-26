#!/usr/bin/env python3
"""
상단 메뉴 시안 A / B / C 만들기 (시안 1-1 기준, 검토용)
draft-1-1.html 의 상단(띠 + 메뉴)만 바꿔서 draft-1-1-a/b/c.html 을 만듭니다.
실행: python3 tools/build_headers.py  (먼저 tools/build_drafts.py 실행)
"""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
base = open(os.path.join(ROOT, 'draft-1-1.html'), encoding='utf-8').read()

OLD = re.search(r'<div class="topbar">.*?</header>', base, re.S).group(0)

BURGER = '<button class="burger" type="button" aria-label="메뉴"><i></i><i></i><i></i></button>'

COMMON = """
  .burger { display: none; width: 40px; height: 40px; border: 0; background: none; padding: 9px 8px; cursor: pointer; }
  .burger i { display: block; height: 2px; background: var(--ink); margin: 5px 0; border-radius: 2px; }
  @media (max-width: 900px) { .burger { display: block; } }
"""

V = {
    'a': {
        'name': '상단 메뉴 A · 로고 크게 + 분류 줄 꽉 채우기',
        'html': f"""<header class="hA">
  <div class="wrap row1">
    <a class="logo" href="#">InnerLabMed<small>MEDICAL EQUIPMENT</small></a>
    <div class="right">
      <nav class="util"><a href="#equip">장비 둘러보기</a><a href="#paths">장비 매입</a><a href="#flow">도입 절차</a><a href="#">회사 소개</a></nav>
      <a class="hd-cta" href="#contact">상담 문의</a>{BURGER}
    </div>
  </div>
  <div class="catbar"><div class="wrap"><nav class="cats" id="topcats"></nav></div></div>
</header>""",
        'css': """
  .hA .row1 { display: flex; justify-content: space-between; align-items: center; height: 92px; }
  .hA .logo { font-size: 32px; letter-spacing: -0.6px; }
  .hA .logo small { font-size: 11px; letter-spacing: 3px; margin-top: -2px; }
  .hA .right { display: flex; align-items: center; gap: 24px; }
  .hA .util { display: flex; }
  .hA .util a { font-size: 14px; color: var(--sub); padding: 0 14px; border-left: 1px solid var(--line); }
  .hA .util a:first-child { border-left: 0; }
  .hA .util a:hover { color: var(--main); }
  .hA .catbar { border-top: 1px solid var(--line); }
  .hA .cats { display: grid; grid-template-columns: repeat(8, 1fr); gap: 0; padding: 0; overflow: visible; }
  .hA .cats a { text-align: center; padding: 15px 4px; font-size: 15px; font-weight: 500; color: var(--ink); border-radius: 0; border-bottom: 2px solid transparent; }
  .hA .cats a:hover { background: none; color: var(--main); border-bottom-color: var(--main); }
  @media (max-width: 900px) {
    .hA .row1 { height: 64px; } .hA .logo { font-size: 22px; } .hA .logo small { font-size: 9px; letter-spacing: 2px; }
    .hA .util { display: none; } .hA .hd-cta { display: none; }
    .hA .cats { display: flex; overflow-x: auto; } .hA .cats a { padding: 12px 12px; font-size: 14px; white-space: nowrap; }
  }
""",
    },
    'b': {
        'name': '상단 메뉴 B · 한 줄 메뉴 + 장비 분류 펼침',
        'html': f"""<header class="hB">
  <div class="wrap row1">
    <a class="logo" href="#">InnerLabMed<small>MEDICAL EQUIPMENT</small></a>
    <nav class="main">
      <div class="dd"><a href="#equip">장비 둘러보기 <span class="caret">▾</span></a>
        <div class="mega"><div class="wrap"><p>장비 분류</p><nav class="cats" id="topcats"></nav></div></div>
      </div>
      <a href="#paths">장비 매입</a><a href="#flow">도입 절차</a><a href="#">회사 소개</a>
    </nav>
    <div class="right"><span class="tel">상담 <b class="tbd">[전화번호]</b></span><a class="hd-cta" href="#contact">상담 문의</a>{BURGER}</div>
  </div>
</header>""",
        'css': """
  .hB { position: sticky; }
  .hB .row1 { display: flex; align-items: center; height: 80px; gap: 48px; }
  .hB .logo { font-size: 26px; }
  .hB .main { display: flex; gap: 36px; font-size: 16px; font-weight: 500; flex: 1; }
  .hB .main > a:hover, .hB .dd > a:hover { color: var(--main); }
  .hB .caret { font-size: 11px; color: var(--sub); }
  .hB .right { display: flex; align-items: center; gap: 18px; }
  .hB .tel { font-size: 14px; color: var(--sub); }
  .hB .dd { position: static; }
  .hB .mega { display: none; position: absolute; left: 0; right: 0; top: 80px; background: #fff; border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); box-shadow: 0 12px 24px rgba(0,0,0,.06); }
  .hB .dd:hover .mega, .hB.open .mega { display: block; }
  .hB .mega .wrap { padding-top: 22px; padding-bottom: 26px; }
  .hB .mega p { margin: 0 0 10px; font-size: 13px; color: var(--sub); }
  .hB .cats { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; padding: 0; }
  .hB .cats a { border: 1px solid var(--line); border-radius: 10px; padding: 14px 16px; font-size: 15px; color: var(--ink); font-weight: 500; }
  .hB .cats a:hover { border-color: var(--main); background: var(--main-l); }
  @media (max-width: 900px) {
    .hB .row1 { height: 64px; gap: 12px; justify-content: space-between; } .hB .logo { font-size: 22px; }
    .hB .main, .hB .tel, .hB .hd-cta { display: none; }
  }
""",
    },
    'c': {
        'name': '상단 메뉴 C · 로고 크게 + 진한 분류 띠',
        'html': f"""<header class="hC">
  <div class="wrap row1">
    <a class="logo" href="#">InnerLabMed<small>MEDICAL EQUIPMENT</small></a>
    <div class="right">
      <nav class="util"><a href="#equip">장비 둘러보기</a><a href="#paths">장비 매입</a><a href="#flow">도입 절차</a><a href="#">회사 소개</a></nav>
      <a class="hd-cta" href="#contact">상담 문의</a>{BURGER}
    </div>
  </div>
  <div class="catbar"><div class="wrap"><nav class="cats" id="topcats"></nav></div></div>
</header>""",
        'css': """
  .hC { border-bottom: 0; }
  .hC .row1 { display: flex; justify-content: space-between; align-items: center; height: 88px; }
  .hC .logo { font-size: 30px; letter-spacing: -0.6px; }
  .hC .logo small { font-size: 11px; letter-spacing: 3px; }
  .hC .right { display: flex; align-items: center; gap: 28px; }
  .hC .util { display: flex; gap: 26px; font-size: 15px; font-weight: 500; }
  .hC .util a:hover { color: var(--main); }
  .hC .catbar { background: var(--main); }
  .hC .cats { display: grid; grid-template-columns: repeat(8, 1fr); padding: 0; overflow: visible; }
  .hC .cats a { text-align: center; color: #fff; font-size: 15px; font-weight: 500; padding: 14px 4px; border-radius: 0; border-left: 1px solid rgba(255,255,255,.18); }
  .hC .cats a:last-child { border-right: 1px solid rgba(255,255,255,.18); }
  .hC .cats a:hover { background: rgba(255,255,255,.12); color: #fff; }
  .hero { border-top: 0; }
  @media (max-width: 900px) {
    .hC .row1 { height: 64px; } .hC .logo { font-size: 22px; } .hC .logo small { font-size: 9px; letter-spacing: 2px; }
    .hC .util, .hC .hd-cta { display: none; }
    .hC .cats { display: flex; overflow-x: auto; } .hC .cats a { white-space: nowrap; padding: 12px 14px; font-size: 14px; }
  }
""",
    },
}

for k, v in V.items():
    s = base.replace(OLD, v['html'])
    s = s.replace('</style>', COMMON + v['css'] + '</style>', 1)
    s = re.sub(r'<title>.*?</title>', f'<title>시안 1-1 · {v["name"]} | InnerLabMed (검토용)</title>', s, count=1)
    s = re.sub(r'<div class="draft">.*?</div>', f'<div class="draft">시안 1-1 · {v["name"]}</div>', s, count=1)
    open(os.path.join(ROOT, f'draft-1-1-{k}.html'), 'w', encoding='utf-8').write(s)
    print('만듦:', f'draft-1-1-{k}.html')
