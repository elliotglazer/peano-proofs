// Fixed witnesses for StrongSporadic.md. Inputs and hashes are checked in
// actor-data.mjs as in SporadicLifts.md §2. Matrices act on columns.
import assert from 'node:assert/strict';
import {checked} from './actor-data.mjs';

const tests = [
  [13, 18,      11],
  [15, 'abcde', 11],
  [16, 'ab',    28],
  [17, 2,       14],
  [18, 'ab',    11],
  [21, 'b',      7],
  [23, 'abcde',  7],
];

for (const [index,source,period] of tests) {
  const {name,n,p,R,word} = checked(index);
  const g = typeof source === 'string' ? word(source) : R[source];
  assert(g.length === n*n);
  const e = new Uint8Array(n);
  e[0]=1;
  let v=e;
  for (let j=1;j<=period;j++) {
    const w = new Uint8Array(n);
    for (let i=0;i<n;i++) {
      let a=0;
      for (let h=0;h<n;h++) a+=g[i*n+h]*v[h];
      w[i]=a%p;
    }
    v=w;
    assert.equal(v.every((x,i)=> x===e[i]),j===period);
  }
  assert(period%7===0 || period%11===0);
  console.log(index,name,source,'period',period);
}
