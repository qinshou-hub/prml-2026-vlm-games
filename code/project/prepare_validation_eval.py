import json,sys,shutil,hashlib,collections
from pathlib import Path
r=Path('/root/autodl-tmp/prml-final');course=r/'course/FinalProject/topic2-vlm-games'
sys.path.insert(0,str(course/'evaluation'));sys.path.insert(0,str(course/'generators'))
from infer import build_prompt
from state_guard import state_key,audit_dataset
selected=[json.loads(x) for x in (r/'data/first-round/prepared/validation_answer.jsonl').read_text().splitlines()]
assert len(selected)==112
lookup={}
for game in ['sokoban','maze']:
 p=r/'data/pilot'/game/'data.json'
 for row in json.loads(p.read_text()):lookup[(str((p.parent/row['image']).resolve()),build_prompt(row,'qwen-json'))]=(row,p.parent)
out=r/'data/validation112';out.mkdir(exist_ok=True);rows=[];keys=set();counts=collections.Counter()
for sample in selected:
 row,parent=lookup[(sample['images'][0],sample['messages'][0]['content'])];row=dict(row);game=row['game_name']
 for field in ['image','state']:
  src=parent/row[field];rel=Path(field+'s')/game/src.name;dest=out/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest);row[field]=str(rel)
 state=json.loads((out/row['state']).read_text());keys.add(state_key(game,state));rows.append(row);counts[game]+=1
trainmanifest=json.loads((r/'data/pilot/prepared/manifest.json').read_text());trainkeys={x['state_key'] for x in trainmanifest['records'] if x['split']=='train'}
assert not keys&trainkeys
(out/'games_data_test.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
audit=audit_dataset(out/'games_data_test.json');assert audit['overlap_rows']==0
files={str(p.relative_to(out)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(out.rglob('*')) if p.is_file() and p.name!='manifest.json'}
manifest={'version':'self-created-domain-validation112-v1','purpose':'Own held-out validation, NOT course final test','games':dict(counts),'training_state_overlap':0,'course_test_state_overlap':0,'files':files}
(out/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2));print('VALIDATION112_READY',dict(counts),flush=True)
base=r/'models/Qwen2.5-VL-3B-Instruct'
for mode in ['answer','analysis']:
 m=r/'outputs/first-round'/mode/'merged-model';backup=r/'outputs/export-backups'/mode;backup.mkdir(parents=True,exist_ok=True)
 for name in ['processor_config.json','chat_template.jinja']:
  p=m/name
  if p.exists():shutil.move(str(p),str(backup/name))
 for p in base.iterdir():
  if p.is_file() and p.name in ['config.json','generation_config.json','tokenizer.json','tokenizer_config.json','preprocessor_config.json','chat_template.json','vocab.json','merges.txt','special_tokens_map.json']:
   if (m/p.name).exists() and not (backup/p.name).exists():shutil.copy2(m/p.name,backup/p.name)
   shutil.copy2(p,m/p.name)
 args=json.loads((m/'args.json').read_text());assert args['use_chat_template'] is True
 print('EXPORT_ASSETS_READY',mode,flush=True)
