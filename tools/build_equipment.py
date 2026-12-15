#!/usr/bin/env python3
"""
장비 상세 페이지 만들기
data/equipment.json 과 data/company.json 을 읽어서
equipment/<id>/index.html 을 장비마다 하나씩 만듭니다.

실행: python3 tools/build_equipment.py
(장비 데이터를 고친 뒤 한 번 실행하면 상세 페이지가 새로 만들어집니다.)
"""
import html
import json
import os
import re
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'equipment')


def load(name):
    with open(os.path.join(ROOT, 'data', name), encoding='utf-8') as f:
        return json.load(f)


def is_tbd(v):
    return v is None or str(v).strip() == '' or re.fullmatch(r'\[.*\]', str(v).strip()) is not None


def show(v):
    s = '[확인]' if v is None or str(v).strip() == '' else str(v)
    e = html.escape(s)
    return f'<span class="eq-tbd">{e}</span>' if is_tbd(s) else e


def contact_buttons(co, item_name):
    out = []
    phone = co.get('phone')
    if is_tbd(phone):
        out.append('<span class="ct-btn ct-off">전화 <small>[전화번호]</small></span>')
    else:
        tel = re.sub(r'[^0-9+]', '', phone)
        out.append(f'<a class="ct-btn ct-main" href="tel:{tel}">전화 상담 <small>{html.escape(phone)}</small></a>')
    kakao = co.get('kakao_url')
    if is_tbd(kakao):
        out.append('<span class="ct-btn ct-off">카카오톡 <small>[카카오톡 채널]</small></span>')
    else:
        out.append(f'<a class="ct-btn" href="{html.escape(kakao)}" target="_blank" rel="noopener">카카오톡 상담</a>')
    email = co.get('email')
    if is_tbd(email):
        out.append('<span class="ct-btn ct-off">이메일 <small>[이메일]</small></span>')
    else:
        subj = html.escape(f'[장비 문의] {item_name}')
        out.append(f'<a class="ct-btn" href="mailto:{html.escape(email)}?subject={subj}">이메일 문의</a>')
    return '\n'.join(out)


def description(it):
    parts = []
    name = it['name'] + ('' if is_tbd(it.get('model')) else f"({it['model']})")
    parts.append(name)
    for k, suffix in (('maker', ''), ('year', '년 제조'), ('type', '')):
        if not is_tbd(it.get(k)):
            parts.append(f"{it[k]}{suffix}")
    return ' · '.join(parts) + '. 가격과 세부 상태는 상담으로 안내해 드립니다.'


ROWS = [
    ('장비명', 'name'), ('모델명', 'model'), ('제조사', 'maker'), ('제조 연도', 'year'),
    ('분류', 'category'), ('방식', 'type'), ('구분', 'kind'), ('핸드피스', 'handpiece'),
    ('사용량', 'usage'), ('상태', 'condition'), ('점검 여부', 'inspection'), ('판매 상태', 'status'),
]


def page(it, co):
    title_bits = [it['name']]
    if not is_tbd(it.get('model')):
        title_bits.append(it['model'])
    title = ' '.join(title_bits) + f" | {co['name']}"
    desc = description(it)
    url = f"{co['site_url'].rstrip('/')}/equipment/{it['id']}/"
    sold = it.get('status') == '판매 완료'
    robots = '<meta name="robots" content="noindex, nofollow">\n' if co.get('preview') else ''
    photo = (f'<img src="../../{html.escape(it["photo"])}" alt="{html.escape(it["name"])}">'
             if it.get('photo') else '<span>사진 준비 중</span>')
    rows = '\n'.join(f'<div class="eq-row"><dt>{label}</dt><dd>{show(it.get(key))}</dd></div>' for label, key in ROWS)
    sub = ' · '.join(show(it.get(k)) for k in ('model', 'maker', 'year'))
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
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../../css/equipment.css">
</head>
<body class="eq-page">
<main class="eq-wrap">
  <nav class="eq-crumb"><a href="../../equipment-preview.html">보유 장비</a> <span>›</span> {html.escape(it['name'])}</nav>
  <div class="eq-detail{' is-sold' if sold else ''}">
    <div class="eq-photo eq-photo-lg">{photo}{'<em class="eq-sold">판매 완료</em>' if sold else ''}</div>
    <div class="eq-info">
      <p class="eq-cat">{show(it.get('category'))}</p>
      <h1 class="eq-title">{html.escape(it['name'])}</h1>
      <p class="eq-model">{sub}</p>
      <p class="eq-price-box">가격 <strong>{html.escape(it.get('price') or '상담 문의')}</strong></p>
      <div class="ct-box">
        <p class="ct-label">이 장비 상담하기</p>
        {contact_buttons(co, it['name'])}
      </div>
    </div>
  </div>
  <section class="eq-spec">
    <h2>장비 정보</h2>
    <dl>
{rows}
    </dl>
    <p class="eq-note">회색 [확인] 표시는 확인 중인 정보입니다. 가격과 세부 상태는 상담으로 안내해 드립니다.</p>
  </section>
  <p class="eq-back"><a href="../../equipment-preview.html">← 장비 목록으로</a></p>
</main>
</body>
</html>
'''


def main():
    data = load('equipment.json')
    co = load('company.json')
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    ids = set()
    n = 0
    for it in data['items']:
        if it.get('status') == '숨김':
            continue
        if it['id'] in ids:
            raise SystemExit(f"id가 겹칩니다: {it['id']}")
        ids.add(it['id'])
        d = os.path.join(OUT, it['id'])
        os.makedirs(d)
        with open(os.path.join(d, 'index.html'), 'w', encoding='utf-8') as f:
            f.write(page(it, co))
        n += 1
    print(f'상세 페이지 {n}개를 만들었습니다.')


if __name__ == '__main__':
    main()
