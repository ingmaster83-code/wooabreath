# 우아호흡 (wooabreath)

화면 애니메이션을 따라 숨 쉬는 호흡 타이머(자체 제작 CSS/JS, 소리는 WebAudio 합성, 외부 자료·API 없음). https://wooabreath.wooahouse.com
- `scripts/build_site.py` — 호흡법 6개(복식·4-7-8·박스·공명·한숨·입술 오므리기), 목적별 5개, 홈 타이머. 연습 시간은 localStorage에만 저장.
- 의학적 조언이 아님을 푸터·각 페이지에 명시(심장·호흡기 질환·임신 시 상담 안내, 정신건강 상담전화 1577-0199·109). 효능을 단정하는 표현을 쓰지 말 것.
- Actions: push 시 빌드. 네이버 토큰은 `scripts/common.py` `NAVER_TOKEN`.
