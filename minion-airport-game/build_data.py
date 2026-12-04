# 把 data/*.json 合併成 data/questions.js（讓 index.html 可直接雙擊開啟，不需要伺服器）
# 只合併「已查證」的題目：data/pending.json（待確認題目）不會被放進遊戲。
# 合併前會檢查題庫，有任何問題就停止，不產生 questions.js。
import json, sys

def load(path):
    return json.load(open(path, encoding='utf-8'))

a = load('data/airport_questions.json')
cs = []
for f in ['countries_batch1', 'countries_batch2', 'countries_batch3']:
    cs += load(f'data/{f}.json')['countries']

errors = []
ids = set()
def check(q, where):
    qid = q.get('id', '?')
    if q.get('recheck'):
        errors.append(f'{where} {qid}：標記為待確認（recheck），請先查證或移到 data/pending.json')
    if not str(q.get('src', '')).startswith('http'):
        errors.append(f'{where} {qid}：缺少來源網址')
    if not isinstance(q.get('answer'), int) or not 0 <= q['answer'] < len(q.get('options', [])):
        errors.append(f'{where} {qid}：答案索引不正確')
    if qid in ids:
        errors.append(f'{where} {qid}：題號重複')
    ids.add(qid)

for s in a['stages']:
    for q in s['questions']:
        check(q, f"[{s['title']}]")
    if len(s['questions']) < 3:
        errors.append(f"[{s['title']}] 題目少於 3 題（每關抽 3 題）")
for c in cs:
    for q in c['questions']:
        check(q, f"[{c['name']}]")
    if len(c['questions']) < 2:
        errors.append(f"[{c['name']}] 題目少於 2 題（每國抽 2 題）")

sort = load('data/sort_items.json')
for it in sort['items']:
    if it.get('bin') not in sort['bins']:
        errors.append(f"[行李分類] {it.get('id')}：分類不正確")
    if not str(it.get('src', '')).startswith('http'):
        errors.append(f"[行李分類] {it.get('id')}：缺少來源網址")
    if it.get('recheck'):
        errors.append(f"[行李分類] {it.get('id')}：標記為待確認（recheck）")
for b in sort['bins']:
    if sum(1 for it in sort['items'] if it['bin'] == b) < 2:
        errors.append(f"[行李分類] 「{sort['bins'][b]}」的物品少於 2 個")

mg = load('data/minigames.json')
for part in ('shop', 'boarding'):
    for rule in mg[part]['rules']:
        if not str(rule.get('src', '')).startswith('http'):
            errors.append(f"[{part}] 規則 {rule.get('id')}：缺少來源網址")
for it in mg['shop']['items']:
    if it.get('kind') not in ('ok', 'meat', 'alcohol', 'tobacco'):
        errors.append(f"[免稅店] {it.get('id')}：種類不正確")
for c in cs:
    if c['id'] not in mg['boarding']['airports']:
        errors.append(f"[登機證] 目的地 {c['name']} 缺少機場資料")

pending = load('data/pending.json')['questions']
for q in pending:
    if q.get('id') in ids:
        errors.append(f"待確認題目 {q.get('id')} 同時出現在遊戲題庫中")

if errors:
    print('題庫檢查未通過，沒有產生 questions.js：')
    print('\n'.join('  - ' + e for e in errors))
    sys.exit(1)

meta = a['meta']
js = 'window.DATA=' + json.dumps({'stages': a['stages'], 'countries': cs, 'sort': {'bins': sort['bins'], 'items': sort['items']}, 'shop': mg['shop'], 'boarding': mg['boarding'],
     'verified_on': meta['verified_on'], 'updated_on': meta.get('updated_on', meta['verified_on'])},
     ensure_ascii=False) + ';'
open('data/questions.js', 'w', encoding='utf-8').write(js)
n_air = sum(len(s['questions']) for s in a['stages'])
n_cty = sum(len(c['questions']) for c in cs)
print(f"檢查通過：{len(a['stages'])} 個關卡 {n_air} 題、{len(cs)} 個目的地 {n_cty} 題，共 {n_air + n_cty} 題已查證；行李分類小遊戲 {len(sort['items'])} 個物品、免稅店 {len(mg['shop']['items'])} 樣商品；另有 {len(pending)} 題待確認（不放入遊戲）")
