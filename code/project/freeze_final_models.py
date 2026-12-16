import json,sys,shutil,hashlib,datetime,subprocess
from pathlib import Path
r=Path('/root/autodl-tmp/prml-final');course=r/'course/FinalProject/topic2-vlm-games';sys.path.insert(0,str(course))
from evaluate import model_identity
out=r/'outputs/final-frozen';out.mkdir(exist_ok=True)
assert not (out/'freeze-manifest.json').exists(),'Final models already frozen; reuse existing manifest'
subprocess.run(['git','diff','--exit-code','--','evaluate.py','evaluation'],cwd=course,check=True)
source={'base':r/'models/Qwen2.5-VL-3B-Instruct','first-direct':r/'outputs/first-round/answer/merged-model','stage-b':r/'outputs/stage-b/direct-answer/merged-model'}
manifest={'frozen_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'selection_basis':'Stage B highest domain validation macro accuracy; no Snake results used','model_selection_closed':True,'course_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=course,text=True).strip(),'protocol':{'temperature':0,'max_new_tokens':4096,'batch_size':4,'max_num_seqs':4,'max_model_len':8192,'gpu_count':1},'models':{}}
for name,src in source.items():
 dst=out/name/'Qwen2.5-VL-3B-Instruct';dst.parent.mkdir(exist_ok=True);assert not dst.exists(),str(dst)
 shutil.copytree(src,dst);identity=model_identity(dst);assert identity==model_identity(src)
 manifest['models'][name]={'source':str(src),'path':str(dst),'identity':identity}
 for p in dst.rglob('*'):
  if p.is_file():p.chmod(p.stat().st_mode&~0o222)
 print('MODEL_FROZEN',name,flush=True)
manifest['evaluation_code_hashes']={str(p.relative_to(course)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [course/'evaluate.py',*sorted((course/'evaluation').rglob('*.py'))]}
manifest['test_manifest_sha256']=hashlib.sha256((course/'test_data/manifest.json').read_bytes()).hexdigest()
(out/'freeze-manifest.json').write_text(json.dumps(manifest,indent=2));print('FINAL_MODELS_FROZEN',flush=True)
