// Binary verification with digama0/mm0 at d2ba6e7d, Node 24.
import {registerHooks} from 'node:module';
import {readFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {pathToFileURL} from 'node:url';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
const [src, ...paths] = process.argv.slice(2);
const files = {
  arena:'968cafa23fa048f8b08c1e043a4802e5487dffef',
  el:'c1b6490a29658b92b3d09f7c6dba2bcf0c7b2678',
  machine:'c418bcbceb6800d2b5bc6eff49dd4261aa05a166',
  mmb:'156e1d55151876337ed1eb5f34d00ba7daf811fd',
  msg:'6bdb2a321c979a452fbaace1db88eac214668fb0',
  types:'106331d18a0775d866ce247b33a17cd581be2b67',
  unifier:'7e163f442a80f4f2d4ed158e77035d0144cf05bf',
  verify:'c805d92924140f6a5bade1c02a7a2347f2117657'
};
for (const [name,oid] of Object.entries(files)) {
  const buf=readFileSync(resolve(src,name+'.ts'));
  assert.equal(createHash('sha1').update('blob '+buf.length+'\0').update(buf).digest('hex'),oid);
}
registerHooks({resolve(spec,ctx,next) {
  return next(/^\.\/[a-z_0-9]+\.js$/.test(spec) ? spec.slice(0,-3)+'.ts' : spec,ctx);
}});
const {MmbFile} = await import(pathToFileURL(resolve(src,'mmb.ts')));
const {verify} = await import(pathToFileURL(resolve(src,'verify.ts')));
assert(paths.length);
for (const fn of paths) {
  const r = verify(MmbFile.parse(new Uint8Array(readFileSync(fn))));
  if (!r.ok) console.error(r.failures.slice(0,3));
  assert(r.ok && !r.capped && !r.failures.length && !r.sorried.length);
  console.log(fn,'declarations',r.verified,'proof steps',r.proofSteps,'unifier steps',r.unifySteps);
}
