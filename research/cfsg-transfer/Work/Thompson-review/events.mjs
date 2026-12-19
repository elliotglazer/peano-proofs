// Supply finite label assignments and proposed consequences to the separate
// binary check. No table or checkpoint is read or written.
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { createHash } from 'node:crypto'

assert.equal(process.argv.length, 2)
const file = new URL('../T11/th-cosets.mjs', import.meta.url)
const bytes = readFileSync(file)
assert.equal(createHash('sha256').update(bytes).digest('hex'),
             'ea0e93b2ade4bff6d7631408c54191c5f5793ce8b8fb2a7bc73c1424a24d2342')
let src = bytes.toString().replaceAll('import.meta.url', JSON.stringify(file.href))
function after(pattern, addition) {
  assert.equal(src.split(pattern).length, 2)
  src = src.replace(pattern, pattern + '\n' + addition)
}
after('function link(x,q,y) {', 'trace.push(["input", x,q,y])')
after('const z=adj(y,inv[twist[pos]])',
      'trace.push(["slot", B*(x>>9)+col[slots[pos]], q, z])')
after('function merge(x,y) {', 'trace.push(["equal", x,-1,y])')
after('parent[r]=B*s+a', 'trace.push(["map", B*r,-1,B*s+a])')
after('if (st.set[g]) return', 'trace.push(["fix", B*r,-1,B*r+g])')
after("check(rows<cap,'row cap')",
      'trace.push(["fresh", B*r+col[i], letter[i], B*(rows+1)])')
// Avoid contaminating the stream. Console output has no computational effect.
src = src.replaceAll('console.log(', 'ignored(') + '\nfunction ignored(){}\n'
src += '\nlet trace = []\nexport {trace,wd,enumerate}\n'
const {trace,wd,enumerate} = await import('data:text/javascript;base64,'+Buffer.from(src).toString('base64'))
assert.equal(enumerate('H',5000),17472)
const h = trace.splice(0)
assert.throws(() => enumerate('T',209,1), /row cap/)
process.stdout.write(JSON.stringify({wd, H:h, T:trace}))
