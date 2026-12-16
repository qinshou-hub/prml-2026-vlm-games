from pathlib import Path
import requests,html,re
from urllib.parse import urljoin,unquote,urlsplit
root=Path('/root/autodl-tmp/prml-final')
lines=(root/'wheelhouse/download-list.txt').read_text().splitlines()
out=[]
for i in range(0,len(lines),3):
 filename=lines[i+1].split('=',1)[1]
 name=filename.split('-',1)[0].replace('_','-')
 index=f'http://mirrors.aliyun.com/pypi/simple/{name}/'
 r=requests.get(index,timeout=30);r.raise_for_status()
 links=re.findall(r'href=[\"\x27]([^\"\x27]+)',r.text)
 match=next(urljoin(index,html.unescape(u)).split('#')[0] for u in links if unquote(urlsplit(u).path).endswith('/'+filename))
 out.extend([match,lines[i+1],lines[i+2]])
 print('Resolved mirror URL:',filename,flush=True)
(root/'wheelhouse/mirror-list.txt').write_text('\n'.join(out)+'\n')
