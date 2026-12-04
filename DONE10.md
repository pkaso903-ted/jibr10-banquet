# DONE10 — 10차: 홍소육 v4 (국내산 삼겹 18kg, 1인 200g)

## 한 일 (src/template.html → index.html)
- `const HONG`에 v4를 사양 그대로 추가함: `국내산 삼겹 도매 18kg (1인 200g)`, r01×18 · x04×9 · x06×7 · x05×3 · x08×2 · x09×3, extra 30,000. v1~v3는 그대로 둠.
- 다른 코드는 바꾸지 않음. 선택 상자, 금액, 비교표, 장보기, 저장 검증(cleanData가 HONG 키로 확인)이 모두 HONG을 직접 읽으므로 v4가 자동으로 반영됨.
- src/db.json은 건드리지 않음. 작업 중인 db.json 변경이 섞이지 않도록 index.html은 **커밋된 db.json(HEAD)** 으로 빌드함(build.py와 같은 치환). 그래서 index.html의 차이는 HONG 한 줄뿐임.

## 검증 (헤드리스 Chromium, 외부 네트워크 차단, 운영 Firestore 미사용)
- 홍소육 선택 상자: v1·v2·v3·v4가 보임. v4를 고르면 금액이 ₩515,580으로 나옴(HEAD db.json 가격으로 따로 계산해도 515,580).
- 새로고침 후에도 v4가 유지됨(localStorage).
- 저장 버전 `hong:'v4'`: cleanData가 v4를 그대로 유지함(모르는 키는 v1로 바뀜). loadVer로 열면 선택 상자가 v4, 금액이 ₩515,580.
- shortName(v4.n)은 「국내산 삼겹 도매」. 실제 배치 보기의 홍소육 박스 문구가 v1과 똑같고 크기도 같음(1600·800·360px). 편집 화면에서 선택 상자가 홍소육 박스 밖으로 넘치지 않음.
- pageerror 0. 콘솔 오류는 네트워크를 막아 생긴 「Failed to load resource」(Firebase 요청)뿐임.

## 남은 점
- shortName이 괄호와 「18kg」를 지우므로, 실제 배치 보기에서 v1과 v4가 똑같이 「국내산 삼겹 도매」로 보임. 차이 강조 모드에서 v1↔v4를 비교하면 「이전: 국내산 삼겹 도매」로 나와 구분되지 않음. 사양 범위 밖이라 고치지 않음.
- 실제 배치 보기의 홍소육 박스가 세로로 4px 넘침(scrollHeight 54 / 50). 이전부터 있던 것이며 v1과 같음.
- 실제 Firestore 공유 버전과 인쇄는 확인하지 않음.
