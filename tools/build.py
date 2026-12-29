"""Build only allowlisted files with Python 3.10+."""
import json
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / 'ai-wardrobe'
DIST = ROOT / 'dist'
FILES = ['plugin.json', 'mcp.json', 'skills/virtual-fitting/SKILL.md']
PUBLIC = ['install.py','tools/test_install.py','INSTALL.md','README.md','LICENSE','.gitignore','gpt/Setup.md','gpt/Instructions.txt',
          'examples/mint.json','closet.html','tools/build.py','tools/test.js',
          'tools/smoke.py','PRIVACY.md']

def package(target, base, files):
    with ZipFile(target,'w',ZIP_DEFLATED) as z:
        for name in files:
            path = base / name
            assert path.resolve().is_relative_to(base.resolve()) and not path.is_symlink()
            content = path.read_bytes()
            for marker in ('C:'+chr(92), 'asdk_'+'app_', 'Bearer'+' ', 'sk-'+'proj-'):
                assert marker not in content.decode('utf8'), name
            z.writestr(name,content)
    with ZipFile(target) as z:
        assert z.namelist()==files and z.testzip() is None
        print(target.name,z.namelist())

def build():
    DIST.mkdir(exist_ok=True)
    info, mcp = [json.loads((PLUGIN / f).read_text('utf8')) for f in FILES[:2]]
    assert info['name']==PLUGIN.name
    assert len(info['extensions']['com.openai']['interface']['shortDescription'])<=30
    assert mcp['mcpServers']['wardrobe-gallery']['url']=='https://ai-pose-gallery.anhao.app/mcp'
    header,body=(PLUGIN / FILES[2]).read_text('utf8').removeprefix('---\n').split('\n---\n',1)
    # Only the two plain single-line YAML scalars used by this project.
    meta=dict(line.split(': ',1) for line in header.splitlines())
    assert meta['name']=='virtual-fitting' and meta['description']
    assert all(': ' not in v and ' #' not in v for v in meta.values())
    sample=body.split('~~~json\n')[1].split('\n~~~')[0]
    assert json.loads(sample)['version']==1
    (ROOT/'examples/mint.json').write_text(sample+'\n','utf8')
    (ROOT/'gpt/Instructions.txt').write_text(body.strip()+'\n\n若沒有可用圖庫工具，直接採用使用者提供的圖片或設計服裝與姿勢。不要聲稱呼叫了 MCP。\n','utf8')
    package(DIST/'ai-wardrobe.zip',PLUGIN,FILES)
    if (ROOT/'README.md').exists():
        package(DIST/'ai-wardrobe-source.zip',ROOT,PUBLIC+['ai-wardrobe/'+n for n in FILES])

if __name__=='__main__':
    build()
