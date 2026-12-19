// Run the pinned, reviewed 48 replay with one more orbit calculation.
// Resolve its single relative catalogue path against the original file.
import { readFileSync } from 'node:fs'
import { createHash } from 'node:crypto'
const file=new URL('../../HighRank/projective/diagram_action.mjs',import.meta.url)
const bytes=readFileSync(file)
if (createHash('sha256').update(bytes).digest('hex')!==
    'b8a4240ba3715bc4d92c4c4ed129871c785b96be749676abc270d6395f5feb88') {
  throw new Error('different 48 replay')
}
const extra=`
const suborbits=[0,8,3].map(p=>tree(h,p))
for (const v of suborbits) for (const w of suborbits) if (v!==w)
  check(v.parent[w.point]<0,'intersecting suborbits')
const lengths=suborbits.map(v=>v.pts.length)
check(lengths.join() === '1,31671,275264','suborbit lengths')
check(lengths.reduce((x,y)=>x+y,0)===N,'suborbit sum')
console.log('F suborbits at 0,8,3',...lengths)
export {t,h,u}
`
const src=bytes.toString('utf8').replace('import.meta.url',JSON.stringify(file.href))+extra
export const {t,h,u}=await import('data:text/javascript;base64,'+Buffer.from(src).toString('base64'))
