import json,csv,statistics,collections
from pathlib import Path
r=Path('/root/autodl-tmp/prml-final');out=r/'outputs/stage-b'
def read(p):
 assert (p/'completion.json').exists(),str(p)
 result=[]
 for f in (p/'evaluation').glob('*/samples.jsonl'):
  rawfile=p/'games'/f'{f.parent.name}.jsonl';raw=[json.loads(s) for s in rawfile.read_text().splitlines()]
  for s in f.read_text().splitlines():
   x=json.loads(s);x['empty']=not bool((raw[x['source_line']-1].get('response') or '').strip());result.append(x)
 return result
def metrics(name,label,rows):
 n=len(rows);assert n
 games={}
 for g in ['sokoban','maze']:
  xs=[x for x in rows if x['game_name']==g]
  if xs:games[g]={'n':len(xs),'correct':sum(x['correct'] for x in xs),'accuracy':sum(x['correct'] for x in xs)/len(xs)}
 return {'model':name,'dataset':label,'n':n,'correct':sum(x['correct'] for x in rows),'accuracy':sum(x['correct'] for x in rows)/n,'macro_game_accuracy':statistics.mean(x['accuracy'] for x in games.values()),'empty_rate':sum(x['empty'] for x in rows)/n,'answer_extraction_rate':sum(x['answer_extracted'] for x in rows)/n,'truncated':sum(x['finish_reason']=='length' for x in rows),'mean_generated_tokens':round(statistics.mean(x['completion_tokens'] for x in rows),1),'games':games}
expected={(x['game_name'],x['data_id']) for x in json.loads((r/'data/stage-b/validation/games_data_test.json').read_text())}
records={};summary=[]
for name in ['base','first-direct','raw-analysis','clean-analysis','stage-b-direct']:
 rows=read(r/'outputs/stage-b-eval'/name);assert {(x['game_name'],x['data_id']) for x in rows}==expected;assert len(rows)==len(expected)
 records[name]=rows;summary.append(metrics(name,'new_frozen_validation',rows))
old=json.loads((r/'outputs/stage-a/scored-records.json').read_text());old['stage-b-direct']=read(r/'outputs/stage-b-eval/stage-b-regression116')
old112={(x['game_name'],x['data_id']) for x in json.loads((r/'data/validation112/games_data_test.json').read_text())};extra={(x['game_name'],x['data_id']) for x in json.loads((r/'data/validation-extra4/games_data_test.json').read_text())}
for name,rows in old.items():
 for label,keys in [('original112',old112),('extra4',extra)]:
  xs=[x for x in rows if (x['game_name'],x['data_id']) in keys];assert len(xs)==len(keys);summary.append(metrics(name,label,xs))
(out/'comparison.json').write_text(json.dumps(summary,indent=2));(out/'validation-records.json').write_text(json.dumps(records,ensure_ascii=False,indent=2))
flat=[{k:v for k,v in x.items() if k!='games'} for x in summary]
with (out/'comparison.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(flat[0]));w.writeheader();w.writerows(flat)
print(json.dumps(summary,indent=2));print('STAGE_B_COMPLETE',flush=True)
