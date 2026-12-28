#!/usr/bin/env python3
"""Build site/index.html from source/template.html, recipes.json and search.json."""
import json, pathlib
src = pathlib.Path(__file__).parent
out = src.parent / 'site' / 'index.html'
t = (src / 'template.html').read_text()
d = json.loads((src / 'recipes.json').read_text())
s = json.loads((src / 'search.json').read_text())
out.write_text(t.replace('__DATA__', json.dumps(d, ensure_ascii=False)).replace('__SEARCH__', json.dumps(s, ensure_ascii=False)))
print('wrote', out, out.stat().st_size, 'bytes')
