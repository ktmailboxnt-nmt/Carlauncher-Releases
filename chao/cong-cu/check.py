#!/usr/bin/env python3
"""Kiểm kho câu trước khi đưa lên mạng: check.py <bank.json>. Lỗi → thoát mã 1, KHÔNG được đưa lên."""
import json, sys, re, collections
P = {'sang','trua','chieu','toi','khuya'}; W = {'mua','giong','sapmua','suong','nong','lanh','uv','dep','may'}
G = {'ngo','tinh','hoi','troi','luc','le'}
LE = {'tettay','valentine','pnqt','gpmn','laodong','thieunhi','quockhanh','pnvn','nhagiao','noel','tet','ramgieng','gioto','vulan','trungthu','ongtao'}
FIELDS = {'id','g','t','s','p','w','dow','gap','first','le','d','from','to'}
BAD = re.compile(r'https?:|www\.|\bchết\b|tai nạn|chính trị|\bđảng\b|cờ bạc|quảng cáo|mua ngay|khuyến mãi|\d{9,}', re.I)
b = json.load(open(sys.argv[1])); err = []; ids = set(); ts = set()
def full(s): return s.replace('{ten}', 'anh Tâm').replace('{t}', '30').replace('{n}', '10').replace('{gio}', '15')
for l in b['lines'] + b.get('bye', []):
    is_bye = l in b.get('bye', [])
    e = lambda m: err.append(f"{l.get('t')!r}: {m}")
    if set(l) - FIELDS: e(f'trường lạ {set(l) - FIELDS}')
    if l.get('g') not in ({'bye'} if is_bye else G): e('nhóm sai')
    if is_bye and (len(full(l['t'])) > 38 or len(full(l.get('s', ''))) > 46): e('câu tạm biệt phải ngắn (tiêu đề ≤ 38, dòng phụ ≤ 46), màn chỉ sáng khoảng 2 giây')
    if l['id'] in ids: e('trùng id')
    if l['t'] in ts: e('trùng câu')
    ids.add(l['id']); ts.add(l['t'])
    if not 4 <= len(full(l['t'])) <= 44: e(f"tiêu đề {len(full(l['t']))} ký tự (tối đa 44)")
    if len(full(l.get('s', ''))) > 52: e(f"dòng phụ {len(full(l['s']))} ký tự (tối đa 52)")
    if set(l.get('p', [])) - P: e('buổi sai')
    if set(l.get('w', [])) - W: e('thời tiết sai')
    if any(d not in range(2, 9) for d in l.get('dow', [])): e('thứ phải 2…8 (8 = Chủ Nhật)')
    if 'le' in l and (l['le'] not in LE or not -6 <= l['d'][0] <= l['d'][1] <= 20): e('lễ / khoảng ngày sai')
    if l['g'] == 'le' and 'le' not in l: e('nhóm le phải có le=')
    if l['g'] == 'troi' and 'w' not in l: e('nhóm troi phải có w=')
    x = l['t'] + ' ' + l.get('s', '')
    if set(re.findall(r'\{(\w+)\}', x)) - {'ten','t','n','gio'}: e('ô điền lạ')
    if '{n}' in x and 'le' not in l: e('{n} chỉ dùng cho câu lễ')
    if '{n}' in x and l['d'][0] < 1: e('{n} cần còn ít nhất 1 ngày')
    if '{gio}' in x and l.get('w') != ['sapmua']: e('{gio} chỉ dùng với w=sapmua')
    if '{t}' in x and 'w' not in l: e('{t} cần điều kiện w=')
    if BAD.search(x): e('có từ / link không được dùng')
    if re.search(r'\bem\b', re.sub(r'(chị|trẻ) em\b|\bem (nhỏ|bé)', '', x), re.I): e('xe xưng "mình", không xưng "em"')
    if 'bác tài' in x.lower(): e('dùng {ten} thay cho "bác tài"')
    for k in ('from', 'to'):
        if k in l and not re.fullmatch(r'\d{4}-\d\d-\d\d', l[k]): e(f'{k} phải là YYYY-MM-DD')
c = collections.Counter(l['g'] for l in b['lines'])
if len(b['lines']) < 150: err.append('kho dưới 150 câu')
if len(b['lines']) > 450: err.append('kho trên 450 câu')
for g in G:
    if c[g] < 15: err.append(f'nhóm {g} chỉ còn {c[g]} câu')
if len(b.get('bye', [])) < 40: err.append('dưới 40 câu tạm biệt')
if not any(set(l) <= {'id','g','t','s'} for l in b.get('bye', [])): err.append('thiếu câu tạm biệt dùng lúc nào cũng được')
print(len(b['lines']), dict(c), 'tạm biệt', len(b.get('bye', []))); print('\n'.join(err) or 'ĐẠT'); sys.exit(1 if err else 0)
