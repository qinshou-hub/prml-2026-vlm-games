import json,sys,shutil,hashlib,collections
from pathlib import Path
r=Path('/root/autodl-tmp/prml-final');course=r/'course/FinalProject/topic2-vlm-games';sys.path.insert(0,str(course/'evaluation'));sys.path.insert(0,str(course/'generators'))
from infer import build_prompt
from state_guard import audit_dataset
lookup={}
for game in ['sokoban','maze']:
 p=r/'data/pilot'/game/'data.json'
 for row in json.loads(p.read_text()):lookup[str((p.parent/row['image']).resolve()),build_prompt(row,'qwen-json')]=(row,p.parent)
full=[json.loads(s) for s in (r/'data/pilot/prepared/validation_answer.jsonl').read_text().splitlines()];old=[json.loads(s) for s in (r/'data/first-round/prepared/validation_answer.jsonl').read_text().splitlines()]
oldkeys={(x['images'][0],x['messages'][0]['content']) for x in old};extra=[x for x in full if (x['images'][0],x['messages'][0]['content']) not in oldkeys];assert len(full)==116 and len(extra)==4
for name,selected in [('validation116',full),('validation-extra4',extra)]:
 out=r/'data'/name;out.mkdir(exist_ok=True);rows=[]
 for sample in selected:
  row,parent=lookup[sample['images'][0],sample['messages'][0]['content']];row=dict(row)
  for field in ['image','state']:
   src=parent/row[field];rel=Path(field+'s')/row['game_name']/src.name;dest=out/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest);row[field]=str(rel)
  rows.append(row)
 (out/'games_data_test.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2));assert audit_dataset(out/'games_data_test.json')['overlap_rows']==0
 files={str(p.relative_to(out)):hashlib.sha256(p.read_bytes()).hexdigest() for p in out.rglob('*') if p.is_file() and p.name!='manifest.json'}
 (out/'manifest.json').write_text(json.dumps({'version':name+'-heldout-v1','purpose':'Own held-out domain validation, NOT course final test','files':files},indent=2));print(name,len(rows),flush=True)
