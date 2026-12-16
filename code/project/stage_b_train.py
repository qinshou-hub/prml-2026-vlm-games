"""Paired first-round domain-only LoRA comparison, one training pass."""
import argparse,json,random,time,os
from pathlib import Path
import torch
from PIL import Image
from transformers import AutoProcessor,Qwen2_5_VLForConditionalGeneration
from peft import LoraConfig,get_peft_model
root=Path('/root/autodl-tmp/prml-final')
p=argparse.ArgumentParser();p.add_argument('--steps',type=int,default=0);p.add_argument('--mode',choices=['answer','analysis'],required=True);a=p.parse_args()
out=root/'outputs/stage-b/direct-answer';out.mkdir(parents=True,exist_ok=True)
assert not (out/'completion.json').exists(),'Completed run already exists'
random.seed(2026);torch.manual_seed(2026);torch.cuda.manual_seed_all(2026);torch.set_num_threads(8)
start=time.time();modeldir=root/'models/Qwen2.5-VL-3B-Instruct'
processor=AutoProcessor.from_pretrained(modeldir,min_pixels=56*56,max_pixels=512*512,local_files_only=True)
model=Qwen2_5_VLForConditionalGeneration.from_pretrained(modeldir,torch_dtype=torch.bfloat16,attn_implementation='sdpa',local_files_only=True).to('cuda')
model.config.use_cache=False
suffixes=('q_proj','k_proj','v_proj','o_proj','gate_proj','up_proj','down_proj')
targets=[n for n,m in model.named_modules() if isinstance(m,torch.nn.Linear) and 'visual' not in n and n.rsplit('.',1)[-1] in suffixes]
assert targets
model=get_peft_model(model,LoraConfig(r=8,lora_alpha=16,lora_dropout=0.05,target_modules=targets,task_type='CAUSAL_LM'))
model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={'use_reentrant':False})
model.enable_input_require_grads();model.print_trainable_parameters()
param_name,probe=next((n,p) for n,p in model.named_parameters() if p.requires_grad and 'lora_B' in n)
probe_before=probe.detach().float().cpu().clone()
prepared=root/'data/stage-b/prepared'
maximum_length=json.loads((prepared/'manifest.json').read_text())['training_max_length']
train=[json.loads(s) for s in (prepared/f'train_{a.mode}.jsonl').read_text().splitlines()]
val=[json.loads(s) for s in (prepared/f'validation_{a.mode}.jsonl').read_text().splitlines()]
random.shuffle(train)
validation=val
if a.steps==0:a.steps=len(train)//4
assert a.steps>0
def encode(row):
 image=Image.open(row['images'][0]).convert('RGB')
 question=row['messages'][0]['content'].removeprefix('<image>\n')
 user={'role':'user','content':[{'type':'image','image':row['images'][0]},{'type':'text','text':question}]}
 prefix=processor.apply_chat_template([user],tokenize=False,add_generation_prompt=True)
 full=processor.apply_chat_template([user,{'role':'assistant','content':row['messages'][1]['content']}],tokenize=False,add_generation_prompt=False)
 batch=processor(text=[full],images=[image],return_tensors='pt',add_special_tokens=False)
 pre=processor(text=[prefix],images=[image],return_tensors='pt',add_special_tokens=False)
 n=pre['input_ids'].shape[1]
 if batch['input_ids'].shape[1]>maximum_length:raise ValueError('Unexpected overlength sample after length audit')
 assert torch.equal(pre['input_ids'],batch['input_ids'][:,:n]),'Prompt token boundary mismatch'
 labels=batch['input_ids'].clone();labels[:,:n]=-100
 assert (labels!=-100).any()
 batch['labels']=labels
 return {k:v.to('cuda') if isinstance(v,torch.Tensor) else v for k,v in batch.items()}
@torch.no_grad()
def validation_loss():
 model.eval();total=0.;tokens=0
 for row in validation:
  batch=encode(row)
  if batch is None:continue
  count=(batch['labels']!=-100).sum().item()
  with torch.autocast('cuda',dtype=torch.bfloat16):loss=model(**batch).loss
  total+=loss.item()*count;tokens+=count
 assert tokens
 return total/tokens
