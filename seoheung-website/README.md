# 서흥유화 홈페이지 (www.shoiler.co.kr)

새한실리켐 사이트(sscc-website)와 같은 방식의 정적 사이트입니다. 플러그인·DB가 없어 보안 관리 부담이 적습니다.

- 내용 수정: `data/lang_ko.py`, `lang_en.py`, `lang_zh.py` (문구, 회사 정보, 연혁, 제품표, 증상별 가이드)
- 디자인: `assets/base.css`(새한과 공유) + `assets/seoheung.css`(서흥 색·전용 요소)
- 생성: `python3 build.py` → `site/` (게시용), `python3 build.py --staging` → `site-staging/` (shoiler.co.kr/test 미리보기, 검색 제외, 시안 띠)
- 언어: 한국어 `/`, 영어 `/en/`, 중국어 `/zh/`
- 진행 상황(2026-11-30): 한·영·중 1차 시안. "(확인)" 표시가 있는 제품 구분·사양·연혁·인증, 영문/중문 회사명, 위챗 ID는 확인 후 수정
