import json,re,itertools,random,hashlib,sys
from pathlib import Path
from collections import deque
from PIL import Image
from transformers import AutoProcessor
r=Path('/root/autodl-tmp/prml-final')
source=(r/'code/audit_errors_quality.py').read_text().split('quality=[];stats=')[0]
exec(compile(source,'audited_state_utilities','exec'),globals())
clean_dir=r/'data/stage-a/prepared';clean_dir.mkdir(parents=True,exist_ok=True)
def compact(seq):return ', '.join(f'{m} x{len(list(g))}' for m,g in itertools.groupby(seq)) or 'no moves'
def box_solution(g,p,b,t):
 q=deque([(p,b,[])]);seen={(p,b)}
 while q:
  p,b,seq=q.popleft()
  if b==t:return seq
  for m,d in D.items():
   v=add(p,d);w=b
   if not(0<=v[0]<len(g) and 0<=v[1]<len(g[0])) or g[v[0]][v[1]]==1:continue
   if v==b:
    w=add(b,d)
    if not(0<=w[0]<len(g) and 0<=w[1]<len(g[0])) or g[w[0]][w[1]]==1:continue
   if (v,w) not in seen:seen.add((v,w));q.append((v,w,seq+[m]))
 raise ValueError('Unsolvable board')
def reason(row,state):
 game=row['game_name'];qid=int(row['question_id']);g=state['maze' if game=='maze' else 'grid'];qtext=row['question'];options=row.get('options') or [];a=str(row['answer'])
 cells=lambda codes:[(i,j) for i,line in enumerate(g) for j,x in enumerate(line) if x in codes]
 p=cells({2} if game=='maze' else {5,6})[0];goals=cells({3} if game=='maze' else {3,4,6});boxes=set(cells({2,4})) if game=='sokoban' else set()
 selected=re.sub(r'^[A-Z]\.\s*','',options[ord(a)-65]) if game=='maze' and options else options[int(a)-1] if options else a
 if game=='maze':
  goal=goals[0];seq=path(g,p,goal)
  if qid==1:assert coords(selected)==[p];text=f'The red player is at row {p[0]}, column {p[1]}.'
  elif qid==2:assert coords(selected)==[goal];text=f'The green goal is at row {goal[0]}, column {goal[1]}.'
  elif qid==3:
   assert moves(selected)==seq;text=f'Start at {p}. A legal route is {compact(seq)}. It reaches the goal {goal} without crossing walls.'
  elif qid==4:
   turns=sum(x!=y for x,y in zip(seq,seq[1:]));assert turns==int(a)
   text=f'From {p} to {goal}, the solution directions are {compact(seq)}. There are {turns+1} consecutive direction segments, so the number of turns is {turns}. The initial direction is not a turn.'
  elif qid==5:
   parts=[];available=[]
   for m,d in D.items():
    v=add(p,d);ok=0<=v[0]<len(g) and 0<=v[1]<len(g[0]) and g[v[0]][v[1]]!=1
    parts.append(f'{m}: {v}, '+('open' if ok else 'blocked'))
    if ok:available.append(m)
   assert set(available)==set(moves(selected));text=f'Player: {p}. '+ '; '.join(parts)+'. Available directions: '+', '.join(available)+'.'
  elif qid==6:
   m=re.search(r'after moving (up|down|left|right)',qtext,re.I).group(1).lower();end=walk(g,p,[m])[0];assert coords(selected)==[end]
   text=f'The player starts at {p}. Moving {m} gives {end}; a blocked move would leave the player unchanged.'
 else:
  if qid==1:
   seq=moves(re.search(r'these moves:\s*(.*?)\s*,?\s*where',qtext,re.I|re.S).group(1));trace=[p];bs=boxes.copy()
   for m in seq:p,bs=walk(g,p,[m],bs);trace.append(p)
   assert coords(selected)==[p];text='Apply the stated moves in order, pushing a box only when the cell beyond is free. Player positions (including the start): '+' -> '.join(map(str,trace))+f'. The final position is {p}.'
  elif qid==2:
   seq=moves(re.search(r'After the moves (.*?), where',qtext,re.I|re.S).group(1));start=coords(re.search(r'box that started.*',qtext,re.I).group(0))[0];b=start;trace=[b]
   for m in seq:b=walk(g,b,[m],boxes-{start},True)[0];trace.append(b)
   assert coords(selected)==[b];text='Under this question\'s rule the box moves by itself, the player is floor, and walls or other boxes block movement. Box positions: '+' -> '.join(map(str,trace))+f'. Final position: {b}.'
  elif qid==3:
   seq=box_solution(g,p,next(iter(boxes)),goals[0]);assert len(seq)==int(selected)
   _,bs=walk(g,p,seq,boxes);assert goals[0] in bs
   text=f'Breadth-first search over (player position, box position) finds a shortest solution: {compact(seq)}. It uses {len(seq)} player moves and places the box on {goals[0]}. Count all player moves, not only pushes.'
  elif qid==4:assert coords(selected)==[p];text=f'The player is at row {p[0]}, column {p[1]}.'
  elif qid==5:
   b=next(iter(boxes));t=goals[0];distance=abs(b[0]-t[0])+abs(b[1]-t[1]);assert distance==int(selected)
   text=f'Box: {b}; target: {t}. Manhattan distance = |{b[0]}-{t[0]}| + |{b[1]}-{t[1]}| = {distance}.'
  elif qid==6:
   start,end=coords(qtext.split('Options:')[0])[-2:];seq=path(g,start,end,boxes);assert len(seq)==len(moves(selected));assert walk(g,start,moves(selected),boxes,True)[0]==end
   text=f'Treat boxes as walls. Breadth-first search from {start} to {end} finds {compact(seq)}, with {len(seq)} moves. This route is legal and shortest.'
 return text+'\n'+json.dumps({'answer':a},ensure_ascii=False)
