import json,re,collections,statistics,time
from pathlib import Path
from collections import deque
r=Path('/root/autodl-tmp/prml-final');out=r/'outputs/stage-b-data-audit';out.mkdir(exist_ok=True)
D={'up':(-1,0),'down':(1,0),'left':(0,-1),'right':(0,1)}
def coords(s):return [tuple(map(int,x)) for x in re.findall(r'\(\s*(-?\d+)\s*,\s*(-?\d+)\s*\)',str(s))]
def moves(s):return re.findall(r'\b(up|down|left|right)\b',str(s).lower())
def add(p,d):return p[0]+d[0],p[1]+d[1]
def path(g,start,goal,blocked=()):
 q=deque([(start,[])]);seen={start};blocked=set(blocked)
 while q:
  p,seq=q.popleft()
  if p==goal:return seq
  for name,d in D.items():
   v=add(p,d)
   if 0<=v[0]<len(g) and 0<=v[1]<len(g[0]) and g[v[0]][v[1]]!=1 and v not in blocked and v not in seen:seen.add(v);q.append((v,seq+[name]))
 return None
def walk(g,p,seq,boxes=None,autonomous=False):
 boxes=set(boxes or ())
 for m in seq:
  v=add(p,D[m])
  if not(0<=v[0]<len(g) and 0<=v[1]<len(g[0])) or g[v[0]][v[1]]==1:continue
  if v in boxes:
   if autonomous:continue
   w=add(v,D[m])
   if not(0<=w[0]<len(g) and 0<=w[1]<len(g[0])) or g[w[0]][w[1]]==1 or w in boxes:continue
   boxes.remove(v);boxes.add(w)
  p=v
 return p,boxes
def solve_box(g,p,b,t):
 q=deque([(p,b,0)]);seen={(p,b)}
 while q:
  p,b,n=q.popleft()
  if b==t:return n
  for d in D.values():
   v=add(p,d);w=b
   if not(0<=v[0]<len(g) and 0<=v[1]<len(g[0])) or g[v[0]][v[1]]==1:continue
   if v==b:
    w=add(b,d)
    if not(0<=w[0]<len(g) and 0<=w[1]<len(g[0])) or g[w[0]][w[1]]==1:continue
   if (v,w) not in seen:seen.add((v,w));q.append((v,w,n+1))
 return None
quality=[];stats=collections.Counter();examples=[]
for game in ['maze','sokoban']:
 source=r/'data/stage-b/raw'/game/'data.json';rows=json.loads(source.read_text())
 for row in rows:
  state=json.loads((source.parent/row['state']).read_text());g=state['maze' if game=='maze' else 'grid'];qid=int(row['question_id']);a=str(row['answer']);options=row.get('options') or [];analysis=str(row.get('analysis') or '')
  selected=(re.sub(r'^[A-Z]\.\s*','',options[ord(a.upper())-65]) if game=='maze' and options else options[int(a)-1] if options else a)
  cells=lambda codes:[(i,j) for i,line in enumerate(g) for j,x in enumerate(line) if x in codes]
  p=cells({2} if game=='maze' else {5,6})[0];goal=cells({3} if game=='maze' else {3,4,6});boxes=set(cells({2,4})) if game=='sokoban' else set()
  valid=None;detail='';question=row['question'].split('Options:')[0].split('**Options:**')[0]
  if game=='maze':
   t=goal[0];seq=path(g,p,t)
   if qid==1:valid=coords(selected)==[p]
   elif qid==2:valid=coords(selected)==[t]
   elif qid==3:
    pos=p;legal=True
    for m in moves(selected):
     pos=add(pos,D[m]);legal=legal and 0<=pos[0]<len(g) and 0<=pos[1]<len(g[0]) and g[pos[0]][pos[1]]!=1
    valid=legal and pos==t
   elif qid==4:valid=int(a)==sum(x!=y for x,y in zip(seq,seq[1:]))
   elif qid==5:valid=set(moves(selected))=={m for m,d in D.items() if 0<=add(p,d)[0]<len(g) and 0<=add(p,d)[1]<len(g[0]) and g[add(p,d)[0]][add(p,d)[1]]!=1}
   elif qid==6:
    m=re.search(r'after moving (up|down|left|right)',question,re.I)
    if m:valid=coords(selected)==[walk(g,p,[m.group(1).lower()])[0]]
  else:
   if qid==1:
    m=re.search(r'these moves:\s*(.*?)\s*,?\s*where',question,re.I|re.S)
    if m:valid=coords(selected)==[walk(g,p,moves(m.group(1)),boxes)[0]]
   elif qid==2:
    m=re.search(r'After the moves (.*?), where',question,re.I|re.S);start=coords(re.search(r'box that started.*',question,re.I).group(0))[0]
    if m:valid=coords(selected)==[walk(g,start,moves(m.group(1)),boxes-{start},True)[0]]
   elif qid==3 and len(boxes)==1 and len(goal)==1:valid=int(selected)==solve_box(g,p,next(iter(boxes)),goal[0])
   elif qid==4:valid=coords(selected)==[p]
   elif qid==5 and len(boxes)==1 and len(goal)==1:
    b=next(iter(boxes));valid=int(selected)==abs(b[0]-goal[0][0])+abs(b[1]-goal[0][1])
   elif qid==6:
    endpoints=coords(question);seq=path(g,endpoints[-2],endpoints[-1],boxes)
    pos=walk(g,endpoints[-2],moves(selected),boxes,True)[0]
    valid=seq is not None and pos==endpoints[-1] and len(moves(selected))==len(seq)
  flags=[]
  if valid is False:flags.append('reference_fails_independent_state_check')
  terminal=re.findall(r'(?:option number is|right option is|correct option is|The option is)\s*([A-Z]|\d+)\b',analysis)
  if terminal and terminal[-1]!=a:flags.append('analysis_final_label_mismatch')
  bad_moves=0
  if game=='maze':
   for direction,fr,fc,tr,tc in re.findall(r'Go (up|down|left|right), from \((\d+),\s*(\d+)\) to \((\d+),\s*(\d+)\)',analysis):
    u=(int(fr),int(fc));v=(int(tr),int(tc))
    if add(u,D[direction])!=v or not(0<=v[0]<len(g) and 0<=v[1]<len(g[0])) or g[v[0]][v[1]]==1:bad_moves+=1
   if bad_moves:flags.append('analysis_invalid_maze_move')
  rec={'data_id':row['data_id'],'game':game,'question_id':qid,'reference_checked':valid is not None,'reference_valid':valid,'analysis_label_checked':bool(terminal),'analysis_words':len(analysis.split()),'dfs_backtracks':analysis.count('Oops!'),'invalid_steps':bad_moves,'flags':flags}
  quality.append(rec)
  if flags:examples.append({'audit':rec,'question':row['question'],'answer':a,'analysis':analysis})
(out/'quality_rows.json').write_text(json.dumps(quality,indent=2));(out/'quality_failures.json').write_text(json.dumps(examples,ensure_ascii=False,indent=2))

assert all(x['reference_checked'] and x['reference_valid'] for x in quality), 'Independent reference audit failed'
assert not examples, 'Analysis consistency audit failed; inspect before training'
print('STAGE_B_RAW_AUDIT_PASSED',len(quality),flush=True)
