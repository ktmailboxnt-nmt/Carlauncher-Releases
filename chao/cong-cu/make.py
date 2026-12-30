#!/usr/bin/env python3
"""Đổi các dòng `nhóm|điều kiện|tiêu đề|dòng phụ` thành mục trong bank.json.
  make.py <bank.json> <cau-moi.txt> [--today YYYY-MM-DD]
Thêm vào đầu kho, bỏ câu trùng, bỏ câu hết hạn, giữ tối đa 400 câu (cắt câu thường cũ nhất, không cắt câu lễ), tăng `ver`.
Luôn chạy check.py sau đó. Cú pháp: xem README.md."""
import json, sys, hashlib, datetime, os
KEEP = 400
def cond(o, s):
    for part in filter(None, (x.strip() for x in s.split(';'))):
        k, _, v = part.partition('=')
        if k == 'first': o['first'] = True
        elif k in ('p', 'w'): o[k] = v.split(',')
        elif k == 'dow': o[k] = [int(x) for x in v.split(',')]
        elif k == 'gap': o[k] = int(v)
        elif k == 'le':
            key, _, r = v.partition(':'); i = r.index('-', 1); o['le'] = key; o['d'] = [int(r[:i]), int(r[i+1:])]
        elif k in ('from', 'to'): o[k] = v
        else: sys.exit(f'điều kiện lạ: {part}')
def main():
    path, src = sys.argv[1:3]
    today = sys.argv[sys.argv.index('--today') + 1] if '--today' in sys.argv else datetime.date.today().isoformat()
    old = json.load(open(path)) if os.path.exists(path) else {'ver': 0, 'lines': []}
    seen = {l['t'] for l in old['lines'] + old.get('bye', [])}; new = []
    for n, row in enumerate(open(src), 1):
        row = row.rstrip('\n')
        if not row.strip() or row.startswith('#'): continue
        f = row.split('|')
        if len(f) != 4: sys.exit(f'dòng {n}: cần đúng 4 cột')
        if f[2] in seen: print('trùng, bỏ:', f[2]); continue
        seen.add(f[2]); o = {'id': hashlib.sha1(f[2].encode()).hexdigest()[:8], 'g': f[0]}; cond(o, f[1]); o['t'] = f[2]; o['s'] = f[3]; new.append(o)
    # câu tạm biệt (nhóm bye) để riêng ở "bye": app cũ không biết nhóm này, để chung nó sẽ chào "tạm biệt" lúc mở máy
    bye = [l for l in [x for x in new if x['g'] == 'bye'] + old.get('bye', []) if l.get('to', '9999') >= today]
    lines = [l for l in [x for x in new if x['g'] != 'bye'] + old['lines'] if l.get('to', '9999') >= today]
    extra = len(lines) - KEEP
    for i in range(len(lines) - 1, -1, -1):
        if extra <= 0: break
        if lines[i]['g'] in ('ngo', 'tinh', 'hoi'): del lines[i]; extra -= 1
    out = {'ver': old['ver'] + 1, 'date': today, 'lines': lines}
    with open(path, 'w') as f:
        f.write('{"ver": %d, "date": "%s", "lines": [\n' % (out['ver'], today))
        f.write(',\n'.join(json.dumps(l, ensure_ascii=False) for l in lines))
        f.write('\n], "bye": [\n'); f.write(',\n'.join(json.dumps(l, ensure_ascii=False) for l in bye)); f.write('\n]'); f.write(', "tet": ' + json.dumps(old.get('tet', []), ensure_ascii=False) if old.get('tet') else ''); f.write('}\n')   # câu Tết ta giữ nguyên
    print(f'thêm {len(new)}, tổng {len(lines)} + {len(bye)} câu tạm biệt, ver {out["ver"]}')
main()
