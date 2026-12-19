// An unchanged scan and a local export on a copy of the checked action.
// The originals in ../transfer remain byte-identical.
import {readFileSync,writeFileSync,mkdtempSync} from 'node:fs';
import {join} from 'node:path';
import {pathToFileURL,fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
import assert from 'node:assert/strict';

function checked(name,hash) {
  const bytes=readFileSync(new URL('../transfer/'+name,import.meta.url));
  assert.equal(createHash('sha256').update(bytes).digest('hex'),hash);
  return bytes;
}
const scan=checked('cosets.mjs','fd3e39e2088862766b3b8357cdcc1935017a9b40dfede977ab9b1f89eebfa208');
const test=checked('janko3.mjs','9a91f16180cca2f8c01b20aa20a2154e1a9e8e1dbad1566ce3fb72d905533431');
const end=test.toString('utf8').trimEnd();
assert(end.endsWith('}'));
const local=mkdtempSync(join(process.argv[2]||process.cwd(),'j3-check-'));
const action=join(local,'janko3.mjs'), script=join(local,'cosets.mjs');
writeFileSync(script,scan);
writeFileSync(action,'export let result;\n'+end.slice(0,-1)+
  'result={a,b,words,S,orbit,move,id};\n}\n');
process.argv.splice(2,Infinity,fileURLToPath(new URL('../../Shared/catalogue_data/words.json',
  import.meta.url)),'7','action');
await import(pathToFileURL(script).href);
const {S,orbit,move,id,words}=(await import(pathToFileURL(action).href)).result;
const first=id(''),x='ab';
const involutions=[...S].filter(([z,w])=> z!==first && move(z,w)===first);
const single=involutions.every(([z])=>orbit.has(z));
assert.equal(involutions.length,35);
assert(single);
console.log('involutions in Sylow and single class',involutions.length,single);
let largest=1;
function extend(A,from) {
  largest=Math.max(largest,A.size);
  for (let i=from;i<involutions.length;i++) {
    const [z,w]=involutions[i];
    if (A.has(z)) continue;
    if (![...A].every(([h,v])=>move(z,v)===move(h,w))) continue;
    const next=new Map(A);
    for (const [h,v] of A) next.set(move(h,w),v+w);
    extend(next,i+1);
  }
}
extend(new Map([[first,'']]),0);
assert.equal(largest,16);
console.log('largest elementary order',largest);

let reverser=null;
let count=0;
for (const [z,w] of orbit) {
  if (!reverser && id('b'+w+'b')===z) reverser=w;
  const c=w+x;
  if (id(c.repeat(3))!==first) continue;
  const tuple=[w,w,c,c+c];
  if (!words.every(row=>id(row.map(i=>tuple[i]).join(''))===first)) continue;
  count++;
}
console.log('reverser for b',reverser,'candidate images at fixed ab',count);
assert.equal(reverser,'aBaBaBaBaBabababababa');
assert.equal(count,19);
