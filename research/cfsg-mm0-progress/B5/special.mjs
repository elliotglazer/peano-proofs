// Fixed words in the half-Frobenius rows. The optional argument checks the
// numerical constants against the project's half-certificate.json, including sign.
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {special,matrices} from "./matrices.mjs";

function pairs(M,G,w) {
  assert(/^(\d\d)+$/.test(w));
  return M.prod(...w.match(/../g).map(([i,j])=>M.comm(G[i],G[j])));
}
function quaternion(M,G,[w,d],[v,e]){
  const {pow,mul,eq,one,commute}=M;
  const a=pow(pairs(M,G,w),d),b=pow(pairs(M,G,v),e),z=mul(a,a);
  assert(eq(mul(b,b),z)&&eq(pow(mul(a,b),2),z)&&eq(mul(z,z),one));
  assert(!commute(z,pairs(M,G,"10")));
}

const data=process.argv[2]?JSON.parse(readFileSync(process.argv[2],"utf8")):undefined;
for(const [tag,base,certs] of [
  ["G2",["ABAAaaABAAaAAB","AABAaaABAAaAABAB"],[["032",1],["0302",1],["00003",1]]],
  ["F4",["BCBbBCBbB","AD"],[["01",2],["001",2],["100",2]]],
]){
  const {n,q,r,eq,zero,prod,pow,comm,decode,fixed,rank3}=special(tag);
  if(data){
    assert.equal(data[tag].n,n);assert.equal(data[tag].p,q);
    assert.equal(data[tag].roots.length,2*r);
    const labels=new Set();
    for(const [s,i,...parts] of data[tag].roots){
      const name=String.fromCharCode((s===1?65:97)+i);
      const expected=zero();
      for(const [j,k,x] of parts.flat())expected[j*n+k]=(expected[j*n+k]+x+q)%q;
      assert(eq(expected,decode(name)));
      labels.add(name);
    }
    assert.equal(labels.size,2*r);
  }
  const changeSign=w=>[...w].map(c=>c===c.toUpperCase()?c.toLowerCase():c.toUpperCase()).join("");
  const G=base.concat(base.map(changeSign)).map(fixed);
  const xs=certs.map(([w,k])=>pow(comm(prod(...[...w.slice(0,-1)].map(i=>G[i])),G[w.at(-1)]),k));
  const tests=G.flatMap(a=>G.map(b=>comm(a,b)));
  console.log(tag,"fixed root words verified, seven noncentrality witnesses",rank3(xs,tests).join(","));
  const M=special(tag);
  if(tag==="G2"){
    const [a,b,c]=xs,S=[a,b,c,M.mul(a,b),M.mul(a,c),M.mul(b,c),M.prod(a,b,c)];
    const bridge=M.conj(a,pairs(M,G,"3023"));
    const exps=[7,9,7,3,9,7,9];
    S.forEach((x,i)=>assert(eq(pow(M.mul(x,bridge),exps[i]),M.one)));
    console.log("Ree G2: seven conjugate involutions via odd products");
  } else {
    quaternion(M,G,["01323123",2],["011001321031",2]);
    console.log("Ree F4 and Tits: quaternion eight survives central projection");
  }
}

{
  const M=matrices(4,4);
  const {one,eq,mul,add,tab}=M;
  const star=A=>A.map((_,j)=>{const t=A[4*(j%4)+Math.floor(j/4)];return tab[t][t];});
  const G=[[1,1,0,0],[0,1,1,0],[0,0,1,1],[1,1,1,1],[1,1,1,2],[1,1,2,3]].map(v=>{
    const X=one.slice();
    for(let i=0;i<4;i++)for(let j=0;j<4;j++)X[4*i+j]=add(X[4*i+j],tab[v[i]][tab[v[j]][v[j]]]);
    assert(eq(mul(X,X),one)&&eq(mul(star(X),X),one));return X;
  });
  quaternion(M,G,["355342535310",3],["254301",3]);
  console.log("Unitary degree four at q=2: quaternion eight survives central projection");
}
