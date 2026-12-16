import json,re,collections,statistics
from pathlib import Path
r=Path('/root/autodl-tmp/prml-final');out=r/'outputs/error-quality-audit'
D={'up':(-1,0),'down':(1,0),'left':(0,-1),'right':(0,1)}
coord=lambda s:[tuple(map(int,x)) for x in re.findall(r'\(\s*(-?\d+)\s*,\s*(-?\d+)\s*\)',s)]
details=collections.Counter();fail=[]
for game in ['maze','sokoban']:
 p=r/'data/pilot'/game/'data.json'
 for row in json.loads(p.read_text()):
  a=str(row.get('analysis') or '');q=int(row['question_id']);state=json.loads((p.parent/row['state']).read_text())
  if game=='maze' and q==4:
   match=re.search(r'total number of turns is\s*(\d+)',a,re.I)
   details['maze_turn_final_count_checked']+=bool(match)
   if match and int(match.group(1))!=int(row['answer']):fail.append((row['data_id'],'analysis_turn_count_wrong'))
   section=re.search(r'Therefore, the path is:\s*(.*?)\n\nThen',a,re.S)
   if section:
    path=coord(section.group(1));g=state['maze'];ok=path[0]==tuple(state['playerPosition']) and path[-1]==tuple(state['endPosition'])
    seq=[]
    for u,v in zip(path,path[1:]):
     delta=v[0]-u[0],v[1]-u[1];ok=ok and delta in D.values() and 0<=v[0]<len(g) and 0<=v[1]<len(g[0]) and g[v[0]][v[1]]!=1;seq.append(delta)
    turns=sum(u!=v for u,v in zip(seq,seq[1:]));ok=ok and turns==int(row['answer'])
    details['maze_turn_final_path_checked']+=1
    if not ok:fail.append((row['data_id'],'analysis_final_path_or_turns_wrong'))
  if game=='maze' and q==3:
   m=re.search(r'right sequence of movements are:\s*(.*?)(?:\n|$)',a,re.I)
   if m:
    details['maze_path_summary_checked']+=1
    chosen=row['options'][ord(str(row['answer']))-65]
    moves=lambda s:re.findall(r'\b(up|down|left|right)\b',s.lower())
    if moves(m.group(1))!=moves(chosen):fail.append((row['data_id'],'analysis_final_path_differs_from_option'))
  if game=='sokoban':
   player=next((i,j) for i,line in enumerate(state['grid']) for j,v in enumerate(line) if v in [5,6])
   m=re.search(r'Player position:\s*(\([^\n]+\))',a)
   if m:
    details['sokoban_analysis_initial_player_checked']+=1
    if coord(m.group(1))!=[player]:fail.append((row['data_id'],'analysis_initial_player_wrong'))
rawannotations={x['data_id']:x for x in json.loads((r/'data/validation112/games_data_test.json').read_text())}
modeltrace={};case_examples=[]
for mode in ['answer','analysis']:
 allrows=[];invalid=[];trace_samples=0
 for game in ['maze','sokoban']:
  raw=[json.loads(s) for s in (r/'outputs/validation112'/mode/'games'/f'{game}.jsonl').read_text().splitlines()]
  scores=[json.loads(s) for s in (r/'outputs/validation112'/mode/'evaluation'/game/'samples.jsonl').read_text().splitlines()]
  for score in scores:
   allrows.append(score);response=raw[score['source_line']-1]['response'];row=rawannotations[score['data_id']]
   if mode=='analysis' and game=='maze':
    steps=re.findall(r'Go (up|down|left|right), from \((\d+),\s*(\d+)\) to \((\d+),\s*(\d+)\)',response)
    if steps:
     trace_samples+=1;g=json.loads((r/'data/validation112'/row['state']).read_text())['maze'];bad=0
     for direction,fr,fc,tr,tc in steps:
      u=int(fr),int(fc);v=int(tr),int(tc);expected=u[0]+D[direction][0],u[1]+D[direction][1]
      if v!=expected or not(0<=v[0]<len(g) and 0<=v[1]<len(g[0])) or g[v[0]][v[1]]==1:bad+=1
     if bad:invalid.append({'data_id':score['data_id'],'invalid_moves':bad,'total_parsed_moves':len(steps),'correct':score['correct']})
   if not score['correct'] and ((game=='maze' and score['question_id'] in [4,5]) or (game=='sokoban' and score['question_id'] in [1,3])):
    if not any(x['model']==mode and x['game']==game and x['question_id']==score['question_id'] for x in case_examples):case_examples.append({'model':mode,'game':game,'question_id':score['question_id'],'data_id':score['data_id'],'question':row['question'],'reference':score['reference_answer'],'prediction':score['model_answer'],'response_start':response[:1300],'response_end':response[-500:]})
 modeltrace[mode]={'mean_generated_tokens':round(statistics.mean(x['completion_tokens'] for x in allrows),1),'median_generated_tokens':statistics.median(x['completion_tokens'] for x in allrows),'maze_outputs_with_parseable_steps':trace_samples,'maze_outputs_with_illegal_steps':len(invalid),'illegal_step_cases':invalid}
filt=json.loads((r/'data/first-round/prepared/paired-length-filter.json').read_text());manifest=json.loads((r/'data/pilot/prepared/manifest.json').read_text());excluded=[]
for split in ['train','validation']:
 recs=[x for x in manifest['records'] if x['split']==split]
 for i in filt[split]['excluded_overlength']:
  rec=recs[i];excluded.append({'split':split,'game':rec['game'],'data_id':rec['data_id']})
result={'additional_analysis_checks':dict(details),'analysis_check_failures':fail,'model_outputs':modeltrace,'excluded_overlength_samples':excluded}
(out/'detail_audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2));(out/'case_examples.json').write_text(json.dumps(case_examples,ensure_ascii=False,indent=2));print(json.dumps(result,ensure_ascii=False,indent=2));print('DETAIL_AUDIT_COMPLETE')
