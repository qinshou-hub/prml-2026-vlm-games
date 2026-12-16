"""Restore complete model from authenticated private Release downloads."""
from pathlib import Path
import argparse,json,hashlib,tarfile,shutil
p=argparse.ArgumentParser();p.add_argument('--assets',default='model-download');a=p.parse_args()
root=Path(__file__).resolve().parent;assets=Path(a.assets).resolve();tmp=assets/'model.tar'
if (root/'model').exists():raise SystemExit('model/ already exists; restore in a fresh checkout.')
def digest(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8*1024*1024),b''):h.update(b)
 return h.hexdigest()
parts=json.loads((assets/'model-parts.json').read_text())
for x in parts:
 f=assets/x['name']
 assert f.stat().st_size==x['bytes'] and digest(f)==x['sha256'],f
with tmp.open('wb') as output:
 for x in parts:
  with (assets/x['name']).open('rb') as source:shutil.copyfileobj(source,output)
with tarfile.open(tmp) as tar:
 for x in tar.getmembers():
  resolved=(root/x.name).resolve()
  assert resolved.is_relative_to(root/'model') and not x.issym() and not x.islnk(),x.name
 tar.extractall(root,filter='data')
for name,expected in json.loads((root/'model-sha256.json').read_text()).items():assert digest(root/name)==expected,name
tmp.unlink();print('MODEL_RESTORED_AND_HASHES_VERIFIED')
