import json,time,gc
from pathlib import Path
import torch
from PIL import Image
from transformers import AutoProcessor,Qwen2_5_VLForConditionalGeneration
from peft import PeftModel
root=Path('/root/autodl-tmp/prml-final');torch.set_num_threads(8)
base=root/'models/Qwen2.5-VL-3B-Instruct';pilot=root/'outputs/pilot-analysis-lora'
row=json.loads((root/'data/pilot/prepared/validation_analysis.jsonl').read_text().splitlines()[0])
processor=AutoProcessor.from_pretrained(base,local_files_only=True)
message=[{'role':'user','content':[{'type':'image','image':row['images'][0]},{'type':'text','text':row['messages'][0]['content'].removeprefix('<image>\n')}]}]
text=processor.apply_chat_template(message,tokenize=False,add_generation_prompt=True)
image=Image.open(row['images'][0]).convert('RGB')
batch=processor(text=[text],images=[image],return_tensors='pt',add_special_tokens=False).to('cuda')
results={};logits={}
@torch.no_grad()
def check(name,model):
 model.eval();model.config.use_cache=True
 scores=model(**batch).logits[0,-1].float().cpu();logits[name]=scores
 values,ids=scores.topk(5)
 output=model.generate(**batch,max_new_tokens=48,do_sample=False,use_cache=True)
 new=output[0,batch['input_ids'].shape[1]:].tolist()
 results[name]={'first_token_ids':ids.tolist(),'first_token_logits':values.tolist(),'first_token_strings':processor.tokenizer.convert_ids_to_tokens(ids.tolist()),'generated_ids':new,'text':processor.decode(new,skip_special_tokens=True),'raw':processor.decode(new,skip_special_tokens=False)}
 print(name,json.dumps(results[name],ensure_ascii=False),flush=True)
def load(path):
 model,info=Qwen2_5_VLForConditionalGeneration.from_pretrained(path,torch_dtype=torch.bfloat16,attn_implementation='sdpa',local_files_only=True,output_loading_info=True)
 print('LOAD_INFO',str(path),json.dumps(info,default=str)[:4000],flush=True)
 return model.to('cuda')
model=load(base);check('base',model)
model=PeftModel.from_pretrained(model,pilot/'adapter',is_trainable=False);check('adapter',model)
model=model.merge_and_unload();check('runtime_merge',model)
del model;gc.collect();torch.cuda.empty_cache()
model=load(pilot/'merged-model');check('disk_merge',model)
results['logit_differences']={k:float((v-logits['adapter']).abs().max()) for k,v in logits.items()}
(root/'outputs/diagnose-empty.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
print('DIAGNOSTIC_COMPLETE',flush=True)
