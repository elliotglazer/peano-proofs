// A finite positive test for a trivial image. Every identification is an
// equality forced by the supplied relations, independent of any termination theorem.
import assert from "node:assert/strict";
const code=c=>2*(c.toLowerCase().charCodeAt(0)-97)+Number(c===c.toUpperCase());
export function collapse(words,limit=20000,scans=1000000,consequences=null) {
  const signed=words.map(w=>[...w].map(code)).sort((a,b)=>a.length-b.length);
  const k=2+2*Math.floor(Math.max(...signed.flat())/2);
  assert(k>0&&k<=24);
  const parent=[],edges=[];
  let merges=0,steps=0;
  function newLabel(){
    const i=parent.length;
    parent.push(i);edges.push(new Int32Array(k).fill(-1));
    return i;
  }
  newLabel();
  function root(i){
    if(i<0)return i;
    while(i!==parent[i]){parent[i]=parent[parent[i]];i=parent[i];}
    return i;
  }
  function join(u,v){
    const conflicts=[[u,v]];
    while(conflicts.length){
      const [x,y]=conflicts.pop();
      let a=root(x),b=root(y);
      if(a===b)continue;
      if(b<a)[a,b]=[b,a];
      parent[b]=a;merges++;
      for(let i=0;i<k;i++){
        const s=edges[b][i],t=edges[a][i];
        if(s!==-1){
          if(t===-1)edges[a][i]=s;
          else conflicts.push([s,t]);
        }
      }
    }
  }
  function advance(a,c){
    const s=edges[a][c];
    if(s>=0)return root(s);
    const t=newLabel();edges[a][c]=t;edges[t][c^1]=a;return t;
  }
  for(let pos=0;pos<parent.length&&parent.length<=limit;pos++)if(root(pos)===pos) {
    for(const w of signed){
      if(++steps>scans||parent.length>limit)return null;
      let a=pos,b=pos,i=0,j=w.length-1;
      while(i<=j&&edges[a][w[i]]!==-1)a=root(edges[a][w[i++]]);
      while(i<=j&&edges[b][w[j]^1]!==-1)b=root(edges[b][w[j--]^1]);
      while(i<j)a=advance(a,w[i++]);
      if(i<=j){
        if(edges[a][w[i]]>=0)join(edges[a][w[i]],b);
        else if(edges[b][w[i]^1]>=0)join(edges[b][w[i]^1],a);
        else {edges[a][w[i]]=b;edges[b][w[i]^1]=a;}
      }else join(a,b);
      if(!consequences&&edges[0].every(v=>root(v)===0))return {labels:parent.length,merges,steps};
      if(root(pos)!==pos)break;
    }
    if(root(pos)===pos)for(let c=0;c<k;c++)advance(pos,c);
  }
  if(consequences&&consequences.length&&parent.length<=limit){
    for(const w of consequences){
      let a=0;
      for(const c of w){
        const k=code(c);
        if(k<0||k>=edges[a].length)return null;
        a=root(edges[a][k]);if(a<0)return null;
      }
      if(a!==0)return null;
    }
    return {labels:parent.length,merges,steps};
  }
  return null;
}
