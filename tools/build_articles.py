#!/usr/bin/env python3
"""
장비 소식(글) 페이지 만들기
data/articles.json 을 읽어서 articles/<id>/index.html 을 만듭니다.
본문 블록 종류: p(문단), h2(소제목), pull(강조 문장), check(체크리스트 상자), fig(이미지), summary(정리 상자)
실행: python3 tools/build_articles.py   (build_equipment.py 다음에 실행)
"""
import html
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_equipment as be  # 상단 메뉴·하단·카드 모양을 함께 씀

ROOT = be.ROOT
UP = '../../'


def img(src, cls, label='예시 이미지'):
    return f'<div class="{cls}"><img src="{UP}{src}" alt=""><em class="ex">{label}</em></div>'


def body(blocks):
    out, n = [], 0
    for b in blocks:
        t = b['type']
        if t == 'h2':
            n += 1
            out.append(f'<h2><span>{n:02d}</span>{html.escape(b["text"])}</h2>')
        elif t == 'p':
            out.append(f'<p>{html.escape(b["text"])}</p>')
        elif t == 'pull':
            out.append(f'<p class="pull">{html.escape(b["text"])}</p>')
        elif t == 'check':
            lis = ''.join(f'<li>{html.escape(x)}</li>' for x in b['items'])
            out.append(f'<div class="checkbox"><b>{html.escape(b["title"])}</b><ul>{lis}</ul></div>')
        elif t == 'fig':
            out.append(img(b['src'], 'art-fig'))
        elif t == 'pair':
            cols = ''.join(f'<div class="pcol"><b>{html.escape(c["title"])}</b><ul>' + ''.join(f'<li>{html.escape(x)}</li>' for x in c['items']) + '</ul></div>' for c in b['cols'])
            out.append(f'<div class="pair">{cols}</div>')
        elif t == 'sources':
            lis = ''.join(f'<li><a href="{html.escape(x["url"])}" target="_blank" rel="noopener">{html.escape(x["title"])}</a></li>' for x in b['items'])
            out.append(f'<div class="sources"><b>{html.escape(b["title"])}</b><ul>{lis}</ul><p>{html.escape(b.get("note", ""))}</p></div>')
        elif t == 'summary':
            lis = ''.join(f'<li>{html.escape(x)}</li>' for x in b['items'])
            out.append(f'<div class="summary"><b>{html.escape(b["title"])}</b><ol>{lis}</ol></div>')
    return '\n'.join(out)


def main():
    arts = json.load(open(os.path.join(ROOT, 'data', 'articles.json'), encoding='utf-8'))['articles']
    eq = be.load('equipment.json')
    co = be.load('company.json')
    cats = eq['categories']
    catmap = {c['slug']: c['name'] for c in cats}
    items = [it for it in eq['items'] if it.get('status') != '숨김']
    pos = {it['id']: i for i, it in enumerate(items)}
    byid = {it['id']: it for it in items}
    site = co['site_url'].rstrip('/')
    for a in arts:
        if not a.get('blocks'):
            continue
        ctas = be.contact_links(co, f'[상담] {a["title"]}')
        if a.get('kakao_first'):
            ctas = [ctas[1]] + [ctas[0]] + ctas[2:]
            ctas[0] = ('main',) + ctas[0][1:]
            ctas[1] = ('',) + ctas[1][1:]
        btns = ''.join(f'<a class="{c}" href="{h}">{t}</a>' for c, h, t, s in ctas)
        rel = ''.join(be.card(byid[i], pos[i], catmap[byid[i]['category']], UP) for i in a.get('related', []) if i in byid)
        others = [o for o in arts if o['id'] != a['id']][:2]
        ocards = ''.join(
            f'<a class="post" href="{(UP + "articles/" + o["id"] + "/") if (o.get("blocks") or o.get("custom")) else o["blog_url"]}">'
            f'<div class="pimg"><img src="{UP}{o["cover"]}" alt=""><em class="ex">예시 이미지</em></div>'
            f'<div class="t"><small>{html.escape(o["tag"])}</small><h3>{html.escape(o["title"])}</h3></div></a>'
            for o in others)
        url = f'{site}/articles/{a["id"]}/'
        page = be.head(f'{a["title"]} | {co["name"]}', a['lead'], url, UP, co) + be.header(cats, UP) + f'''
<article>
  <div class="art-head"><div class="wrap">
    <p class="crumb" style="font-size:13px;color:var(--sub);margin:0 0 18px"><a href="{UP}draft-1-1.html">홈</a> › 장비 소식</p>
    <span class="art-tag">{html.escape(a["tag"])}</span>
    <h1>{html.escape(a["title"])}</h1>
    <p class="lead">{html.escape(a["lead"])}</p>
    <div class="art-meta">이너랩메드 · {html.escape(a["date"])}</div>
  </div></div>
  {img(a["cover"], "art-cover")}
  <div class="art-body">
{body(a["blocks"])}
  </div>
</article>
<div class="art-cta"><div class="box">
  <div><h3>{html.escape(a["cta_title"])}</h3><p>{html.escape(a["cta_text"])}</p></div>
  <div class="btns2">{btns}</div>
</div></div>
<p class="art-src">{html.escape(a.get("blog_label", "이 글은 이너랩메드 블로그에도 있습니다."))} <a href="{a["blog_url"]}">블로그에서 보기 →</a></p>
<section class="more-arts news"><div class="wrap"><h2>다른 장비 소식</h2><div class="list">{ocards}</div></div></section>
''' + (f'<section class="related" style="margin-top:64px"><div class="wrap"><h2>함께 보면 좋은 장비</h2><div class="grid">{rel}</div></div></section>\n' if rel else '') \
            + be.footer(co) + '\n<div class="draft">시안 1-1 · 검토용 · 사진은 예시</div>\n</body>\n</html>\n'
        d = os.path.join(ROOT, 'articles', a['id'])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, 'index.html'), 'w', encoding='utf-8') as f:
            f.write(page)
        print('만듦:', f'articles/{a["id"]}/')


if __name__ == '__main__':
    main()
