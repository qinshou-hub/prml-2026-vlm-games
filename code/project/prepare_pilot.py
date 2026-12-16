import json,sys,hashlib,collections
from pathlib import Path
root=Path('/root/autodl-tmp/prml-final')
course=root/'course/FinalProject/topic2-vlm-games'
sys.path.insert(0,str(course/'generators'))
sys.path.insert(0,str(course/'evaluation'))
from state_guard import state_key,audit_dataset
from infer import build_prompt
out=root/'data/pilot/prepared';out.mkdir(exist_ok=True)
sets={(split,mode):[] for split in ['train','validation'] for mode in ['answer','analysis']}
manifest=[]; counts=collections.Counter(); seen={}; keys={'train':set(),'validation':set()}
for game in ['sokoban','maze']:
 p=root/'data/pilot'/game/'data.json'
 report=audit_dataset(p); assert report['overlap_rows']==0,report
 for row in json.loads(p.read_text()):
  state=json.loads((p.parent/row['state']).read_text());key=state_key(game,state)
  split='validation' if int(hashlib.sha256(('seed2026:'+key).encode()).hexdigest(),16)%10==0 else 'train'
  keys[split].add(key)
  image=str((p.parent/row['image']).resolve()); assert Path(image).is_file()
  prompt=build_prompt(row,'qwen-json')
  answer=json.dumps({'answer':str(row['answer'])},ensure_ascii=False)
  analysis=row.get('analysis') or ''
  if not isinstance(analysis,str):analysis=json.dumps(analysis,ensure_ascii=False)
  for mode in ['answer','analysis']:
   response=answer if mode=='answer' or not analysis.strip() else analysis.strip()+'\n'+answer
   sets[split,mode].append({'messages':[{'role':'user','content':prompt},{'role':'assistant','content':response}],'images':[image]})
  counts[game+':'+split]+=1
  manifest.append({'game':game,'data_id':row['data_id'],'state_key':key,'split':split,'source':str(p)})
assert not keys['train']&keys['validation']
for (split,mode),rows in sets.items():
 (out/f'{split}_{mode}.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
(out/'manifest.json').write_text(json.dumps({'seed':2026,'counts':dict(counts),'unique_train_states':len(keys['train']),'unique_validation_states':len(keys['validation']),'records':manifest},ensure_ascii=False,indent=2))
print(json.dumps({'counts':dict(counts),'unique_train_states':len(keys['train']),'unique_validation_states':len(keys['validation']),'state_overlap':0},indent=2))
