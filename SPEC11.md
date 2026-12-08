# SPEC11 — 구매처별 합계를 재료 단위로 나눠 계산

## 문제
src/template.html calc()에서
- `addCh('S1',hongP)` : 홍소육 전체가 12/10 청라점으로 잡힘 (실제로는 r101 오겹·r81 노추·r82 빙탕이 ch 'ON')
- `chOf(x)`가 bundle이면 무조건 'S1' → 세트 안의 쿠팡 재료(ch 'ON', 예: r83 육회, r92 로제, r103 닭다리살, r102 잼버터, r104 파슬리, r90 날치알, r91 파마산)가 청라점으로 잡힘
결과: 「구매처별 → 온라인 주문」이 422,980원으로 나오지만 실제 쿠팡은 801,520원(③ 기준).

## 바꿀 것 (계산 표시만, 합계·카테고리 합계는 그대로)
1. 헬퍼 추가: `splitCh(x, qty)` → {ch: 금액} 객체. bundle이면 parts를 재귀로 펼쳐 각 raw의 `x.ch` 기준 `price*q*qty`, bundle 아니면 {chOf(x): priceOf(x)*qty}. (priceOf가 할인 등 반영하면 raw는 priceOf 사용)
2. calc(): `addCh('S1',hongP)` → HONG[S.hong].parts를 raw ch별로 addCh, extra는 'S1'.
3. calc(): supply 아닌 항목의 `addCh(chOf(x),cost)` → splitCh 결과로 addCh. supply는 기존처럼 `_sup`.
4. `on.push(x.nm)` 판단도: 세트 안에 ON 재료가 있으면 on 목록에 포함(이름은 세트명). 홍소육에 ON 재료 있으면 '홍소육(쿠팡 재료)'도 on에.
5. 구매처별 금액의 합은 여전히 음식·음료 합계와 같아야 함(반올림 차이 없게 Math.round 한 번만).
6. 구매 목록 표(lines/groups, 618행 근처)는 이미 raw 단위면 그대로 둘 것. 확인만.

## 검증
- `python3 build.py` 후 index.html에서 ③ 슬롯(아래 JSON)을 넣었을 때 온라인 주문 = 801,520, 청라점(S1) + 당일(S2) + 온라인 = 2,782,056 이 되도록 node로 calc 로직을 간단 검증하거나 계산 근거를 DONE11.md에 적기.
- 다른 화면(비교표·버전) 깨지지 않게.
- 커밋 메시지: "구매처별 합계를 세트·홍소육 재료 단위로 분리". push는 하지 말 것(내가 함).
