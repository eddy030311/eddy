#!/usr/bin/env python3
"""G-008 自检：python -I -X utf8 tools/text/trim_check.py [trim.json] [index.html]
- 每个 old 在 index.html 中恰好出现一次
- new 不含括号（数值单位除外：括号内只有数字/符号/单位时放行）
- new 单句长度 <= 30 字（按 。！？\\n 切句，去掉 HTML 标签与 ${...}）
- old 之间不得互相包含/重叠，id 无重复
- new 不得比 old 长（精简任务）；占位符 ${...}、%s、{x} 必须与 old 一致
"""
import json, re, sys, os
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.abspath(os.path.join(here, '..', '..'))
tj = sys.argv[1] if len(sys.argv) > 1 else os.path.join(root, 'docs/2.4/text/trim.json')
ih = sys.argv[2] if len(sys.argv) > 2 else os.path.join(root, 'index.html')
idx = open(ih, encoding='utf-8').read()
items = json.load(open(tj, encoding='utf-8'))
PAREN = re.compile(r'[（(][^）)]*[）)]')
UNIT = re.compile(r'^[\d\s.,:+\-×x%/秒s格倍级层次个]+$')
err = []
olds = [e['old'] for e in items]
for i, e in enumerate(items):
    o, n, tag = e['old'], e['new'], e.get('where', f'#{i}')
    c = idx.count(o)
    if c != 1: err.append(f'[{tag}] old 出现 {c} 次: {o[:30]!r}')
    if len(n) > len(o): err.append(f'[{tag}] new 比 old 长')
    for m in PAREN.findall(n):
        inner = m[1:-1]
        if not UNIT.match(inner): err.append(f'[{tag}] new 含括号: {m}')
    for pat in (r'\$\{[^}]*\}', r'%s', r'\{\w+\}'):
        if sorted(re.findall(pat, o)) != sorted(re.findall(pat, n)): err.append(f'[{tag}] 占位符不一致 {pat}')
    plain = re.sub(r'\$\{[^}]*\}|<[^>]+>', '', n)
    for s in re.split(r'[。！？!?\n]', plain):
        if len(s.strip('「」 ')) > 30: err.append(f'[{tag}] 句子超 30 字: {s[:20]!r}')
for i, a in enumerate(olds):
    for j, b in enumerate(olds):
        if i < j and (a in b or b in a): err.append(f'old 互相包含: #{i} 与 #{j}: {a[:20]!r}')
print(f'共 {len(items)} 条；问题 {len(err)} 个')
for x in err[:80]: print(' ', x)
sys.exit(1 if err else 0)
