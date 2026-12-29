"""Optional live check. Sends generic catalog requests only, never user files."""
import json
from urllib.request import Request, urlopen
from pathlib import Path

cfg=json.loads((Path(__file__).resolve().parents[1]/'ai-wardrobe/mcp.json').read_text('utf8'))
url=cfg['mcpServers']['wardrobe-gallery']['url']
if url!='https://ai-pose-gallery.anhao.app/mcp':
    raise ValueError('Unexpected gallery endpoint')

def call(name, **args):
    data=json.dumps(dict(jsonrpc='2.0',id=1,method='tools/call',
                         params=dict(name=name,arguments=args))).encode()
    req=Request(url,data,{'User-Agent':'AI-Wardrobe/0.1.0 (gallery compatibility test)','Content-Type':'application/json','Accept':'application/json, text/event-stream'})
    with urlopen(req,timeout=25) as res:
        raw=res.read(8000000).decode()
    if raw.startswith(('event:', 'data:')):
        raw=next(line[5:] for line in raw.splitlines() if line.startswith('data:'))
    reply=json.loads(raw)
    if 'error' in reply or reply['result'].get('isError'):
        raise RuntimeError('Gallery call failed: '+name)
    return reply['result']['content']

for kind in ('costumes','poses'):
    blocks=call('search_'+kind,limit=3,random=True,include_nsfw=False,include_preview=False)
    item=next(x for x in json.loads(blocks[0]['text'])['items'] if x.get('is_nsfw') is False)
    details=call('get_item_detail',type=item['type'],id=item['id'],include_image=True)
    assert any(b['type']=='text' for b in details)
    print(kind,item['id'],[b['type'] for b in details])
