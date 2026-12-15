/*
 * 장비 목록 표시 스크립트
 * data/equipment.json 을 읽어서 data-equipment-list 가 붙은 칸에 카드로 보여줍니다.
 * 장비 내용을 바꾸려면 이 파일이 아니라 data/equipment.json 을 고치세요.
 */
(function () {
  var DATA_URL = 'data/equipment.json';

  // [확인] 같은 대괄호 값은 회색으로 표시해 아직 비어 있는 칸임을 알려 줌
  function val(v) {
    var s = (v === undefined || v === null || v === '') ? '[확인]' : String(v);
    var esc = s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
    return /^\[.*\]$/.test(s) ? '<span class="eq-tbd">' + esc + '</span>' : esc;
  }

  function row(label, v) {
    return '<div class="eq-row"><dt>' + label + '</dt><dd>' + val(v) + '</dd></div>';
  }

  function card(it) {
    var sold = it.status === '판매 완료';
    var photo = it.photo
      ? '<img src="' + it.photo + '" alt="' + it.name + '" loading="lazy">'
      : '<span>사진 준비 중</span>';
    return '' +
      '<article class="eq-card' + (sold ? ' is-sold' : '') + '" data-category="' + it.category + '">' +
        '<div class="eq-photo">' + photo + (sold ? '<em class="eq-sold">판매 완료</em>' : '') + '</div>' +
        '<div class="eq-body">' +
          '<p class="eq-cat">' + val(it.category) + '</p>' +
          '<h3 class="eq-name"><a href="equipment/' + encodeURIComponent(it.id) + '/">' + val(it.name) + '</a></h3>' +
          '<p class="eq-model">' + val(it.model) + ' · ' + val(it.maker) + '</p>' +
          '<dl>' +
            row('제조 연도', it.year) +
            row('방식', it.type) +
            row('핸드피스', it.handpiece) +
            row('사용량', it.usage) +
            row('상태', it.condition) +
            row('점검 여부', it.inspection) +
          '</dl>' +
          '<p class="eq-price">가격 <strong>' + val(it.price || '상담 문의') + '</strong></p>' +
          '<a class="eq-more" href="equipment/' + encodeURIComponent(it.id) + '/">자세히 보기 →</a>' +
        '</div>' +
      '</article>';
  }

  function render(box, items) {
    var cats = ['전체'];
    items.forEach(function (it) { if (cats.indexOf(it.category) < 0) cats.push(it.category); });

    var chips = cats.map(function (c, i) {
      return '<button type="button" class="eq-chip' + (i === 0 ? ' on' : '') + '" data-cat="' + c + '">' + c + '</button>';
    }).join('');

    box.innerHTML =
      '<div class="eq-chips">' + chips + '</div>' +
      '<p class="eq-count"></p>' +
      '<div class="eq-grid">' + items.map(card).join('') + '</div>';

    function apply(cat) {
      var n = 0;
      box.querySelectorAll('.eq-card').forEach(function (el) {
        var show = cat === '전체' || el.getAttribute('data-category') === cat;
        el.hidden = !show;
        if (show) n++;
      });
      box.querySelector('.eq-count').textContent = '장비 ' + n + '개';
    }

    box.querySelectorAll('.eq-chip').forEach(function (b) {
      b.addEventListener('click', function () {
        box.querySelectorAll('.eq-chip').forEach(function (x) { x.classList.remove('on'); });
        b.classList.add('on');
        apply(b.getAttribute('data-cat'));
      });
    });
    apply('전체');
  }

  document.addEventListener('DOMContentLoaded', function () {
    var boxes = document.querySelectorAll('[data-equipment-list]');
    if (!boxes.length) return;
    fetch(DATA_URL, { cache: 'no-cache' })
      .then(function (r) { return r.json(); })
      .then(function (data) {
        // "목록에서 빼기"를 원하면 status 를 "숨김"으로 적으면 됨
        var items = (data.items || []).filter(function (it) { return it.status !== '숨김'; });
        boxes.forEach(function (box) { render(box, items); });
      })
      .catch(function () {
        boxes.forEach(function (box) {
          box.innerHTML = '<p class="eq-error">장비 목록을 불러오지 못했어요. 잠시 후 다시 열어 주세요.</p>';
        });
      });
  });
})();
