#!/usr/bin/env python3
"""src/ 4개 파일을 치환해 index.html 생성."""
from pathlib import Path

root = Path(__file__).parent
src = root / 'src'
t = (src / 'template.html').read_text(encoding='utf-8')
parts = {
    '/*FONTS*/': (src / 'fonts.css').read_text(encoding='utf-8'),
    '__LOGO__': (src / 'logo.txt').read_text(encoding='utf-8'),
    '/*DB*/[]': (src / 'db.json').read_text(encoding='utf-8'),
}
for k, v in parts.items():
    assert t.count(k) == 1, f'자리표시자 {k} 가 정확히 1번 있어야 함'
    t = t.replace(k, v)
(root / 'index.html').write_text(t, encoding='utf-8')
print('index.html', len(t.encode()), 'bytes')
