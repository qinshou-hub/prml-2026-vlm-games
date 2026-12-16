"""Prepare a NEW Linux working directory; original evidence remains untouched."""
import argparse,json,shutil,hashlib
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--workspace',required=True);a=p.parse_args()
src=Path(__file__).resolve().parent;dst=Path(a.workspace).expanduser().resolve()
if dst.exists():raise SystemExit('Workspace must not exist; use a new path.')
dst.mkdir(parents=True)
shutil.copytree(src/'code/project',dst/'code')
shutil.copytree(src/'code/course',dst/'course/FinalProject/topic2-vlm-games')
shutil.copytree(src/'data',dst/'data')
for f in (src/'code').glob('*.sh'):shutil.copy2(f,dst/f.name)
old='/root/autodl-tmp/prml-final'
for parent in [dst/'code',dst/'data']:
 for f in parent.rglob('*'):
  if f.is_file() and f.suffix in ['.py','.json','.jsonl','.txt']:
   t=f.read_text(encoding='utf-8');f.write_text(t.replace(old,str(dst)),encoding='utf-8')
for f in dst.glob('*.sh'):f.write_text(f.read_text().replace(old,str(dst)))
# Refresh ONLY our relocated validation manifests, not official test resources.
for f in (dst/'data').rglob('manifest.json'):
 d=json.loads(f.read_text())
 if isinstance(d.get('files'),dict):
  d['files']={k:hashlib.sha256((f.parent/k).read_bytes()).hexdigest() for k in d['files']}
  f.write_text(json.dumps(d,ensure_ascii=False,indent=2))
print('Prepared',dst)
print('Next: create env/, provide original base under models/Qwen2.5-VL-3B-Instruct, then read README.')
