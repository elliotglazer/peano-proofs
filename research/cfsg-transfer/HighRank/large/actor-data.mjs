// Common exact input checks for SporadicLifts.md and ONan.md.
// The two source records, formats and original credits are given in
// ../../B6/SporadicRank.md §§2,4 and ../../B7/Sporadic.md §§1,3.
import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import assert from 'node:assert/strict';

function read(path, hash) {
  const b = readFileSync(new URL(path, import.meta.url));
  assert.equal(createHash('sha256').update(b).digest('hex'), hash);
  return b.toString('utf8');
}
const rows = JSON.parse(read('../../Shared/catalogue_data/words.json',
  '49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198')).rows;
const {groups} = JSON.parse(read('../../B6/rank-data.json',
  'dbcfd6ae9155a36900767df33b5a40d34851183703c76390785a647efbe5727d'));
const pair = JSON.parse(read('../../B7/data/sporadic.json',
  '72ad64167e7df3ad8f18a97ff68eb1e2a273b9ed0ff9fed8bc01b1fd1c162a75'));

export const range = n => Array.from({length:n}, (_, i) => i);
export const key = x => Buffer.from(x).toString('base64');
const inputs = {
  13:['Suz',3,64,34], 14:['ONan',3,154,29], 15:['Co1',2,24,45],
  16:['Co2',2,22,10], 17:['Co3',2,22,24], 18:['Fi22',3,77,13],
  21:['HN',5,133,19], 23:['Th',2,248,39]
};

export function checked(index) {
  const [name,p,n,len] = inputs[index], row = rows[index];
  assert.equal(row.name, name);
  assert.equal(row.words.length, len);
  const id = new Uint8Array(n*n);
  for (let i=0;i<n;i++) id[i*n+i]=1;
  const eq = (x,y) => x.length===y.length && x.every((a,i)=>a===y[i]);
  function mul(x,y) {
    const z = new Uint8Array(n*n), r = new Uint32Array(n);
    for (let i=0;i<n*n;i+=n) {
      r.fill(0);
      for (let j=0;j<n;j++) if (x[i+j]) {
        const c=x[i+j], b=n*j;
        for (let k=0;k<n;k++) r[k]+=c*y[b+k];
      }
      for (let k=0;k<n;k++) z[i+k]=r[k]%p;
    }
    return z;
  }
  function pow(x,k) {
    assert(Number.isInteger(k) && k>=0 && k<65536);
    let r=id;
    for (;k;k>>=1) {
      if (k&1) r=mul(r,x);
      if (k>=2) x=mul(x,x);
    }
    return r;
  }
  function inverse(x) {
    const a=x.slice(), b=id.slice();
    for (let i=0;i<n;i++) {
      let k=i;
      while (k<n && !a[k*n+i]) k++;
      assert(k<n);
      let t=1;
      while (t<p && t*a[k*n+i]%p!==1) t++;
      assert(t<p);
      for (const m of [a,b]) for (let j=0;j<n;j++) {
        const v=m[i*n+j];
        m[i*n+j]=t*m[k*n+j]%p;
        if (k!==i) m[k*n+j]=v;
      }
      for (let l=0;l<n;l++) if (l!==i && a[l*n+i]) {
        const z=p-a[l*n+i];
        for (const m of [a,b]) for (let j=0;j<n;j++)
          m[l*n+j]=(m[l*n+j]+z*m[i*n+j])%p;
      }
    }
    assert(eq(a,id) && eq(mul(b,x),id) && eq(mul(x,b),id));
    return b;
  }
  function unpack(s) {
    const b=Buffer.from(s,'base64'), d=Math.ceil(Math.log2(p));
    assert.equal(s,b.toString('base64'));
    assert.equal(b.length,Math.ceil(n*n*d/8));
    const x=new Uint8Array(n*n);
    for (let i=0;i<b.length*8;i++) if ((b[i>>3]>>(i%8))&1) {
      assert(i<n*n*d);
      x[Math.floor(i/d)]|=1<<(i%d);
    }
    assert(x.every(a=>a<p));
    return x;
  }
  function binary(lines,width) {
    assert.equal(lines.length,n);
    const x=new Uint8Array(n*n);
    for (let i=0;i<n;i++) {
      assert.equal(lines[i].length*width,n);
      for (let j=0;j<lines[i].length;j++) {
        const a=parseInt(lines[i][j],1<<width);
        assert(a>=0 && a<(1<<width));
        for (let h=0;h<width;h++) x[i*n+j*width+h]=a>>h&1;
      }
    }
    return x;
  }
  let gens;
  const d=groups[name], u=pair[name];
  if (d) {
    assert.equal(d.p,p); assert.equal(d.n,n);
    gens=d.out.map(unpack);
  } else {
    assert.deepEqual(u.words,row.words);
    if (index===16) gens=u.seeds.map(s=>binary(s,1));
    else {
      assert.equal(index,23);
      const lines=read('../../B7/data/ThImages.txt',
        'cbcb459ea21d52abf86b66273669944dfc70d24445816f9d219de9f137e977cd')
        .trim().split(/\r?\n/);
      assert.equal(lines.length,8*n);
      gens=range(8).map(i=>binary(lines.slice(i*n,(i+1)*n),4));
    }
  }
  assert.equal(gens.length,row.generators);
  const signed=gens.flatMap(x=>[x,inverse(x)]);
  const product=(base,letters)=>Array.from(letters).reduce((x,i)=> {
    assert(base[i]); return mul(x,base[i]);
  },id);
  const word=s=>product(signed,Array.from(s,c=>
    2*(c.toLowerCase().charCodeAt(0)-97)+Number(c!==c.toLowerCase())));
  for (const w of row.words) assert(eq(product(signed,w),id));
  assert(gens.some(g=>!eq(g,id)));
  const A={name,n,p,id,gens,eq,mul,inverse,word,pow};
  if (index===14) return A;
  if (d) {
    const R=d.recovery.map(word);
    for (const [i,j] of d.instructions) {
      assert(R[j] && (i<0 || R[i]));
      R.push(i<0 ? pow(R[j],-i) : mul(R[i],R[j]));
    }
    return {...A,R,E:d.result.map(i=>R[i])};
  }
  if (index===16) {
    const R=u.q.map(w=>product(gens,w));
    return {...A,R,E:u.d.map(w=>product(R,w))};
  }
  const [a,b]=u.std.map(w=>product(signed,w.map(i=>2*(Math.abs(i)-1)+Number(i<0))));
  const R=u.w.map(w=>product({a,b},w)), [c,e]=R;
  const h=u.p.map(w=>product({c,d:e},w));
  return {...A,R,E:[mul(h[5],h[6]),h[7],h[8],h[9]]};
}
