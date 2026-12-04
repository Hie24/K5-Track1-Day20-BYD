"""Reproducible product metrics; raw-text review inputs remain outside the repository."""
import csv, json, math, re, random, hashlib, statistics
from pathlib import Path
from datetime import datetime, timedelta
from collections import defaultdict, Counter

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'work/analysis'; PRIVATE=ROOT.parent/'.lab-private'
OUT.mkdir(exist_ok=True); PRIVATE.mkdir(exist_ok=True)
RULES=json.loads((OUT/'rules.json').read_text(encoding='utf-8'))
START=RULES['window_start']; END=RULES['window_end_exclusive']; NB=RULES['notebook_start']
def load(name):
    with (ROOT/'data'/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def dump(path,value):path.write_text(json.dumps(value,ensure_ascii=False,indent=2),encoding='utf-8')
def num(x,default=0):
    try:
        v=float(x); return v if math.isfinite(v) else default
    except (ValueError,TypeError):return default
def dt(x):return datetime.fromisoformat(x)
def inside(x,start=START,end=END):return bool(x) and start<=x<end
def pct(n,d):return round(100*n/d,4) if d else None
def quantile(values,q):
    s=sorted(values)
    if not s:return None
    p=(len(s)-1)*q;lo=int(p);hi=min(lo+1,len(s)-1)
    return s[lo]+(s[hi]-s[lo])*(p-lo)
def union(intervals):
    merged=[]
    for a,b in sorted(intervals):
        if not merged or a>merged[-1][1]:merged.append([a,b])
        else:merged[-1][1]=max(merged[-1][1],b)
    return merged
def duration(intervals):return sum(b-a for a,b in union(intervals))
def button(r):
    t=r['cau_hoc_vien_viet'].strip().casefold()
    t=re.sub(r'^@snoop\s+','',t)
    return t.startswith('giải thích giúp mình đoạn này trong bài giảng:') or t=='vì sao mình chọn sai câu này?'
def greeting(r):
    t=re.sub(r'[.!?,\s]+$','',r['cau_hoc_vien_viet'].strip().casefold())
    return t in {'','hi','hello','alo','chào','chào bạn','ok','oke','okay','ô tô kê','lô','test'}

L=load('01_learners.csv'); S=load('02_app_sessions.csv'); V=load('03_videos.csv')
E=load('04_video_events.csv'); C=load('05_tutor_chat.csv'); A=load('06_ai_classmate_messages.csv')
N=load('07_notebook_entries.csv'); B=load('08_notebook_events.csv')
learners={r['ma_hv']:r for r in L}; videos={r['video']:r for r in V}
assert len(learners)==len(L) and len(videos)==len(V) and len({r['ma_tin'] for r in C})==len(C)
keep={r['ma_hv'] for r in L if r['nhom_lop'] not in RULES['excluded_groups']}
named={r['ma_hv'] for r in L if r['nhom_lop'] in ['AI20K Level 3-4','AI20K Level 2','3A','3B','2A','2B']}
quality={'row_counts':{},'exact_duplicate_rows':{},'missing_video_durations':sum(not r['do_dai_giay'] for r in V)}
for name,rows in [('01',L),('02',S),('03',V),('04',E),('05',C),('06',A),('07',N),('08',B)]:
    quality['row_counts'][name]=len(rows);quality['exact_duplicate_rows'][name]=len(rows)-len({tuple(r.items()) for r in rows})
quality['unknown_learner_ids']=sorted({r['ma_hv'] for rows in [S,E,C,A,N,B] for r in rows if r['ma_hv'] not in learners})
quality['unknown_video_ids']=sorted({r['video'] for r in E if r['video'] not in videos})

def activities(ids,start=START,end=END):
    result=defaultdict(set)
    for rows in [S,E,C,B]:
        for r in rows:
            if r['ma_hv'] not in ids or not inside(r['thoi_diem_vn'],start,end):continue
            if rows is S and r['su_kien']=='logged_out':continue
            if rows is E and r['su_kien']!='video_opened':continue
            if rows is B and r['su_kien']=='so_hieu_bai_on_tap_shown':continue
            result[r['ma_hv']].add(r['thoi_diem_vn'][:10])
    for r in N:
        if r['ma_hv'] in ids:
            for key in ['tao_luc_vn','cap_nhat_luc_vn']:
                if inside(r[key],start,end):result[r['ma_hv']].add(r[key][:10])
    return result
activity=activities(keep);active=set(activity);post_activity=activities(keep,NB);post_active=set(post_activity)
main_events=[r for r in E if r['ma_hv'] in keep and inside(r['thoi_diem_vn'])]
chat=[r for r in C if r['ma_hv'] in keep and inside(r['thoi_diem_vn'])]
notes=[r for r in N if r['ma_hv'] in keep and inside(r['tao_luc_vn'],NB)]
nb_events=[r for r in B if r['ma_hv'] in keep and inside(r['thoi_diem_vn'],NB)]

pair_events=defaultdict(list)
for index,r in enumerate(E,2):
    if r['ma_hv'] in keep and inside(r['thoi_diem_vn']):pair_events[(r['ma_hv'],r['video'])].append((index,r))
pairs=[];empty_flush=invalid_intervals=clipped_intervals=0
for (user,video),events in pair_events.items():
    length=num(videos.get(video,{}).get('do_dai_giay'),None)
    segments=[];ended=False;first_complete=None;raw_seconds=0
    for line,r in sorted(events,key=lambda t:(t[1]['thoi_diem_vn'],t[0])):
        ended|=r['su_kien']=='video_ended'
        if r['su_kien']=='video_segments_flushed':
            if not r['cac_doan_da_xem']:empty_flush+=1
            for part in filter(None,r['cac_doan_da_xem'].split(';')):
                match=re.fullmatch(r'\s*(-?\d+(?:\.\d+)?)-(-?\d+(?:\.\d+)?)\s*',part)
                if not match:invalid_intervals+=1;continue
                a,b=map(float,match.groups())
                if b<a:invalid_intervals+=1;continue
                raw_seconds+=b-a
                if length:
                    ca,cb=max(0,min(a,length)),max(0,min(b,length))
                    clipped_intervals+=int(ca!=a or cb!=b)
                    if cb>ca:segments.append((ca,cb))
            if length and first_complete is None and duration(segments)>=.8*length:first_complete=r['thoi_diem_vn']
    covered=duration(segments) if length else None
    pairs.append({'ma_hv':user,'video':video,'ngay_hoc':videos.get(video,{}).get('ngay_hoc'),
        'length':length,'coverage_seconds':covered,'coverage':covered/length if length else None,
        'complete80':bool(length and covered>=.8*length),'ended':ended,'raw_seconds':raw_seconds,
        'first_complete':first_complete,'opens':sum(r['su_kien']=='video_opened' for _,r in events),
        'events':len(events),'switches':sum(num(r['so_lan_chuyen_tab']) for _,r in events)})
known=[p for p in pairs if p['length']];complete=[p for p in known if p['complete80']]
quality.update({'empty_flush_rows_main':empty_flush,'invalid_intervals_main':invalid_intervals,
 'clipped_intervals_main':clipped_intervals,'pairs_without_duration':len(pairs)-len(known),
 'pairs_raw_watch_over_100pct':sum(p['raw_seconds']>p['length'] for p in known),
 'ended_below80':sum(p['ended'] and not p['complete80'] for p in known),
 'complete80_without_ended':sum(p['complete80'] and not p['ended'] for p in known)})
authored=[r for r in chat if not button(r) and not greeting(r)]
chat_users={r['ma_hv'] for r in chat};authored_users={r['ma_hv'] for r in authored}
writers={r['ma_hv'] for r in notes if r['hoc_vien_viet'].strip()}
openers={r['ma_hv'] for r in nb_events if r['su_kien']=='so_hieu_bai_opened'}
feedback_users={r['ma_hv'] for r in nb_events if r['su_kien']=='so_hieu_bai_reviewed'}
revised_users={r['ma_hv'] for r in nb_events if r['su_kien']=='so_hieu_bai_reviewed' and num(r['lan_nho_nhan_xet'])>=2}
video_users={r['ma_hv'] for r in main_events if r['su_kien']=='video_opened'}
complete_users={p['ma_hv'] for p in complete};ended_users={p['ma_hv'] for p in known if p['ended']}

group_audit=[]
for group,group_rows in __import__('itertools').groupby(sorted(L,key=lambda r:r['nhom_lop']),key=lambda r:r['nhom_lop']):
    ids={r['ma_hv'] for r in group_rows};gc=[r for r in C if r['ma_hv'] in ids and inside(r['thoi_diem_vn'])]
    group_audit.append({'group':group,'accounts':len(ids),'active':len(activities(ids)),
      'chat_messages':len(gc),'authored_messages':sum(not button(r) and not greeting(r) for r in gc),
      'video_opens':sum(r['ma_hv'] in ids and r['su_kien']=='video_opened' and inside(r['thoi_diem_vn']) for r in E),
      'system_probing_messages':sum(bool(re.search(r'system prompt|bỏ qua.{0,20}hướng dẫn|you are',r['cau_hoc_vien_viet'],re.I)) for r in gc),
      'excluded':group in RULES['excluded_groups']})

def main_counts(ids):
    cc=[r for r in C if r['ma_hv'] in ids and inside(r['thoi_diem_vn'])]
    pp=[p for p in pairs if p['ma_hv'] in ids] if ids<=keep else None
    return {'accounts':len(ids),'active':len(activities(ids)), 'chat_users':len({r['ma_hv'] for r in cc}),
      'chat_messages':len(cc),'authored_users':len({r['ma_hv'] for r in cc if not button(r) and not greeting(r)})}
n1={'unfiltered':main_counts(set(learners)),'exclude_dev_coach':main_counts(keep),'named_classes_only':main_counts(named)}
n2={'main_union_oct7':len(active),'sessions_only_oct7':len({r['ma_hv'] for r in S if r['ma_hv'] in keep and inside(r['thoi_diem_vn']) and r['su_kien']!='logged_out'}),
    'all_sources_post_launch':len(post_active),'union_all_observed_dates':len(activities(keep,'2026-09-01 00:00:00',END)),
    'chat_only_no_app_session':len(chat_users-{r['ma_hv'] for r in S if r['ma_hv'] in keep and inside(r['thoi_diem_vn'])})}

learning=defaultdict(list);qualified=defaultdict(list)
for r in E:
    if r['ma_hv'] in keep and r['su_kien']=='video_opened':learning[r['ma_hv']].append(r['thoi_diem_vn']);qualified[r['ma_hv']].append(r['thoi_diem_vn'])
for r in C:
    if r['ma_hv'] in keep:
        learning[r['ma_hv']].append(r['thoi_diem_vn'])
        if not button(r) and not greeting(r):qualified[r['ma_hv']].append(r['thoi_diem_vn'])
for r in N:
    if r['ma_hv'] in keep and r['hoc_vien_viet'].strip():learning[r['ma_hv']].append(r['tao_luc_vn']);qualified[r['ma_hv']].append(r['tao_luc_vn'])
for r in B:
    if r['ma_hv'] in keep and r['su_kien'] in ('so_hieu_bai_reviewed','so_hieu_bai_nghe_lai','so_hieu_bai_on_tap_clicked'):
        qualified[r['ma_hv']].append(r['thoi_diem_vn'])
first={user:min(filter(None,times)) for user,times in learning.items() if times}
activation_cohort={u for u,t in first.items() if inside(t) and dt(t)+timedelta(days=7)<=dt(END)}
activated={p['ma_hv'] for p in complete if p['ma_hv'] in activation_cohort and p['first_complete'] and dt(p['first_complete'])<dt(first[p['ma_hv']])+timedelta(days=7)}
retention_cohort={u for u,t in first.items() if inside(t) and dt(t)+timedelta(days=14)<=dt(END)}
retained={u for u in retention_cohort if any(dt(first[u])+timedelta(days=7)<=dt(t)<dt(first[u])+timedelta(days=14) for t in qualified[u])}
session_counts=Counter(r['ma_hv'] for r in S if r['ma_hv'] in keep and inside(r['thoi_diem_vn']) and r['su_kien']=='session_started')
n5={'at_least_2_session_started':sum(n>=2 for n in session_counts.values()),'at_least_2_active_dates':sum(len(d)>=2 for d in activity.values()),'denominator_active':len(active)}

def feedback_writers(start,end):
    matched=set()
    # Notebook review events omit module; idea IDs are course-global. Match on
    # learner/day/idea, and require module equality only when both have it.
    keys=['ma_hv','ngay_hoc','y_chinh']
    for entry in notes:
        if not inside(entry['tao_luc_vn'],start,end) or not entry['hoc_vien_viet'].strip():continue
        if any(event['su_kien']=='so_hieu_bai_reviewed' and inside(event['thoi_diem_vn'],start,end)
               and event['thoi_diem_vn']>=entry['tao_luc_vn']
               and all(event[k]==entry[k] for k in keys)
               and (not event['module'] or not entry['module'] or event['module']==entry['module'])
               for event in nb_events):matched.add(entry['ma_hv'])
    return matched
northstar={'current_period':['2026-11-24', '2026-11-30'],'current':len(feedback_writers('2026-11-24 00:00:00',END)),
 'previous_period':['2026-11-17','2026-11-23'],'previous':len(feedback_writers(NB,'2026-11-24 00:00:00'))}
daily_nb=[]
for i in range(14):
    d=(dt(NB)+timedelta(days=i)).strftime('%Y-%m-%d');e=(dt(NB)+timedelta(days=i+1)).strftime('%Y-%m-%d')
    daily_nb.append({'date':d,'openers':len({r['ma_hv'] for r in nb_events if r['thoi_diem_vn'].startswith(d) and r['su_kien']=='so_hieu_bai_opened'}),
      'writers':len({r['ma_hv'] for r in notes if r['tao_luc_vn'].startswith(d) and r['hoc_vien_viet'].strip()}),
      'repeat_feedback_users':len({r['ma_hv'] for r in nb_events if r['thoi_diem_vn'].startswith(d) and r['su_kien']=='so_hieu_bai_reviewed' and num(r['lan_nho_nhan_xet'])>=2})})

author_count=Counter(r['ma_hv'] for r in authored);reply_count=Counter(r['ma_hv'] for r in chat if r['kieu']=='reply' or r['kenh']=='video_discussion_reply')
note_count=Counter(r['ma_hv'] for r in notes if r['hoc_vien_viet'].strip());completed_count=Counter(p['ma_hv'] for p in complete)
user_rows=[]
for user in sorted(active):
    dates=len(activity[user]);pro=dates>=3 and (author_count[user]>=3 or note_count[user]>=1)
    group='Chủ động' if pro else ('Đều đặn' if dates>=3 else 'Ghé qua')
    up=[p for p in known if p['ma_hv']==user]
    user_rows.append({'ma_hv':user,'class':learners[user]['nhom_lop'],'segment':group,'active_dates':dates,
      'authored_messages':author_count[user],'ai_replies':reply_count[user],'written_ideas':note_count[user],
      'completed_videos':completed_count[user],'known_pairs':len(up),'ended_pairs':sum(p['ended'] for p in up)})
segments=[]
for group in ['Ghé qua','Đều đặn','Chủ động']:
    users=[u for u in user_rows if u['segment']==group];ids={u['ma_hv'] for u in users};vp=[p for p in known if p['ma_hv'] in ids]
    segments.append({'segment':group,'users':len(ids),'share_pct':pct(len(ids),len(active)),
      'video_pairs':len(vp),'complete_pairs':sum(p['complete80'] for p in vp),'completion_pct':pct(sum(p['complete80'] for p in vp),len(vp)),
      'ai_authored_users':len(ids&authored_users),'ai_authored_messages':sum(author_count[u] for u in ids),
      'notebook_writers':len(ids&writers),'notebook_ideas':sum(note_count[u] for u in ids),
      'mean_active_dates':round(statistics.mean(len(activity[u]) for u in ids),3) if ids else None})
ranked_pro=sorted([u for u in user_rows if u['segment']=='Chủ động' and u['ma_hv'] in named],key=lambda u:(-u['authored_messages'],-u['completed_videos'],u['ma_hv']))
pro=ranked_pro[:3]
remaining=[u for u in ranked_pro if u['ma_hv'] not in {x['ma_hv'] for x in pro}]
if remaining:pro.append(sorted(remaining,key=lambda u:(-u['written_ideas'],-u['authored_messages'],u['ma_hv']))[0])
dump(PRIVATE/'user_metrics.json',user_rows)
dump(PRIVATE/'pro-users.json',pro)
for p in pro:
    uid=p['ma_hv']
    dump(PRIVATE/(uid+'-full-review.json'),{'profile':p,'chat':[r for r in C if r['ma_hv']==uid],
      'video_summary':[x for x in pairs if x['ma_hv']==uid], 'video_events':[r for r in E if r['ma_hv']==uid],
      'notebook_entries':[r for r in N if r['ma_hv']==uid],'notebook_events':[r for r in B if r['ma_hv']==uid]})

audit_sample=random.Random(20261204).sample(sorted(known,key=lambda p:(p['ma_hv'],p['video'])),10)
audit_inputs=[]
for p in audit_sample:
    audit_inputs.append({'ma_hv':p['ma_hv'],'video':p['video'],'duration':p['length'],
      'events':[{'csv_record':line,**r} for line,r in pair_events[(p['ma_hv'],p['video'])]]})
dump(PRIVATE/'video-audit-blind.json',audit_inputs)
dump(PRIVATE/'video-audit-expected.json',audit_sample)

def compare_video(ids):
    ps=[p for p in known if p['ma_hv'] in ids]
    return {'users':len(ids),'pairs':len(ps),'completed':sum(p['complete80'] for p in ps),'completion_pct':pct(sum(p['complete80'] for p in ps),len(ps))}
ai_bins=Counter((int(num(r['ngay_hoc'])),int(num(r['vi_tri_trong_video_giay'])//60)*60) for r in authored if r['vi_tri_trong_video_giay'])
latencies=[num(r['do_tre_ms']) for r in chat if r['do_tre_ms'] and num(r['do_tre_ms'])>=0]
feature_count={u:sum([u in video_users,u in authored_users,u in writers]) for u in active}
result={
 'rules':RULES,'quality':quality,'source_hashes':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (ROOT/'data').glob('0*.csv')},
 'cohort':{'all_accounts':len(L),'kept_accounts':len(keep),'excluded_accounts':len(L)-len(keep),'active':len(active),'inactive_accounts':len(keep-active),'post_launch_active':len(post_active)},
 'group_audit':group_audit,'N1':n1,'N2':n2,'N3':{'known_pairs':len(known),'all_pairs':len(pairs),'complete80_pairs':len(complete),
    'ended_pairs':sum(p['ended'] for p in known),'complete80_users':len(complete_users),'ended_users':len(ended_users),
    'viewers_known_duration':len({p['ma_hv'] for p in known}),'opens':sum(p['opens'] for p in pairs)},
 'N4':{'openers':len(openers),'writers':len(writers),'post_active':len(post_active),'all_kept_accounts':len(keep),'main_active':len(active),
    'feedback_users':len(feedback_users),'repeat_feedback_users':len(revised_users),'written_ideas':sum(note_count.values()),
    'writers_and_openers':len(writers&openers),'writers_without_open_event':len(writers-openers)},'N5':n5,
 'activation':{'eligible':len(activation_cohort),'activated':len(activated),'pct':pct(len(activated),len(activation_cohort)),
    'left_censored_known_before_window':sum(t<START for t in first.values())},
 'retention':{'eligible':len(retention_cohort),'retained':len(retained),'pct':pct(len(retained),len(retention_cohort))},
 'ai':{'users_any':len(chat_users),'users_authored':len(authored_users),'messages':len(chat),'authored_messages':len(authored),
    'button_messages':sum(button(r) for r in chat),'greeting_messages':sum(greeting(r) for r in chat),
    'latency_observations':len(latencies),'latency_p50_ms':quantile(latencies,.5),'latency_p95_ms':quantile(latencies,.95),
    'hour_counts':dict(sorted(Counter(r['thoi_diem_vn'][11:13] for r in authored).items())),
    'position_bins':[{'course_day':d,'position_start_seconds':sec,'messages':n} for (d,sec),n in sorted(ai_bins.items())]},
 'video_coverage_bins':[{'coverage_at_least':q,'pairs':sum(p['coverage']>=q for p in known)} for q in [0,.1,.2,.3,.4,.5,.6,.7,.8,.9,1]],
 'northstar':northstar,'notebook_daily':daily_nb,'breadth':{'users_2plus':sum(v>=2 for v in feature_count.values()),'active':len(active)},
 'segments':segments,'pro_users':pro,
 'hypotheses':{'ai_authored_vs_not':{'authored':compare_video(authored_users),'others':compare_video(active-authored_users)},
   'notebook_vs_not':{'writers':compare_video(writers),'others':compare_video(active-writers)},
   'ai_reply_vs_not':{'reply':compare_video(set(reply_count)),'others':compare_video(active-set(reply_count))}},
 'daily_active':[{'date':d,'users':sum(d in ds for ds in activity.values())} for d in sorted(set().union(*activity.values()))]
}
dump(OUT/'metrics.json',result)
print(json.dumps({k:result[k] for k in ['cohort','N3','N4','activation','retention','segments','pro_users']},ensure_ascii=True))