before=validation_loss();print('VALIDATION_LOSS_BEFORE',before,flush=True)
opt=torch.optim.AdamW([p for p in model.parameters() if p.requires_grad],lr=1e-4,weight_decay=0.01)
opt.zero_grad();history=[];accum=4;used=0;skipped=0;micro_loss=0.;step=0;train_start=time.time()
model.train()
for row in train:
 batch=encode(row)
 if batch is None:skipped+=1;continue
 with torch.autocast('cuda',dtype=torch.bfloat16):loss=model(**batch).loss
 if not torch.isfinite(loss):raise RuntimeError('Non-finite training loss')
 (loss/accum).backward();micro_loss+=loss.item();used+=1
 if used%accum:continue
 norm=torch.nn.utils.clip_grad_norm_([p for p in model.parameters() if p.requires_grad],1.0)
 opt.step();opt.zero_grad();step+=1
 record={'step':step,'train_loss':micro_loss/accum,'grad_norm':float(norm),'elapsed_seconds':time.time()-train_start}
 history.append(record);print(json.dumps(record),flush=True);micro_loss=0.
 (out/'history.json').write_text(json.dumps(history,indent=2))
 if step%50==0:
  checkpoint=out/f'checkpoint-{step}';model.save_pretrained(checkpoint);processor.save_pretrained(checkpoint)
  torch.save({'optimizer':opt.state_dict(),'step':step,'seed':2026},checkpoint/'optimizer.pt')
 if step>=a.steps:break
assert step==a.steps
seconds=time.time()-train_start;after=validation_loss()
delta=(probe.detach().float().cpu()-probe_before).abs().max().item();assert delta>0,'Adapter parameters did not update'
model.save_pretrained(out/'adapter');processor.save_pretrained(out/'adapter')
metrics={'purpose':'stage B, expanded domain data, direct answer supervision','supervision':a.mode,'seed':2026,'optimizer_steps':step,'gradient_accumulation':accum,'training_examples_used':used,'skipped_overlength_examples':skipped,'validation_examples':len(validation),'validation_loss_before':before,'validation_loss_after':after,'training_seconds':seconds,'seconds_per_optimizer_step':seconds/step,'peak_gpu_allocated_gib':torch.cuda.max_memory_allocated()/2**30,'peak_gpu_reserved_gib':torch.cuda.max_memory_reserved()/2**30,'probe_parameter':param_name,'maximum_parameter_change':delta,'total_seconds':time.time()-start,'torch':torch.__version__,'gpu':torch.cuda.get_device_name(),'max_pixels':512*512,'max_sequence_length':maximum_length,'lora_rank':8}
(out/'metrics.json').write_text(json.dumps(metrics,indent=2));print(json.dumps(metrics,indent=2),flush=True)
merged=model.merge_and_unload();merged.save_pretrained(out/'merged-model',max_shard_size='4GB');processor.save_pretrained(out/'merged-model')
export_meta={'model_type':'qwen2_5_vl','template':'qwen2_5_vl','tuner_type':'full','swift_version':'4.5.3','use_chat_template':True,'truncation_strategy':'raise'}
(out/'merged-model'/'args.json').write_text(json.dumps(export_meta,indent=2))
AutoProcessor.from_pretrained(modeldir,local_files_only=True).save_pretrained(out/'merged-model')
import shutil
export_backup=out/'export-assets-backup';export_backup.mkdir(exist_ok=True)
for fname in ['processor_config.json','chat_template.jinja']:
    current=out/'merged-model'/fname
    if current.exists():shutil.move(str(current),str(export_backup/fname))
for fname in ['config.json','generation_config.json','tokenizer.json','tokenizer_config.json','preprocessor_config.json','chat_template.json','vocab.json','merges.txt','special_tokens_map.json']:
    if (modeldir/fname).exists():shutil.copy2(modeldir/fname,out/'merged-model'/fname)
(out/'completion.json').write_text(json.dumps({'status':'complete','time':time.time()}));print('STAGE_B_TRAINING_COMPLETE',a.mode,flush=True)