lookup={}
for game in ['sokoban','maze']:
 p=r/'data/pilot'/game/'data.json'
 for row in json.loads(p.read_text()):lookup[str((p.parent/row['image']).resolve()),row['question']]=(row,json.loads((p.parent/row['state']).read_text()))
processor=AutoProcessor.from_pretrained(r/'models/Qwen2.5-VL-3B-Instruct',min_pixels=56*56,max_pixels=512*512,local_files_only=True)
report={};provenance=[]
for split in ['train','validation']:
 original=[json.loads(x) for x in (r/f'data/first-round/prepared/{split}_analysis.jsonl').read_text().splitlines()];clean=[];lengths=[]
 for sample in original:
  question=sample['messages'][0]['content'].removeprefix('<image>\n').split('\n\nPlease reason step by step.')[0]
  row,state=lookup[sample['images'][0],question];response=reason(row,state);item=json.loads(json.dumps(sample));item['messages'][1]['content']=response
  user={'role':'user','content':[{'type':'image','image':item['images'][0]},{'type':'text','text':item['messages'][0]['content'].removeprefix('<image>\n')}]}
  text=processor.apply_chat_template([user,item['messages'][1]],tokenize=False,add_generation_prompt=False)
  with Image.open(item['images'][0]) as im:batch=processor(text=[text],images=[im.convert('RGB')],return_tensors='pt',add_special_tokens=False)
  n=batch['input_ids'].shape[1];assert n<=2048,(row['data_id'],n);lengths.append(n);clean.append(item);provenance.append({'split':split,'data_id':row['data_id'],'tokens':n})
 assert len(clean)==len(original)
 (clean_dir/f'{split}_analysis.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in clean))
 report[split]={'rows':len(clean),'max_sequence_tokens':max(lengths),'mean_sequence_tokens':sum(lengths)/len(lengths)}
 if split=='train':
  old_order=list(range(len(original)));new_order=list(range(len(clean)));random.Random(2026).shuffle(old_order);random.Random(2026).shuffle(new_order);assert old_order==new_order
  report['effective_training_rows']=len(clean)//4*4
(clean_dir/'cleaning-report.json').write_text(json.dumps({'checks':report,'records':provenance},indent=2));print(json.dumps(report,indent=2));print('STAGE_A_DATA_READY',flush=True)
