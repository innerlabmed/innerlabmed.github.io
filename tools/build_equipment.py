#!/usr/bin/env python3
"""
장비 페이지 만들기
data/equipment.json 과 data/company.json 을 읽어서 아래를 만듭니다.
  - data/equipment.js           : 첫 화면이 읽는 장비 데이터 (인터넷 없이 파일로 열어도 작동)
  - equipment/index.html        : 전체 장비 목록
  - category/<분류>/index.html   : 분류별 장비 목록
  - equipment/<id>/index.html   : 장비 상세 페이지

사진: 장비의 photos 가 비어 있으면 assets/sample/ 의 예시 사진을 돌려 가며 쓰고 "예시" 표시를 붙입니다.
진짜 사진이 오면 images/equipment/<id>/ 에 넣고 photos 에 파일 이름을 적으면 됩니다.

실행: python3 tools/build_equipment.py
"""
import html
import json
import os
import re
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAMPLES = ['dev1.jpg', 'dev2.jpg', 'dev3.jpg', 'dev4.jpg', 'dev5.jpg', 'dev6.jpg', 'dev7.jpg']


def load(name):
    with open(os.path.join(ROOT, 'data', name), encoding='utf-8') as f:
        return json.load(f)


def tbd(v):
    return v is None or str(v).strip() == '' or re.fullmatch(r'\[.*\]', str(v).strip()) is not None


def show(v):
    s = '[확인]' if v is None or str(v).strip() == '' else str(v)
    e = html.escape(s)
    return f'<span class="tbd">{e}</span>' if tbd(s) else e


def photos(it, idx, up):
    """(사진 경로 목록, 예시 여부)"""
    if it.get('photos'):
        return [f'{up}images/equipment/{it["id"]}/{p}' for p in it['photos']], False
    n = len(SAMPLES)
    return [f'{up}assets/sample/{SAMPLES[(idx + k) % n]}' for k in range(3)], True


def letters(text):
    return ''.join(f'<span>{c if c != " " else "&nbsp;"}</span>' for c in text)


def header(cats, up, current=None):
    links = ''.join(
        f'<a href="{up}category/{c["slug"]}/"{" class=\"on\"" if c["slug"] == current else ""}>{html.escape(c["name"])}</a>'
        for c in cats)
    return f'''<header class="hA">
  <div class="wrap row1">
    <a class="logo" href="{up}draft-1-1.html">InnerLabMed<small>{letters("MEDICAL EQUIPMENT")}</small></a>
    <div class="right">
      <nav class="util"><a href="{up}equipment/">장비 둘러보기</a><a href="{up}draft-1-1.html#paths">장비 매입</a><a href="{up}draft-1-1.html#flow">도입 절차</a><a href="{up}draft-1-1.html">회사 소개</a></nav>
      <a class="hd-cta" href="#contact">상담 문의</a><button class="burger" type="button" aria-label="메뉴"><i></i><i></i><i></i></button>
    </div>
  </div>
  <div class="catbar"><div class="wrap"><nav class="cats">{links}</nav></div></div>
</header>'''


def contact_links(co, subject=''):
    out = []
    if tbd(co.get('phone')):
        out.append(('main', '#', '전화 상담', '<span class="tbd">[전화번호]</span>'))
    else:
        out.append(('main', 'tel:' + re.sub(r'[^0-9+]', '', co['phone']), '전화 상담', html.escape(co['phone'])))
    if tbd(co.get('kakao_url')):
        out.append(('', '#', '카카오톡 상담', '<span class="tbd">[카카오톡 채널]</span>'))
    else:
        out.append(('', html.escape(co['kakao_url']), '카카오톡 상담', ''))
    if tbd(co.get('email')):
        out.append(('', '#', '이메일 문의', '<span class="tbd">[이메일]</span>'))
    else:
        q = f'?subject={html.escape(subject)}' if subject else ''
        out.append(('', f'mailto:{html.escape(co["email"])}{q}', '이메일 문의', html.escape(co['email'])))
    return out


def footer(co):
    btns = ''.join(f'<a class="cbtn {c}" href="{h}"><b>{t}</b><span>{s}</span></a>' for c, h, t, s in contact_links(co))
    return f'''<div class="contact" id="contact"><div class="wrap">
  <h2>장비 상담은 편한 방법으로 연락 주세요</h2>
  <p>매입 문의는 카카오톡으로 장비 사진을 보내 주시면 빠르게 확인할 수 있습니다.</p>
  <div class="cbtns">{btns}</div>
</div></div>
<footer><div class="wrap"><b>InnerLabMed</b> · 대표 [이름] · 사업자등록번호 [번호] · 의료기기 판매업 신고 [번호]<br>주소 [주소] · 개인정보처리방침</div></footer>'''


