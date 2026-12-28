# studio417.com

Studio417 회사 홈페이지(GitHub Pages, `main`에 올리면 바로 반영).

- `index.html`: 홈(영어, 기본)
- `ko/`: 한국어 홈과 처리방침. 문구를 바꾸면 두 언어를 함께 고친다.
- `privacy.html`: 앱별 개인정보 처리방침과 지원 링크. 앱에서는 `#money`, `#nest`, `#baby`로 연결한다(한국어는 `ko/privacy.html`).
- `password-nest/`, `ko/password-nest/`: Password Nest 도움말, 처리방침(`privacy/`), 데이터 삭제(`delete/`). 2026-12-28에 password-nest 저장소의 `site/` 원문을 옮겼다. 배포된 앱이 옛 사이트의 `share.json`과 `/privacy/`를 읽으므로 옛 사이트는 지우지 않는다.
- `moneybook/`, `baby-vaccine-book/`와 `ko/` 아래 같은 폴더: 두 앱의 도움말, 처리방침, 약관(머니북), 데이터 삭제. 2026-12-28에 moneybookplus.com과 baby-vaccine-book.web.app에서 복제했다. 배포된 앱과 스토어가 옛 주소를 쓰므로 옛 사이트는 지우지 않고, 링크를 모두 옮길 때까지 내용은 양쪽을 함께 고친다. 접종수첩 영어 도움말은 한국어판을 번역한 것이다.
- `support/`, `ko/support/`: 세 앱 통합 고객 지원(`#money`, `#nest`, `#baby`). 도움말은 여기만 고친다. 앱별 `moneybook/`, `password-nest/`, `baby-vaccine-book/` 첫 주소는 이 페이지로 넘긴다.
- `_policy/`: 처리방침 공통 문구. `common.ko.html`과 `common.en.html`을 고친 뒤 `python3 _policy/apply.py`를 실행하면 모든 앱의 처리방침에 들어간다. 특정 앱 이야기는 여기에 쓰지 않고 앱별 처리방침 앞부분에 쓴다. 고치면 시행일도 바꾼다.
- `404.html`: 없는 주소
- `CNAME`: 도메인. 지우면 studio417.com 연결이 끊긴다.

표시하는 이메일은 studio417developer@gmail.com으로 통일한다.
