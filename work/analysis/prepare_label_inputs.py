"""Prepare local-only, label-blinded model inputs. Never writes raw chat into work/."""
import csv, json, random, hashlib
from pathlib import Path
from datetime import datetime
from collections import defaultdict

ROOT = Path(__file__).resolve().parents[2]
PRIVATE = ROOT.parent / '.lab-private'
PRIVATE.mkdir(exist_ok=True)
def load(name):
    with (ROOT/'data'/name).open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))
def save(name, obj):
    (PRIVATE/name).write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding='utf-8')
learners = {r['ma_hv']:r for r in load('01_learners.csv')}
chat = sorted(load('05_tutor_chat.csv'), key=lambda r:(r['thoi_diem_vn'],r['ma_tin']))
contexts, previous = {}, {}
for row in chat:
    key=(row['ma_hv'],row['video'])
    prior=previous.get(key)
    if prior and (datetime.fromisoformat(row['thoi_diem_vn'])-datetime.fromisoformat(prior['thoi_diem_vn'])).total_seconds()>2700:
        prior=None
    contexts[row['ma_tin']]={
        'ma_tin':row['ma_tin'], 'ngay_hoc':row['ngay_hoc'], 'kieu':row['kieu'],
        'agent_duoc_goi':row['agent_duoc_goi'], 'cau_hoc_vien_viet':row['cau_hoc_vien_viet'],
        'loi_ai_dang_duoc_tra_loi':row['loi_ai_dang_duoc_tra_loi'],
        'tin_truoc_cua_nguoi_hoc':prior['cau_hoc_vien_viet'] if prior else '',
        'cau_ai_tra_loi_luot_truoc':prior['cau_ai_tra_loi'] if prior else ''}
    previous[key]=row
eligible=[r for r in chat if learners[r['ma_hv']]['nhom_lop'] not in ('dev','labcoach-k3')
          and '2026-10-07'<=r['thoi_diem_vn']<'2026-12-01']
sample50=random.Random(20261205).sample(eligible,50)
sample300=random.Random(20261204).sample(eligible,300)
hand=load('hand_label_sheet.csv')
save('codebook50.json',[contexts[r['ma_tin']] for r in sample50])
save('sample300.json',[contexts[r['ma_tin']] for r in sample300])
save('eval30-blind.json',[contexts[r['ma_tin']] for r in hand])
save('sample-manifest.json', {'seed_50':20261205,'seed_300':20261204,'eligible_count':len(eligible),
    'window':['2026-10-07','2026-12-01 exclusive'], 'excluded_groups':['dev','labcoach-k3'],
    'sample50_ids':[r['ma_tin'] for r in sample50], 'sample300_ids':[r['ma_tin'] for r in sample300],
    'eval_ids':[r['ma_tin'] for r in hand], 'human_labels_in_inputs':False})
codebook=(ROOT/'docs/3-chat-labeling.md').read_text(encoding='utf-8-sig').split('## Bước 1')[1].split('## Bước 2')[0]
(PRIVATE/'codebook-A.txt').write_text('Bộ nhãn A\n'+codebook,encoding='utf-8')
print(json.dumps({'eligible_chat':len(eligible),'private_dir':str(PRIVATE),'blinded':True}))
