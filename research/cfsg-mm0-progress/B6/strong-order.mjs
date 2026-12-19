// Deterministic Schreier stabilizer chain. act returns a point or a scalar code.
import assert from 'node:assert/strict';
export function strongOrder(gens,base,{id,mul,inv,eq,act,key=x=>x},maxOrbit=10000,members=[]){
  const fix=(g,x)=>key(act(g,x))===key(x);
  const levels=base.map(b=>({b,gens:[]}));
  const add=g=>{
    assert(!eq(g,id));
    const gi=inv(g);
    assert(eq(mul(g,gi),id)&&eq(mul(gi,g),id));
    for(const level of levels){
      level.gens.push({g,gi});
      if(!fix(g,level.b))return;
    }
    throw Error('base not separating');
  };
  for(const g of gens)if(!eq(g,id))add(g);
  const orbit=({b,gens})=>{
    const list=[{v:b,t:id,ti:id}],table=new Map([[key(b),list[0]]]);
    for(const x of list)for(const {g,gi} of gens){
      const v=act(g,x.v),k=key(v);
      if(table.has(k))continue;
      const y={v,t:mul(g,x.t),ti:mul(x.ti,gi)};
      table.set(k,y);list.push(y);assert(list.length<=maxOrbit);
    }
    return {list,table};
  };
  outer:for(let rounds=0;rounds<128;rounds++){
    // Regenerate every orbit after an insertion. Verify every edge at termination.
    const orbits=levels.map(orbit);
    for(let j=base.length-1;j>=0;j--){
      const {list,table}=orbits[j];
      for(const x of list)for(const {g} of levels[j].gens){
        const y=table.get(key(act(g,x.v)));
        let h=mul(y.ti,mul(g,x.t));
        for(let k=j+1;k<base.length;k++){
          const t=orbits[k].table.get(key(act(h,base[k])));
          if(!t){add(h);continue outer;}
          if(t.ti!==id)h=mul(t.ti,h);
        }
        assert(eq(h,id),'unresolved final stabilizer');
      }
    }
    const sizes=orbits.map(O=>O.list.length),size=sizes.reduce((s,n)=>s*n,1);
    assert(Number.isSafeInteger(size));
    for(const g of members){
      let h=g;
      for(let k=0;k<base.length;k++){
        const t=orbits[k].table.get(key(act(h,base[k])));
        assert(t,'element failed orbit membership');
        h=mul(t.ti,h);
      }
      assert(eq(h,id),'element failed final membership');
    }
    return {sizes,size,rounds};
  }
  throw Error('too many chain extensions');
}
