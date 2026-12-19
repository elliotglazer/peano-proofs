import assert from 'node:assert/strict'
import {presentation,enumerate} from './cosets.mjs'
const P=presentation(17)
assert.equal(P.names,'abcdefg')
assert.throws(()=>enumerate(P,'abce','',50,48))
assert.throws(()=>enumerate(P,'abce','',80,47))
assert.throws(()=>enumerate(P,'abce','d',80,48))
const u=enumerate(P,'abce','',75,48)
const v=enumerate(P,'abcefg','abce',148991,60480)
const w=enumerate(P,'abcdefg','abcefg',2216391,170775)
assert.equal(u*v*w,495766656000)
console.log(17,'upper',u*v*w,'3 rejections')
