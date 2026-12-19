// Positive tests of generation by a pair. All appended words used for the
// subgroup generators are loops at the initial label only. Never use them
// at every label as one would for a test of normal generation.
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {checkedTuple} from "./tuple.mjs";
const read=file=>JSON.parse(readFileSync(new URL(file,import.meta.url),"utf8"));
const {rows}=read("presentations.json");

function alphabet(rules) {
  return [...new Set(rules.join("").toLowerCase())].sort();
}

function generates(rules,pair,limit=256){
  const chars=alphabet(rules),code={},inv=[];
  let k=0;
  for(const x of chars){
    code[x]=k++;
    code[x.toUpperCase()]=rules.includes(x+x)?k-1:k++;
    inv[code[x]]=code[x.toUpperCase()];
    inv[code[x.toUpperCase()]]=code[x];
  }
  assert(k>0&&k<=24&&pair.length===2);
  function signed(w){
    assert(w.length>0);
    return [...w].map(x=>{assert(Object.hasOwn(code,x));return code[x];});
  }
  const words=Array.from({length:k},()=>[]),seen=new Set();
  // Omitting a relator only weakens the test.
  for(const r of rules)if(r.length<=200){
    const s=signed(r);
    if(s.length===2&&s[0]===inv[s[1]])continue;
    for(const v of [s,s.map(x=>inv[x]).reverse()])for(let i=0;i<v.length;i++){
      const w=v.slice(i).concat(v.slice(0,i)),key=w.join(",");
      if(!seen.has(key)){words[w[0]].push(w);seen.add(key);}
    }
  }
  for(const ws of words)ws.sort((a,b)=>a.length-b.length);
  const edges=new Int32Array(limit*k),parent=new Int32Array(limit),todo=[],merges=[];
  let cnt=0,scans=0;
  function root(x){
    assert(x>=0&&x<cnt);
    while(parent[x]!==x)x=parent[x]=parent[parent[x]];
    return x;
  }
  const exhausted=Symbol("bound");
  function fresh(){
    if(cnt===limit)throw exhausted;
    const x=cnt++;
    parent[x]=x;edges.fill(-1,x*k,(x+1)*k);return x;
  }
  function add(x,l,y){
    const z=x*k+l;
    if(edges[z]<0){edges[z]=y;todo.push(z);}
    else if(root(edges[z])!==y)merges.push(edges[z],y);
  }
  function link(x,l,y){
    x=root(x);y=root(y);
    add(x,l,y);add(y,inv[l],x);
  }
  function merge(){
    while(merges.length){
      let a=root(merges.pop()),b=root(merges.pop());
      if(a===b)continue;
      if(a>b)[a,b]=[b,a];
      parent[b]=a;
      for(let j=0;j<k;j++)if(edges[b*k+j]>=0)link(a,j,edges[b*k+j]);
      for(let j=0;j<k;j++)if(edges[a*k+j]>=0)todo.push(a*k+j);
    }
  }
  function scan(x,w){
    if(++scans>1000000)throw exhausted;
    let i=0,j=w.length-1,a=x,b=x;
    while(i<=j&&edges[a*k+w[i]]>=0)a=root(edges[a*k+w[i++]]);
    while(i<=j&&edges[b*k+inv[w[j]]]>=0)b=root(edges[b*k+inv[w[j--]]]);
    if(i===j)link(a,w[i],b);
    else if(i>j&&a!==b)merges.push(a,b);
  }
  fresh();
  try{
    for(const w of pair.map(signed)){
      let x=0;
      for(let j=0;j<w.length;j++){
        const l=w[j],y=j===w.length-1?0:edges[x*k+l]<0?fresh():root(edges[x*k+l]);
        link(x,l,y);merge();x=root(y);
      }
    }
    let ptr=0;
    for(;;){
      while(todo.length){
        const e=todo.pop(),l=e%k,x=root((e-l)/k);
        for(const w of words[l])scan(x,w);
        merge();
      }
      while(ptr<cnt*k&&(edges[ptr]>=0||root(Math.floor(ptr/k))!==Math.floor(ptr/k)))ptr++;
      if(ptr===cnt*k)break;
      link(Math.floor(ptr/k),ptr%k,fresh());
    }
    return edges.slice(0,k).every(x=>x>=0&&root(x)===0)?{labels:cnt,scans}:null;
  }catch(err){if(err!==exhausted)throw err;return null;}
}

const pairs={
  Ru:["a","bc"], Co3:["abcf","deg"], Co1:["abde","cfgh"], Suz:["a","bcdefg"],
  ONan:["acdf","beg"], HN:["a","bcde"], Th:["acd","befgh"], Ly:["db","Cfa"],
  Fi23:["abe","cdfghij"], Fi24Prime:["acefghik","bdj"],
  B:["aef","bcdghijk"], M:["aef","bcdghijkl"]
};
const covered=new Set();
let labels=0,scans=0;
for(const [n,rules] of Object.entries(rows)){
  if(alphabet(rules).join("")==="ab"){covered.add(n);continue;}
  if(n==="J4")continue;
  const proof=generates(rules,pairs[n]);
  assert(proof,n);
  labels+=proof.labels;scans+=proof.scans;
  console.log(n,pairs[n].join(" "),proof);
  covered.add(n);
}

{
  const {eq,word,mul,pow,id,product}=checkedTuple("J4",read("eights.json").J4,rows);
  const x=word("ab"),y=word("ababaBaBababab"),c=word("c");
  assert(eq(pow(y,21),id)&&eq(mul(y,c),mul(c,y))&&eq(pow(c,2),id));
  const u=mul(y,c);
  assert(eq(pow(u,21),c)&&eq(mul(u,c),y));
  const X=pow(x,22),Y=pow(y,20);
  assert(eq(mul(x,X),id)&&eq(mul(y,Y),id));
  const b=product(Y,X,X,y,X,X,Y,X,X,y,x,Y);
  assert(eq(word("b"),b)&&eq(word("a"),mul(b,X)));
  console.log("J4 ab ababaBaBabababc verified in the 112-dimensional image");
  covered.add("J4");
}

// In S3 a single transposition normally generates but does not generate.
// A wrong test using global rather than initial-label loops would pass here.
const s3=["aa","bb","ababab"];
assert.equal(generates(s3,["a","aa"]),null);
assert.equal(generates(s3,["ab","ba"]),null);
assert(generates(s3,["a","ab"]));
assert.equal(generates(rows.M,["a","a"],32),null);
assert.equal(covered.size,26);assert.equal(Object.keys(rows).length,26);
console.log("All 26 presentation rows two-generated", {labels,scans});
