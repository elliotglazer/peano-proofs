// A second implementation for the binary stream only. C checks the specification.
import assert from 'node:assert/strict';
import { readFileSync, readdirSync } from 'node:fs';
import { registerHooks } from 'node:module';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';

const [source, samples] = process.argv.slice(2);
// Load the pinned TypeScript directly, without fetching or rewriting modules.
registerHooks({
  resolve(specifier, context, next) {
    const local = /^\.\/[a-z_0-9]+\.js$/.test(specifier);
    return next(local ? specifier.slice(0, -3) + '.ts' : specifier, context);
  }
});
const { MmbFile, MmbError } = await import(pathToFileURL(join(source, 'mmb.ts')));
const { verify } = await import(pathToFileURL(join(source, 'verify.ts')));
const names = readdirSync(samples).sort();
const cases = {
  finite: ['bd-in-sg-slot', 'nonfresh-index', 'original', 'truncated',
    'truth-in-sg-slot', 'unproved-cancelRight', 'unproved-inputBounded',
    'unproved-sectionPasses'],
  rank: ['captured-replacement', 'original', 'same-binder', 'truncation',
    'unguarded-induction', 'unjustified-remainder-value', 'unproved-cancelRight',
    'unproved-cellUnique', 'unproved-simpleMask']
};
assert.deepEqual(names, Object.entries(cases).flatMap(([p, tests]) =>
  tests.map(t => p + '.' + t + '.mmb')).sort());
let accepted = 0;
for (const name of names) {
  const [project, label] = name.split('.');
  const input = new Uint8Array(readFileSync(join(samples, name)));
  let f;
  try {
    f = MmbFile.parse(input);
  } catch (error) {
    assert(error instanceof MmbError && label.startsWith('trunc'));
    console.log(name, 'rejected at parse');
    continue;
  }
  const result = verify(f);
  if (label === 'original') {
    assert(result.ok && !result.capped && !result.failures.length && !result.sorried.length);
    assert.equal(result.verified, project === 'finite' ? 53 : 86);
    console.log(name, 'accepted declarations', result.verified, 'proof steps',
      result.proofSteps, 'unifier steps', result.unifySteps);
    accepted++;
  } else {
    assert(!result.ok && result.failures.length > 0 && !result.sorried.length);
    console.log(name, 'rejected at verification');
  }
}
assert.equal(accepted, 2);
console.log('Binary streams only. Two accepted, fifteen rejected. Six specification-only changes are outside this test.');
