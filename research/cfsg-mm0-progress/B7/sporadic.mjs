// Direct matrices for sporadic rank tests. Sources and changes in Sporadic.md.
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
const read=p=>readFileSync(new URL("./data/"+p,import.meta.url),"utf8");
const data=JSON.parse(read("sporadic.json"));
const list=(n,f=i=>i)=>Array.from({length:n},(_,i)=>f(i));
function algebra(n){
  const w=Math.ceil(n/32),zero=()=>new Uint32Array(n*w),I=zero();
  const flip=(A,i,j)=>{A[i*w+(j>>5)]^=1<<(j&31)};
  const bit=(A,i,j)=>A[i*w+(j>>5)]>>>(j&31)&1;
  for(let i=0;i<n;i++)flip(I,i,i);
  const eq=(A,B)=>A.every((x,i)=>x===B[i]);
  function decode(rows,width){
    assert.equal(rows.length,n);
    const A=zero();
    rows.forEach((s,i)=>{
      assert.equal(s.length*width,n);
      Array.from(s).forEach((c,j)=>{
        const x=parseInt(c,1<<width);assert(x>=0&&x<1<<width);
        for(let k=0;k<width;k++)if(x>>k&1)flip(A,i,width*j+k);
      });
    });
    return A;
  }
  function mul(A,B){
    const C=zero(),table=new Uint32Array(w*16),cols=Math.ceil(n/4);
    // Four-row windows, with missing rows of the last block treated as zero.
    for(let block=0;block<cols;block++){
      for(let b=0;b<4;b++){
        const off=(block*4+b)*w,width=(1<<b)*w;
        for(let j=0;j<width;j++)table[j+width]=table[j]^B[off+j%w];
      }
      for(let i=0;i<n;i++){
        let k=w*((A[i*w+(block>>3)]>>>(4*(block&7)))&15);
        for(let j=i*w;j<i*w+w;j++)C[j]^=table[k++];
      }
    }
    return C;
  }
  function inv(A){
    const B=A.slice(),C=I.slice();
    for(let i=0;i<n;i++){
      let k=i;while(k<n&&!bit(B,k,i))k++;
      assert(k<n);
      if(i!==k)for(const M of [B,C])for(let j=0;j<w;j++)
        [M[i*w+j],M[k*w+j]]=[M[k*w+j],M[i*w+j]];
      for(let l=0;l<n;l++)if(l!==i&&bit(B,l,i))for(let j=0;j<w;j++){
        B[l*w+j]^=B[i*w+j];C[l*w+j]^=C[i*w+j];
      }
    }
    assert(eq(B,I)&&eq(mul(A,C),I)&&eq(mul(C,A),I));return C;
  }
  function pow(A,e){
    let v=I;
    while(e){if(e%2)v=mul(v,A);e>>=1;if(e)A=mul(A,A)}
    return v;
  }
  const comm=(A,B)=>eq(mul(A,B),mul(B,A));
  const evalword=(M,word)=>Array.from(word).reduce((X,t)=>mul(X,M[t]),I);
  const signed=M=>M.flatMap(X=>[X,inv(X)]);
  function elementary(M){
    for(const A of M){assert(!eq(A,I)&&eq(pow(A,3),I));for(const B of M)assert(comm(A,B))}
    let L=[I];
    for(const A of M){const L1=L.map(X=>mul(X,A));L=L.concat(L1,L1.map(X=>mul(X,A)))}
    // Compare the entire arrays, without a hash collision assumption.
    for(let i=0;i<L.length;i++)for(let j=0;j<i;j++)assert(!eq(L[i],L[j]));
    return L.length;
  }
  function checkLocal(seeds,local){
    const rows=seeds.slice();
    for(const [x,y] of local.prog)rows.push(x<0?pow(rows[y],-x):mul(rows[x],rows[y]));
    const z=rows[local.inv],M=local.outs.map(i=>rows[i]);
    assert(!eq(z,I)&&eq(mul(z,z),I)&&M.every(x=>comm(x,z)));
    assert.equal(elementary(M),27);
  }
  return {decode,eq,inv,mul,I,pow,comm,evalword,signed,elementary,checkLocal};
}
function co2(){
  const D=data.Co2;
  assert.equal(D.words.length,10);
  assert.equal(D.seeds.length,2);
  const {decode,eq,inv,mul,I,pow,evalword,signed,elementary,checkLocal}=algebra(22);
  const seeds=D.seeds.map(rows=>decode(rows,1)),[a,b]=seeds;
  assert(eq(mul(a,a),I)&&eq(pow(b,5),I));checkLocal(seeds,D.local);
  const M=signed(seeds);
  const rels=D.words.map(w=>eq(evalword(M,w),I));assert(rels.every(Boolean));
  const q=D.q.map(w=>evalword(seeds,w));
  const d=D.d.map(w=>evalword(q,w));
  assert.equal(elementary(d),81);
  console.log("Co2: 22 binary dimensions,",rels.length,"relators, C3^3 x C2 and C3^4 verified");
}
function th(){
  const D=data.Th;
  assert.equal(D.words.length,39);
  assert.equal(D.std.length,2);
  const {decode,eq,mul,I,pow,evalword,signed,elementary,checkLocal}=algebra(248);
  const lines=read("ThImages.txt").trim().split(/\r?\n/);assert.equal(lines.length,8*248);
  const images=list(8,i=>decode(lines.slice(248*i,248*(i+1)),4)),M=signed(images);
  const rels=D.words.map(w=>eq(evalword(M,w),I));assert(rels.every(Boolean));
  const seeds=D.std.map(w=>evalword(M,w.map(x=>2*(Math.abs(x)-1)+Number(x<0))));
  assert(eq(pow(seeds[0],2),I)&&eq(pow(seeds[1],3),I));checkLocal(seeds,D.local);
  const [c,d]=D.w.map(w=>evalword({a:seeds[0],b:seeds[1]},w));
  const p=D.p.map(w=>evalword({c,d},w));
  assert.equal(elementary([mul(p[5],p[6]),p[7],p[8],p[9]]),81);
  console.log("Th: 248 binary dimensions,",rels.length,"relators, C3^3 x C2 and C3^4 verified");
}
co2();th();