def head(title, desc, url, up, co):
    robots = '<meta name="robots" content="noindex, nofollow">\n' if co.get('preview') else ''
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{robots}<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}css/site.css">
</head>
<body>
'''


def card(it, idx, catname, up):
    ps, sample = photos(it, idx, up)
    year = f'{it["year"]}년식' if not tbd(it.get('year')) else '<span class="tbd">[연식 확인]</span>'
    ex = '<em class="ex">예시</em>' if sample else ''
    return (f'<a class="card" href="{up}equipment/{it["id"]}/"><div class="cimg"><img src="{ps[0]}" alt="{html.escape(it["name"])}">{ex}</div>'
            f'<div class="body"><span class="cat">{html.escape(catname)}</span><h3>{html.escape(it["name"])}</h3><p class="meta">{year}</p>'
            f'<div class="ask"><span>가격</span><b>상담 문의</b></div></div></a>')


def catnav(cats, counts, up, current):
    allc = sum(counts.values())
    a = [f'<a href="{up}equipment/"{" class=\"on\"" if current is None else ""}>전체<em>{allc}</em></a>']
    for c in cats:
        on = ' class="on"' if c['slug'] == current else ''
        a.append(f'<a href="{up}category/{c["slug"]}/"{on}>{html.escape(c["name"])}<em>{counts[c["slug"]]}</em></a>')
    return '<nav class="catnav">' + ''.join(a) + '</nav>'


def list_page(title, lead, crumb, items, cats, catmap, counts, co, up, current, url, desc):
    cards = ''.join(card(it, i, catmap[it['category']], up) for i, it in items)
    return head(title, desc, url, up, co) + header(cats, up, current) + f'''
<div class="page-head"><div class="wrap">
  <p class="crumb">{crumb}</p>
  <h1>{html.escape(lead)}</h1>
  <p>가격과 세부 상태는 상담으로 안내해 드립니다. · 장비 {len(items)}개</p>
</div></div>
<section class="list-sec"><div class="wrap">
  {catnav(cats, counts, up, current)}
  <div class="grid">{cards}</div>
</div></section>
''' + footer(co) + '\n<div class="draft">시안 1-1 · 검토용 · 사진은 예시</div>\n</body>\n</html>\n'


SPEC = [('장비명', 'name'), ('모델명', 'model'), ('제조사', 'maker'), ('제조 연도', 'year'), ('분류', '_cat'),
        ('방식', 'type'), ('핸드피스', 'handpiece'), ('사용량', 'usage'), ('상태', 'condition'),
        ('점검 여부', 'inspection'), ('판매 상태', 'status'), ('가격', 'price')]


def detail_page(it, idx, cats, catmap, same, co, url):
    up = '../../'
    catname = catmap[it['category']]
    ps, sample = photos(it, idx, up)
    ex = '<em class="ex">예시 이미지</em>' if sample else ''
    thumbs = ''.join(f'<button type="button"{" class=\"on\"" if k == 0 else ""} data-src="{p}"><img src="{p}" alt=""></button>' for k, p in enumerate(ps))
    sub = ' · '.join(show(it.get(k)) for k in ('model', 'maker')) + ' · ' + (f'{it["year"]}년식' if not tbd(it.get('year')) else show('[연식 확인]'))
    ctas = ''.join(f'<a class="{c}" href="{h}">{t}<span>{s}</span></a>' for c, h, t, s in contact_links(co, f'[장비 문의] {it["name"]}'))
    vals = dict(it, _cat=catname)
    rows = ''.join(f'<div class="row"><dt>{l}</dt><dd>{show(vals.get(k))}</dd></div>' for l, k in SPEC)
    rel = ''.join(card(o, j, catname, up) for j, o in same[:4])
    parts = [it['name']] + [it[k] for k in ('maker',) if not tbd(it.get(k))] + ([f'{it["year"]}년 제조'] if not tbd(it.get('year')) else [])
    desc = ' · '.join(parts) + f' · {catname}. 가격과 세부 상태는 상담으로 안내해 드립니다.'
    title = f'{it["name"]}' + ('' if tbd(it.get('model')) else f' {it["model"]}') + f' | {catname} | {co["name"]}'
    return head(title, desc, url, up, co) + header(cats, up, it['category']) + f'''
