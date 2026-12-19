// Small, deterministic matrix arithmetic for the B5 recognition checks.
import assert from 'node:assert/strict';
export function matrices(n,q) {
  assert([2,3,4,8].includes(q));
  const seq=k=>Array.from({length:k},(_,i)=>i);
  const zero=()=>new Uint8Array(n*n);
  const add=(a,b)=>q===3?(a+b)%3:a^b;
  const times=(a,b)=>{
    if(q===3)return (a*b)%3;
    let c=0;
    for(;b;b>>=1){
      if(b&1)c^=a;
      a<<=1;
      if(a&q)a^=q|3; // X^2+X+1 and X^3+X+1
    }
    return c;
  };
  const tab=seq(q).map(a=>seq(q).map(b=>times(a,b)));
  const one=zero();
  for(let i=0;i<n;i++)one[i*n+i]=1;
  const eq=(a,b)=>a.length===b.length&&a.every((v,i)=>b[i]===v);
  const key=a=>Buffer.from(a).toString("base64");
  function mul(a,b){
    const c=zero();
    const rows=[];
    for(let i=0;i<n;i++){
      const r=[];
      for(let j=0;j<n;j++) if(b[i*n+j])r.push(j);
      rows.push(r);
    }
    for(let i=0;i<n;i++)for(let j=0;j<n;j++){
      const x=a[i*n+j];
      if(x)for(const k of rows[j])c[i*n+k]=add(c[i*n+k],tab[x][b[j*n+k]]);
    }
    return c;
  }
  function inverse(a) {
    const d=a.slice(), r=one.slice();
    for(let i=0;i<n;i++){
      let t=i;
      while(t<n&&!d[t*n+i])t++;
      assert(t<n,"singular");
      const s=tab[d[t*n+i]].indexOf(1);
      for(const m of [d,r])for(let j=0;j<n;j++){
        const a=m[i*n+j],b=m[t*n+j];
        m[t*n+j]=a;m[i*n+j]=tab[s][b];
      }
      for(let k=0;k<n;k++)if(k!==i&&d[k*n+i]){
        const w=q===3?3-d[k*n+i]:d[k*n+i];
        for(const m of [d,r])for(let j=0;j<n;j++)m[k*n+j]=add(m[k*n+j],tab[w][m[i*n+j]]);
      }
    }
    assert(eq(d,one)); assert(eq(mul(r,a),one));
    return r;
  }
  const prod=(...a)=>a.reduce(mul,one);
  const pow=(a,e)=>{let x=one;for(;e;e>>=1,a=mul(a,a))if(e&1)x=mul(x,a);return x;};
  const commute=(a,b)=>eq(mul(a,b),mul(b,a));
  const conj=(x,g)=>prod(inverse(g),x,g);
  const comm=(x,g)=>prod(inverse(x),inverse(g),x,g);
  function rank3(xs,tests){
    assert.equal(xs.length,3);
    let all=[one];
    for(const x of xs){
      assert(eq(mul(x,x),one));
      assert(all.every(y=>commute(x,y)));
      all=all.concat(all.map(y=>mul(x,y)));
    }
    const witnesses=all.slice(1).map(x=>tests.findIndex(y=>!commute(x,y)));
    assert(witnesses.every(i=>i>=0),"central product among the seven");
    return witnesses;
  }
  return {n,q,seq,zero,add,times,tab,one,eq,key,mul,prod,pow,commute,conj,comm,inverse,rank3};
}

// Values of x_i(1) - 1 for the half-Frobenius rows in v2 §23.
// An integer encodes row*n + column + (coefficient-1)*n^2.
// Signed nodes in order -0,-1,...,+0,+1,... . See Quaternion.md for provenance.
const entries={"G2":[[7,23,80,47,30],[15,39],[1,66,25,41,18],[9,33]],"F4":[[107,161,241,484,539,593],[80,214,295,430,511,620],[53,133,160,268,323,377,457,565,592,647,375],[26,187,240,294,348,402,456,510,538,674,400],[82,136,191,434,514,568],[55,164,245,380,461,595],[28,83,110,218,299,326,407,515,542,622,300],[1,137,165,219,272,353,381,435,488,649,275]]};
export function special(tag){
  assert(tag==="G2"||tag==="F4");
  const z=matrices(tag==="G2"?7:26,tag==="G2"?3:2);
  const {n,one,eq,mul,inverse,prod}=z;
  const r=entries[tag].length/2;
  const all=entries[tag].map(weights=>{
    const x=one.slice();
    for(const v of weights){assert.equal(x[v%(n*n)],0);x[v%(n*n)]=1+Math.floor(v/(n*n));}
    return x;
  });
  function decode(w,tau=false) {
    const xs=[...w].map(a=>{
      const positive=a===a.toUpperCase();
      const i=a.toLowerCase().charCodeAt(0)-97;
      assert(i>=0&&i<r);
      return all[(positive?r:0)+(tau?r-1-i:i)];
    });
    return prod(...xs);
  }
  const fixed=w=>{const a=decode(w); assert(eq(a,decode(w,true)));return a;};
  return {...z,r,decode,fixed};
}
