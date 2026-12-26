# 장비 데이터 수정 안내

홈페이지의 장비 정보는 모두 `data/equipment.json` 파일 하나에서 나옵니다.
이 파일을 고치면 첫 화면 장비 목록, 분류 페이지, 장비 상세 페이지가 함께 바뀝니다.
(GitHub에서 고쳐 저장하면 1~2분 뒤 자동으로 다시 만들어집니다.)

## 분류 (categories)
대표님 구글 드라이브 '장비 사진' 폴더의 분류 8개를 그대로 씁니다.

| slug (주소) | 화면 이름 | 드라이브 폴더 |
|---|---|---|
| laser | 레이저 | 01 레이저 |
| lifting | 리프팅 | 02 리프팅장비 |
| ipl | IPL | 03 IPL |
| hair-removal | 제모 레이저 | 04 제모레이저 |
| needle-rf | 니들 RF | 05 니들RF |
| body | 비만 | 06 비만장비 |
| skin-care | 피부관리 | 07 피부관리장비 |
| co2 | CO2 · 프락셔널 | 08 CO2, CO2프락셔널 |

## 장비 칸 설명 (items)

| 칸 | 뜻 |
|---|---|
| id | 주소에 쓰이는 이름 (영어·숫자·-). 한 번 정하면 바꾸지 않기 |
| name | 장비명 |
| category | 위 분류의 slug |
| model / maker / year | 모델명 / 제조사 / 제조 연도 |
| type / handpiece / usage | 방식 / 핸드피스 / 사용량 |
| kind | 새 장비 / 중고 |
| condition / inspection | 상태 / 점검 여부 (확인된 표현만) |
| status | 판매 중 / 판매 완료 / 숨김 (숨김이면 목록에서 빠짐) |
| price | 공개하지 않고 "상담 문의" |
| photos | 진짜 사진 파일 이름 목록. 비어 있으면 예시 사진이 "예시" 표시와 함께 나옴 |

## 사진 넣는 법
1. 사진을 `images/equipment/<id>/` 폴더에 넣습니다. 예: `images/equipment/picoplus/1.jpg`
2. 그 장비의 `photos` 에 파일 이름을 적습니다. 예: `"photos": ["1.jpg", "2.jpg"]`
3. 첫 번째 사진이 목록 카드와 상세 페이지 큰 사진이 됩니다.

## 규칙
- 모르는 칸은 `[확인]` 으로 둡니다. 화면에 회색으로 보입니다.
- 상태 칸에 "새것 같은", "완벽한 상태", "최상" 같은 확인 안 된 표현은 쓰지 않습니다.
- 회사 연락처는 `data/company.json` 에 적습니다.
- `data/equipment.js` 는 자동으로 만들어지는 파일이라 직접 고치지 않습니다.

## 페이지 주소
- 전체 목록: `equipment/`
- 분류 목록: `category/<slug>/` 예: `category/laser/`
- 상세: `equipment/<id>/` 예: `equipment/picoplus/`
