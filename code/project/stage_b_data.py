import sys,json,hashlib,random,collections,shutil,subprocess
from pathlib import Path
from PIL import Image
import numpy as np
r=Path('/root/autodl-tmp/prml-final');course=r/'course/FinalProject/topic2-vlm-games';b=r/'data/stage-b';b.mkdir(exist_ok=True)
sys.path.insert(0,str(course/'generators'));sys.path.insert(0,str(course/'evaluation'))
from state_guard import state_key,load_exclusions,audit_dataset
from infer import build_prompt
mode=sys.argv[1]
if mode=='init':
 old=set()
 for game in ['sokoban','maze']:
  parent=r/'data/pilot'/game
  for row in json.loads((parent/'data.json').read_text()):old.add(state_key(game,json.loads((parent/row['state']).read_text())))
 (b/'old-state-keys.json').write_text(json.dumps(sorted(old)))
 (b/'excluded-states.txt').write_text('\n'.join(sorted(load_exclusions()|old))+'\n');print('EXCLUSIONS_READY',len(old),'old states excluded',flush=True)
elif mode=='sokoban':
 sys.path.insert(0,str(course/'generators/sokoban'));import main
 random.seed(20261216);np.random.seed(20261216)
 main.generate_dataset(1000,str(b/'raw/sokoban'),b/'excluded-states.txt')
elif mode=='prepare':
 from transformers import AutoProcessor
 processor=AutoProcessor.from_pretrained(r/'models/Qwen2.5-VL-3B-Instruct',min_pixels=56*56,max_pixels=512*512,local_files_only=True)
 lookup={};strata=collections.defaultdict(list);rows_by_key=collections.defaultdict(list);duplicate_rows=0;first_path={};audits={}
 forbidden=load_exclusions(b/'excluded-states.txt')
 for game in ['sokoban','maze']:
  parent=b/'raw'/game;audits[game]=audit_dataset(parent/'data.json',b/'excluded-states.txt');assert audits[game]['overlap_rows']==0
  for row in json.loads((parent/'data.json').read_text()):
   state=json.loads((parent/row['state']).read_text());key=state_key(game,state);assert key not in forbidden
   if key in first_path and first_path[key]!=(game,row['state']):duplicate_rows+=1;continue
   if key not in first_path:first_path[key]=(game,row['state']);strata[game,row['plot_level']].append(key)
   rows_by_key[key].append((row,parent));lookup[game,row['data_id']]=key
 validation=set()
 for (game,level),keys in sorted(strata.items()):
  ordered=sorted(keys,key=lambda x:hashlib.sha256(('stage-b-20261216:'+x).encode()).hexdigest());n=max(1,round(len(keys)*.1));validation.update(ordered[:n])
 trainkeys=set(rows_by_key)-validation;assert not trainkeys&validation
 records=[];prepared=b/'prepared';prepared.mkdir(exist_ok=True);valdir=b/'validation';valdir.mkdir(exist_ok=True)
 sets={'train':[],'validation':[]};rawval=[];counts=collections.Counter();lengths=[]
 for key,entries in rows_by_key.items():
  split='validation' if key in validation else 'train'
  for row,parent in entries:
   image=str((parent/row['image']).resolve());question=build_prompt(row,'qwen-json');answer=json.dumps({'answer':str(row['answer'])},ensure_ascii=False)
   sample={'messages':[{'role':'user','content':question},{'role':'assistant','content':answer}],'images':[image]}
   user={'role':'user','content':[{'type':'image','image':image},{'type':'text','text':question.removeprefix('<image>\n')}]}
   text=processor.apply_chat_template([user,sample['messages'][1]],tokenize=False,add_generation_prompt=False)
   with Image.open(image) as im:tokens=processor(text=[text],images=[im.convert('RGB')],return_tensors='pt',add_special_tokens=False)['input_ids'].shape[1]
   assert tokens<=3072,(row['data_id'],tokens);lengths.append(tokens);sets[split].append(sample);counts[row['game_name']+':'+split]+=1
   records.append({'game':row['game_name'],'data_id':row['data_id'],'state_key':key,'split':split,'plot_level':row['plot_level'],'tokens':tokens})
   if split=='validation':
    item=dict(row)
    for field in ['image','state']:
     src=parent/row[field];rel=Path(field+'s')/row['game_name']/src.name;dest=valdir/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest);item[field]=str(rel)
    rawval.append(item)
 for split,data in sets.items():(prepared/f'{split}_answer.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in data))
 maxlen=2048 if max(lengths)<=2048 else 3072
 report={'split_seed':20261216,'sokoban_generation_seed':20261216,'maze_generation_seed':None,'counts':dict(counts),'train_states':len(trainkeys),'validation_states':len(validation),'train_validation_overlap':0,'old_and_course_test_state_overlap':0,'duplicate_rows_removed':duplicate_rows,'max_sequence_tokens':max(lengths),'training_max_length':maxlen,'effective_training_rows':len(sets['train'])//4*4,'records':records,'raw_audits':audits}
 (prepared/'manifest.json').write_text(json.dumps(report,indent=2));(valdir/'games_data_test.json').write_text(json.dumps(rawval,ensure_ascii=False,indent=2))
 assert audit_dataset(valdir/'games_data_test.json',b/'excluded-states.txt')['overlap_rows']==0
 files={str(p.relative_to(valdir)):hashlib.sha256(p.read_bytes()).hexdigest() for p in valdir.rglob('*') if p.is_file() and p.name!='manifest.json'}
 (valdir/'manifest.json').write_text(json.dumps({'version':'stage-b-frozen-domain-validation-v1','purpose':'Own held-out validation, NOT official course test','files':files},indent=2))
 print(json.dumps({k:v for k,v in report.items() if k!='records'},indent=2),flush=True);print('STAGE_B_DATA_READY',flush=True)
else:raise ValueError(mode)
