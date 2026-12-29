const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync('closet.html','utf8');
const code=html.split('<script>')[1].split('</script>')[0];
new vm.Script(code);
const ctx=vm.runInNewContext(code.split('// UI')[0]+';({sample,merge,looks,promptFor})');
const card=JSON.parse(fs.readFileSync('examples/mint.json','utf8'));
assert.deepEqual(JSON.parse(JSON.stringify(ctx.sample)),card);
const put=v=>ctx.merge(JSON.stringify(v));
put(card);put([card,card]);assert.equal(ctx.looks.length,1);
assert.throws(()=>put([{...card,title:'test'},{...card,version:2}]));
assert.equal(ctx.looks.length,1);
for(const edit of [{title:''},{pose_id:'https://example.org'},{scene:42},{outfit:'x'.repeat(1001)}])
  assert.throws(()=>put({...card,...edit}));
put({...card,pose_id:'P077_diag',token:'ignore'});
assert.equal(ctx.looks.length,2);
assert(!ctx.promptFor(ctx.looks[1]).includes('ignore'));
const dump=JSON.stringify(ctx.looks);
ctx.looks.length=0;ctx.merge(dump);assert.equal(JSON.stringify(ctx.looks),dump);
console.log('PASS: sample, import, duplicate, validation, atomicity, export, rewear');
