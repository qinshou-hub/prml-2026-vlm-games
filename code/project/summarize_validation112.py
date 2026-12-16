import json,csv,collections
from pathlib import Path
r=Path('/root/autodl-tmp/prml-final/outputs/validation112');summary=[]
for model in ['base','answer','analysis']:
 p=r/model;assert (p/'completion.json').exists(),model
 scored=list(csv.DictReader((p/'evaluation/by_game.csv').open()))
 total=sum(int(x['samples']) for x in scored);assert total==112,(model,total)
 correct=sum(int(x['correct']) for x in scored);extracted=sum(int(x['answer_extracted']) for x in scored)
 raw=[json.loads(line) for f in (p/'games').glob('*.jsonl') for line in f.read_text().splitlines()];assert len(raw)==112
 empty=sum(not str(x.get('response') or '').strip() for x in raw)
 rec={'model':model,'samples':total,'correct':correct,'accuracy':correct/total,'empty_answers':empty,'empty_rate':empty/total,'answer_extracted':extracted,'answer_extraction_rate':extracted/total,'truncated':sum(x.get('finish_reason')=='length' for x in raw)}
 summary.append(rec)
(r/'comparison.json').write_text(json.dumps(summary,indent=2))
with (r/'comparison.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(summary[0]));w.writeheader();w.writerows(summary)
print(json.dumps(summary,indent=2));print('VALIDATION112_COMPLETE',flush=True)
