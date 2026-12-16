import json,csv,statistics,collections
from pathlib import Path
r=Path('/root/autodl-tmp/prml-final');oldset={(x['game_name'],x['data_id']) for x in json.loads((r/'data/validation112/games_data_test.json').read_text())};extra={(x['game_name'],x['data_id']) for x in json.loads((r/'data/validation-extra4/games_data_test.json').read_text())}
def read(path):
 result=[]
 for f in (path/'evaluation').glob('*/samples.jsonl'):
  for s in f.read_text().splitlines():
   x=json.loads(s);raw=json.loads(Path(x['source_file']).read_text().splitlines()[x['source_line']-1]);x['empty']=not bool((raw.get('response') or '').strip());result.append(x)
 return result
summary=[];details={}
for name in ['base','answer','analysis','clean-analysis']:
 if name=='clean-analysis':
  path=r/'outputs/stage-a-eval/clean116';assert (path/'completion.json').exists();rows=read(path)
 else:
  path=r/'outputs/validation112'/name;ex=r/'outputs/stage-a-eval'/(name+'-extra4');assert (ex/'completion.json').exists();rows=read(path)+read(ex)
 for label,keys in [('original112',oldset),('extra4',extra)]:
  xs=[x for x in rows if (x['game_name'],x['data_id']) in keys];assert len(xs)==len(keys)
  n=len(xs);correct=sum(x['correct'] for x in xs);empty=sum(x['empty'] for x in xs);extracted=sum(x['answer_extracted'] for x in xs)
  summary.append({'model':name,'set':label,'n':n,'correct':correct,'accuracy':correct/n,'empty':empty,'empty_rate':empty/n,'extracted':extracted,'extraction_rate':extracted/n,'truncated':sum(x['finish_reason']=='length' for x in xs),'mean_completion_tokens':round(statistics.mean(x['completion_tokens'] for x in xs),1)})
 details[name]=rows
out=r/'outputs/stage-a';(out/'comparison.json').write_text(json.dumps(summary,indent=2));(out/'scored-records.json').write_text(json.dumps(details,ensure_ascii=False,indent=2))
with (out/'comparison.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(summary[0]));w.writeheader();w.writerows(summary)
print(json.dumps(summary,indent=2));print('STAGE_A_COMPLETE',flush=True)
