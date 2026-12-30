# studio417.com

Studio417 회사 홈페이지(GitHub Pages, `main`에 올리면 바로 반영).

- `index.html`: 홈(영어, 기본)
- `ko/`: 한국어 홈과 처리방침. 문구를 바꾸면 두 언어를 함께 고친다.
- `delete/`, `ko/delete/`: 세 앱의 계정·데이터 삭제 안내(`#money`, `#nest`, `#baby`).
- `terms/`, `ko/terms/`: 모든 앱에 함께 적용되는 이용약관. 앱 이름 없이 쓴다. 고칠 때는 두 언어를 함께 고치고 시행일도 바꾼다.
- `moneybook/`, `password-nest/`, `baby-vaccine-book/`와 `ko/` 아래 같은 폴더의 나머지 주소(첫 주소, `delete/`, `terms/`)는 통합 페이지로 넘기기만 한다.
- 옛 사이트(moneybookplus.com, password-nest-site, baby-vaccine-book.web.app)는 배포된 앱과 스토어가 쓰므로 지우지 않는다. password-nest-site의 `share.json`은 앱이 읽는다.
- `support/`, `ko/support/`: 세 앱 통합 고객 지원(`#money`, `#nest`, `#baby`). 도움말은 여기만 고친다. 앱별 `moneybook/`, `password-nest/`, `baby-vaccine-book/` 첫 주소는 이 페이지로 넘긴다.
- `moneybook/privacy/`, `password-nest/privacy/`, `baby-vaccine-book/privacy/`와 `ko/` 아래 같은 주소: 앱별 처리방침. 고칠 때는 두 언어를 함께 고치고 시행일도 바꾼다.
- `_policy/`: 앱별 처리방침 맨 아래에 들어가는 공통 사항. `common.ko.html`, `common.en.html`을 고친 뒤 `python3 _policy/apply.py`를 실행한다. 여기에는 특정 앱을 쓰지 않는다.
- `privacy/`, `ko/privacy/`: 앱별 처리방침으로 가는 목록. `privacy.html`은 이 페이지로 넘긴다.
- `app/<앱>.json`: 배포된 앱이 읽는 업데이트 안내 파일. `latest`는 스토어에 실제로 나온 뒤에 올리고, `minimum`(강제 업데이트)은 매번 사용자 허가를 받는다. 지우거나 옮기지 않는다.
- `<앱>/contact/`, `ko/<앱>/contact/`: 앱별 문의 페이지. 운영 대시보드의 문의 양식으로 바로 넘긴다(자바스크립트가 꺼져 있으면 양식 링크와 메일 주소가 보인다). 앱이 `?platform=&v=&lang=`을 붙여 연다. 배포된 앱이 쓰므로 주소를 바꾸지 않는다. 문의 방법과 보내면 안 되는 정보는 여기, 자주 묻는 질문은 `support/`에 둔다.
- `contact/`, `ko/contact/`: 예전 주소. `?app=`이 있으면 앱별 페이지로 넘기고, 없으면 앱을 고르게 한다. 지우지 않는다.
- `404.html`: 없는 주소
- `CNAME`: 도메인. 지우면 studio417.com 연결이 끊긴다.

표시하는 이메일은 studio417developer@gmail.com으로 통일한다.
