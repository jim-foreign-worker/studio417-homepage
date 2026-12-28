#!/usr/bin/env python3
"""모든 앱의 처리방침에 공통 문구를 넣는다. common.ko.html, common.en.html을 고친 뒤 저장소 맨 위에서 실행한다."""
import glob, re
S, E = '<!-- 공통 시작: _policy에서 고친다 -->', '<!-- 공통 끝 -->'
for f in sorted(set(glob.glob('*/privacy/index.html') + glob.glob('ko/*/privacy/index.html')) - {'ko/privacy/index.html'}):
    common = open(f"_policy/common.{'ko' if f.startswith('ko/') else 'en'}.html").read().strip()
    s = open(f).read()
    new, n = re.subn(re.escape(S) + '.*?' + re.escape(E), lambda m: f'{S}\n{common}\n{E}', s, flags=re.S)
    assert n == 1, f
    open(f, 'w').write(new)
    print('적용', f)
