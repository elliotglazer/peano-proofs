// Finite symbol checks at the two exceptional levels. All row reduction is over Q.
// Number arithmetic indexes small cosets, Euclidean paths, and residue tables only.
function checkSymbols() {
  const must = (s,m="check failed")=>{if(!s)throw Error(m)}
  const range = n=>Array.from({length:n},(_,i)=>i)
  const mod=(x,n)=>(x%n+n)%n
  const gcd=(x,y)=>y?gcd(y,x%y):x
  const egcd=(a,b)=>{if(!b)return [1,0];let [x,y]=egcd(b,a%b);return [y,x-y*Math.floor(a/b)]}
  const abs=x=>x<0n?-x:x
  function bump(r,j,t){let b=(r.get(j)||0n)+t;if(b)r.set(j,b);else r.delete(j)}
  function primitive(r){
    let d=0n
    for(let x of r.values()){d=gcd(d,abs(x));if(d===1n)return}
    if(d)for(let [j,x] of r)r.set(j,x/d)
  }
  function basis(n) {
    let piv=new Map()
    function row(r){
      while(r.size){
        let j=Math.min(...r.keys())
        if(!piv.has(j)){primitive(r); piv.set(j,r); return}
        let p=piv.get(j),x=p.get(j),y=r.get(j),d=gcd(x,y); x/=d; y/=d
        if(x!==1n)for(let [k,t] of r)r.set(k,t*x)
        for(let [k,t] of p)bump(r,k,-y*t)
        primitive(r)
      }
    }
    function kernel(){
      return range(n).filter(i=>!piv.has(i)).map(i=>{
        let v=Array(n).fill(0n);v[i]=1n
        for(let j=n-1;j>=0;j--)if(piv.has(j)){
          let s=0n;for(let [k,t] of piv.get(j))s+=v[k]*t
          let d=piv.get(j).get(j),f=d/gcd(d,s)
          if(f!==1n)v=v.map(z=>z*f)
          v[j]=-s*f/d
        }
        return v
      })
    }
    return {row,kernel,dim:()=>n-piv.size}
  }
  function level(L){
    let rows=[],index=new Int32Array(L*L).fill(-1),units=range(L).filter(a=>gcd(a,L)===1)
    for(let c=0;c<L;c++)for(let d=0;d<L;d++){
      if(index[c*L+d]>=0||gcd(gcd(c,d),L)!==1)continue
      for(let t of units)index[(t*c%L)*L+t*d%L]=rows.length
      let e=d;while(gcd(c,e)!==1)e+=L
      let [x,y]=egcd(c,e)
      must(y*e+x*c===1)
      rows.push([y,-x,c,e])
    }
    let n=rows.length,space=basis(n)
    function pos(c,d){let j=index[mod(c,L)*L+mod(d,L)];must(j>=0);return j}
    function edge(r,a,c,t){
      let u=0,v=1,e=-1
      while(c){
        let m=Math.floor(a/c)
        ;[a,c]=[c,a-m*c];[u,v]=[v+m*u,u]
        must(Number.isSafeInteger(u)&&Number.isSafeInteger(a))
        bump(r,pos(u,e*v),t)
        e=-e
      }
    }
    function action(p,j){
      let [a,b,c,d]=rows[j],r=new Map()
      for(let i=0;i<p;i++){edge(r,a+i*c,p*c,1n);edge(r,b+i*d,p*d,-1n)}
      if(L%p){edge(r,p*a,c,1n);edge(r,p*b,d,-1n)}
      return r
    }
    function dot(r,v){let z=0n;for(let [k,t] of r)z+=t*v[k];return z}
    let tests=L===50?[[7,2]]:[[5,-3],[7,-3]]
    let eqs=[]
    function add(r){eqs.push(new Map(r));space.row(r)}
    for(let [,,c,d] of rows)for(let cols of [
      [pos(c,d),pos(d,-c)], [pos(c,d),pos(d,-c-d),pos(-c-d,c)] ]){
        let r=new Map();for(let j of cols)bump(r,j,1n)
        add(r)
      }
    function dimension(){
      let V=space.kernel()
      for(let v of V)for(let r of eqs)must(dot(r,v)===0n)
      must(V.length===space.dim())
      return V.length
    }
    let dims=[n,dimension()]
    for(let [p,x] of tests){
      for(let j=0;j<n;j++){let r=action(p,j);bump(r,j,-BigInt(x));add(r)}
      dims.push(dimension())
    }
    must(dims.join() === (L===50?"90,15,2":"546,91,6,2"),"dim "+dims)
    let V=space.kernel(),i=V[0].findIndex(x=>x!==0n)
    function lambda(p){
      let a=dot(action(p,i),V[0]),b=V[0][i]
      must(a%b===0n)
      let x=a/b
      must(abs(x)<100000n)
      return Number(x)
    }
    let primes=L===50?[7,11,13,17,19,23,29,31,37,43]:[5,7,11,17,19,31,43,61]
    let values=primes.map(lambda)
    must(values.join()===(L===50?"2,-3,-4,-3,5,6,0,2,2,-4":"-3,-3,0,-3,-6,0,1,-8"))
    let small=[2,3,L===50?5:13].map(lambda)
    must(small.join()===(L===50?"-1,1,0":"1,-1,0"))
    for(let p of [...primes,2,3,L===50?5:13]){
      let x=BigInt(lambda(p))
      for(let j=0;j<n;j++){
        let r=action(p,j)
        for(let v of V)must(dot(r,v)===x*v[j],"scalar "+[L,p,j])
      }
    }
    let curves=L===50?[[-75,-2950,3],[-435,-4210,-15],[3165,31070,-15],[-18075,-935350,3]]:
                       [[429,10478,-3],[-46371,-3907618,-3]]
    for(let [a,b,d] of curves)for(let p of primes){
      let sq=new Set(range(p).map(x=>x*x%p)),t=0
      for(let x=0;x<p;x++){
        let y=mod(x*x*x+a*d*d*x+b*d*d*d,p)
        if(y)t+=sq.has(y)?-1:1
      }
      must(t===lambda(p))
    }
    let checks=0,sqsum=0
    if(L===50)for(let p of [3,7,11,13,17,19,23,29]){
      let x=lambda(p);must((x-1-p)%3===0);checks++;sqsum+=x*x
    }
    else for(let p=5;p<=2184;p++){
      if(p===13||(p%3===1&&(p%13)**6%13===1))continue
      let prime=true;for(let j=2;j*j<=p;j++)if(p%j===0)prime=false
      if(prime){let x=lambda(p);must(x%3===0);checks++;sqsum+=x*x}
    }
    must(L===50||checks===246&&sqsum===237843)
    return {L,dims,values,small,checks,sqsum}
  }
  return [level(50),level(338)]
}
if (typeof console !== "undefined") console.log(JSON.stringify(checkSymbols()))
