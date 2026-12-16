from pathlib import Path
import requests
from packaging.tags import sys_tags
from packaging.utils import parse_wheel_filename
root=Path('/root/autodl-tmp/prml-final'); tags=set(sys_tags())
packages=[('vllm','0.24.0'),('torch','2.11.0'),('nvidia-cudnn-cu13','9.19.0.56'),('nvidia-cusparselt-cu13','0.8.0'),('nvidia-nccl-cu13','2.28.9'),('nvidia-nvshmem-cu13','3.4.5'),('triton','3.6.0')]
lines=[]
for name,version in packages:
 d=requests.get(f'https://pypi.org/pypi/{name}/{version}/json',timeout=20);d.raise_for_status()
 for entry in d.json()['urls']:
  if not entry['filename'].endswith('.whl'):continue
  try:compatible=bool(parse_wheel_filename(entry['filename'])[3]&tags)
  except Exception:continue
  if compatible:
   url='https://mirrors.aliyun.com/pypi/packages/'+entry['url'].split('/packages/',1)[1]
   lines.extend([url,'  out='+entry['filename'],'  checksum=sha-256='+entry['digests']['sha256']])
   print(name,version,round(entry['size']/1048576),'MB',flush=True);break
 else:raise RuntimeError('No compatible wheel '+name)
(root/'wheelhouse/download-list.txt').write_text('\n'.join(lines)+'\n')