<div class="wrap"><p class="crumb" style="font-size:13px;color:var(--sub);margin:22px 0 0"><a href="{up}equipment/">장비 둘러보기</a> › <a href="{up}category/{it["category"]}/">{html.escape(catname)}</a> › {html.escape(it["name"])}</p></div>
<section class="detail"><div class="wrap">
  <div class="dgrid">
    <div class="gallery">
      <div class="main"><img id="mainimg" src="{ps[0]}" alt="{html.escape(it["name"])}">{ex}</div>
      <div class="thumbs">{thumbs}</div>
    </div>
    <div class="dinfo">
      <span class="cat">{html.escape(catname)}</span>
      <h1>{html.escape(it["name"])}</h1>
      <p class="sub">{sub}</p>
      <div class="price"><span>가격</span><b>상담 문의</b></div>
      <div class="ctas">{ctas}</div>
    </div>
  </div>
  <div class="spec">
    <h2>장비 정보</h2>
    <dl>{rows}</dl>
    <p class="note">회색 [확인] 표시는 확인 중인 정보입니다. 가격과 세부 상태는 상담으로 안내해 드립니다.</p>
  </div>
</div></section>
''' + (f'''<section class="related"><div class="wrap"><h2>같은 분류 장비</h2><div class="grid">{rel}</div></div></section>
''' if rel else '') + footer(co) + '''
<div class="draft">시안 1-1 · 검토용 · 사진은 예시</div>
<script>
document.querySelectorAll('.thumbs button').forEach(function (b) {
  b.addEventListener('click', function () {
    document.getElementById('mainimg').src = b.getAttribute('data-src');
    document.querySelectorAll('.thumbs button').forEach(function (x) { x.classList.remove('on'); });
    b.classList.add('on');
  });
});
</script>
</body>
</html>
'''


def main():
    data = load('equipment.json')
    co = load('company.json')
    site = co['site_url'].rstrip('/')
    cats = data['categories']
    catmap = {c['slug']: c['name'] for c in cats}
    items = [it for it in data['items'] if it.get('status') != '숨김']
    ids = [it['id'] for it in items]
    if len(ids) != len(set(ids)):
        raise SystemExit('id가 겹칩니다')
    bad = [it['id'] for it in items if it['category'] not in catmap]
    if bad:
        raise SystemExit(f'분류가 없는 장비: {bad}')
    indexed = list(enumerate(items))
    counts = {c['slug']: sum(1 for it in items if it['category'] == c['slug']) for c in cats}

    # 1) 첫 화면용 데이터
    js = {'categories': cats, 'items': [{k: it[k] for k in ('id', 'name', 'category', 'year')} | {
        'photo': photos(it, i, '')[0][0], 'sample': photos(it, i, '')[1]} for i, it in indexed]}
    with open(os.path.join(ROOT, 'data', 'equipment.js'), 'w', encoding='utf-8') as f:
        f.write('/* 자동 생성 파일: tools/build_equipment.py 가 data/equipment.json 으로 만듭니다. 직접 고치지 마세요. */\n')
        f.write('window.EQUIPMENT_DATA = ' + json.dumps(js, ensure_ascii=False) + ';\n')

    # 2) 페이지 폴더 새로 만들기
    for d in ('equipment', 'category'):
        p = os.path.join(ROOT, d)
        if os.path.isdir(p):
            shutil.rmtree(p)
        os.makedirs(p)

    def write(path, text):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(text)

    write(os.path.join(ROOT, 'equipment', 'index.html'),
          list_page(f'장비 둘러보기 | {co["name"]}', '장비 둘러보기', '<a href="../draft-1-1.html">홈</a> › 장비 둘러보기',
                    indexed, cats, catmap, counts, co, '../', None, f'{site}/equipment/',
                    '피부·비만 레이저 의료장비 분류별 목록. 가격과 세부 상태는 상담으로 안내해 드립니다.'))
    for c in cats:
        sub = [(i, it) for i, it in indexed if it['category'] == c['slug']]
        write(os.path.join(ROOT, 'category', c['slug'], 'index.html'),
              list_page(f'{c["name"]} 장비 | {co["name"]}', c['name'],
                        f'<a href="../../draft-1-1.html">홈</a> › <a href="../../equipment/">장비 둘러보기</a> › {html.escape(c["name"])}',
                        sub, cats, catmap, counts, co, '../../', c['slug'], f'{site}/category/{c["slug"]}/',
                        f'{c["name"]} 장비 {len(sub)}종 목록. 가격과 세부 상태는 상담으로 안내해 드립니다.'))
    for i, it in indexed:
        same = [(j, o) for j, o in indexed if o['category'] == it['category'] and o['id'] != it['id']]
        write(os.path.join(ROOT, 'equipment', it['id'], 'index.html'),
              detail_page(it, i, cats, catmap, same, co, f'{site}/equipment/{it["id"]}/'))
    print(f'분류 페이지 {len(cats)}개, 상세 페이지 {len(items)}개, 전체 목록 1개를 만들었습니다.')


if __name__ == '__main__':
    main()
