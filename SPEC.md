# 10주년 뷔페 배치·예산 플래너 — 버전 공유 작업 지시서

## 배경
- 집반찬연구소 창립 10주년 행사(2026-12-11 19:00) 뷔페 배치·예산 플래너. 지금은 단일 HTML(index.html)이고 모든 상태가 브라우저 localStorage에만 저장된다.
- 장민희 팀장 결정: GitHub Pages(개인 계정 pkaso903-ted)로 게시하고, **버전(최대 5개)은 여는 사람 모두가 함께 저장·공유**한다.
- 원본 소스: src/template.html (CSS·JS 포함, 자리표시자 /*FONTS*/, __LOGO__, /*DB*/[] ), src/fonts.css, src/logo.txt, src/db.json. 지금 index.html 은 이 4개를 치환해 만든 결과물이다.

## 할 일
1. **빌드 스크립트** build.py: src 4개를 치환해 index.html 생성 (지금 index.html과 같은 결과가 나와야 함 — 먼저 diff로 확인).
2. **버전 공유 (Firestore)** — 이미 같은 계정의 다른 페이지(/Users/ted/orca/shanghai-2027/js/store.js)에서 쓰는 방식을 그대로 따른다.
   - firebaseConfig: shanghai-2027/js/store.js 의 daily-english-jmh 설정 그대로, Firebase JS SDK 10.12.5 (gstatic ESM import), signInAnonymously.
   - 문서 경로: `banquet10/6fbaf1s52qcicpjw78j2` (이 id는 그대로 사용, 16자 이상 규칙 때문). 필드: versions = {s1..s5: {name, memo, t(서버시각), by(브라우저별 임의 닉네임 또는 '익명'), data:{slots,hong,people,budget,cov}}}, updatedAt.
   - 규칙(에이전트가 별도로 반영 예정): banquet10/{planId} 는 익명 인증 + planId 16자 이상일 때 read/create/update, delete 불가.
   - **슬롯 단위 갱신**(updateDoc 의 점 경로 'versions.s3') — 다른 사람이 동시에 다른 슬롯을 저장해도 덮어쓰지 않게. 삭제는 해당 슬롯 필드만 deleteField().
   - onSnapshot 실시간 구독: 버전 목록 모달·비교표가 다른 사람 저장을 즉시 반영.
   - 덮어쓰기 전에, 그 슬롯이 마지막으로 본 이후 다른 사람이 바꿨으면 확인창("○○가 12:30에 바꿨어요. 덮어쓸까요?").
   - 첫 연결 시 문서가 없거나 versions가 비어 있으면, 지금 코드의 seedVersions() 기본 3개(추천 최저가안·노션 원안·토론 반영안)를 트랜잭션으로 한 번만 넣는다.
   - 오프라인·연결 실패 시: 기존 localStorage 방식으로 동작하고 상단에 "공유 저장소 연결 안 됨 — 이 브라우저에만 저장" 표시. 연결되면 "✔ 공유 저장소 연결됨 (버전은 모두에게 보여요)".
   - 배치 화면 편집 자체(slots·인원 등)는 지금처럼 각자 브라우저(localStorage)에 둔다. 공유되는 것은 버전 5칸뿐.
   - 버전 모달에 각 버전의 '저장한 사람(닉네임)·시각' 표시. 닉네임은 처음 저장할 때 한 번 묻고 localStorage에 기억.
   - 「💾 이 배치로 파일 저장」(bake)은 유지하되, 공유 모드일 때는 버전을 파일에 굽지 않아도 됨(굽더라도 공유 문서가 우선).
3. **검색엔진 차단**: <meta name="robots" content="noindex,nofollow">.
4. 그 외 화면·기능(드래그 배치, 실제 배치 보기, 구매 목록, 버전 비교표 등)은 **바꾸지 않는다**. 문구 톤 유지(한국어).
5. 테스트: Firestore 없이도(네트워크 차단) 페이지가 오류 없이 열리는지, 슬롯 저장·삭제 로직이 점 경로로만 쓰는지 코드 확인. 가능하면 로컬 정적 서버로 열어 콘솔 오류 0 확인.

## 금지
- git push, GitHub 저장소 생성, Pages 설정, Firebase 규칙 변경은 하지 않는다 (사용자 승인 후 에이전트가 진행).
- 로컬 커밋은 해도 된다.

## 완료 신호
- DONE.md 에 변경 파일 목록, 테스트 결과, 남은 문제를 적고 끝낸다.
