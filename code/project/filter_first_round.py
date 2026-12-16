import json
from pathlib import Path
from PIL import Image
from transformers import AutoProcessor
root=Path('/root/autodl-tmp/prml-final');source=root/'data/pilot/prepared';out=root/'data/first-round/prepared';out.mkdir(parents=True,exist_ok=True)
processor=AutoProcessor.from_pretrained(root/'models/Qwen2.5-VL-3B-Instruct',min_pixels=56*56,max_pixels=512*512,local_files_only=True)
report={}
for split in ['train','validation']:
 rows={mode:[json.loads(s) for s in (source/f'{split}_{mode}.jsonl').read_text().splitlines()] for mode in ['answer','analysis']}
 assert len(rows['answer'])==len(rows['analysis'])
 keep=[];excluded=[]
 for i,(a,b) in enumerate(zip(rows['answer'],rows['analysis'])):
  assert a['images']==b['images'] and a['messages'][0]==b['messages'][0]
  image=Image.open(a['images'][0]).convert('RGB');lengths=[]
  for row in [a,b]:
   user={'role':'user','content':[{'type':'image','image':row['images'][0]},{'type':'text','text':row['messages'][0]['content'].removeprefix('<image>\n')}]}
   text=processor.apply_chat_template([user,row['messages'][1]],tokenize=False,add_generation_prompt=False)
   inputs=processor(text=[text],images=[image],return_tensors='pt',add_special_tokens=False)
   lengths.append(inputs['input_ids'].shape[1])
  (keep if max(lengths)<=2048 else excluded).append(i)
 for mode in ['answer','analysis']:
  (out/f'{split}_{mode}.jsonl').write_text(''.join(json.dumps(rows[mode][i],ensure_ascii=False)+'\n' for i in keep))
 report[split]={'source_rows':len(rows['answer']),'kept':len(keep),'excluded_overlength':excluded,'kept_source_indices':keep}
 print(split,len(keep),'kept;',len(excluded),'excluded',flush=True)
(out/'paired-length-filter.json').write_text(json.dumps(report,indent=2))
