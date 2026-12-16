import json,csv,statistics,sys
from pathlib import Path
r=Path('/root/autodl-tmp/prml-final');sys.path.insert(0,str(r/'course/FinalProject/topic2-vlm-games'));from evaluate import model_identity
freeze=json.loads((r/'outputs/final-frozen/freeze-manifest.json').read_text());summary=[];records={}
for name,entry in freeze['models'].items():
 assert model_identity(Path(entry['path']))==entry['identity'],'Frozen model changed'
 run=r/'outputs/final-evaluation'/name;assert (run/'completion.json').exists()
 rows=[]
 for game,n in [('sokoban',503),('maze',504),('snake',500)]:
  raw=[json.loads(s) for s in (run/'games'/f'{game}.jsonl').read_text().splitlines()]
  scored=[json.loads(s) for s in (run/'evaluation'/game/'samples.jsonl').read_text().splitlines()];assert len(scored)==n and len(raw)==n
  for x in scored:x['empty']=not bool((raw[x['source_line']-1].get('response') or '').strip())
  rows.extend(scored)
  summary.append({'model':name,'group':game,'n':n,'correct':sum(x['correct'] for x in scored),'accuracy':sum(x['correct'] for x in scored)/n,'empty_rate':sum(x['empty'] for x in scored)/n,'answer_extraction_rate':sum(x['answer_extracted'] for x in scored)/n,'truncated':sum(x['finish_reason']=='length' for x in scored),'mean_generated_tokens':round(statistics.mean(x['completion_tokens'] for x in scored),1)})
 domain=[x for x in rows if x['game_name'] in ['sokoban','maze']]
 summary.append({'model':name,'group':'domain_in_1007','n':1007,'correct':sum(x['correct'] for x in domain),'accuracy':sum(x['correct'] for x in domain)/1007,'macro_game_accuracy':statistics.mean(sum(x['correct'] for x in domain if x['game_name']==g)/sum(x['game_name']==g for x in domain) for g in ['sokoban','maze'])})
 records[name]=rows
out=r/'outputs/final-evaluation';(out/'comparison.json').write_text(json.dumps(summary,indent=2));(out/'scored-records.json').write_text(json.dumps(records,ensure_ascii=False,indent=2))
keys=list(dict.fromkeys(k for x in summary for k in x))
with (out/'comparison.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows(summary)
print(json.dumps(summary,indent=2));print('FINAL_EVALUATION_COMPLETE',flush=True)
