// Arithmetic checks for ML 56.3 and 56.4 using residue pairs a+b*zeta.
function checkResidues(){
  const must=(s,m)=>{if(!s)throw Error(m||"check failed")}
  const mod=(x,p)=>(x%p+p)%p
  function res(p){
    function pow(a,k){
      let x=1
      for(let j=0;j<k;j++)x=mod(x*a,p)
      return x
    }
    function least(f){for(let i=1;i<p;i++)if(f(i))return i;throw Error("no root at "+p)}
    function log(a){
      if(p%3===1){
        let w=least(i=>(i*i+i+1)%p===0), x=pow(a,(p-1)/3)
        must(x!==0)
        return x===1?0:x===w?1:2
      }
      let x=unit
      for(let j=0;j<(p*p-1)/3;j++)x=mul(x,a)
      must([unit,z,z2].some(u=>u[0]===x[0]&&u[1]===x[1]))
      return x[0]===1?0:x[0]===0?1:2
    }
    const add=([a,b],[c,d])=>[mod(a+c,p),mod(b+d,p)]
    const mul=([a,b],[c,d])=>[mod(a*c-b*d,p),mod(a*d+b*c-b*d,p)]
    const unit=[1,0],z=[0,1],z2=mul(z,z)
    function row(d,cs){
      let s=least(i=>(3*i*i+d)%p===0),w=[s,2*s]
      return cs.map(c=>log(mul(add([c,0],w),[(p+1)/2,0])))
    }
    function alt(u,j){
      let a=least(i=>(3*i-1)%(p-1)===0),r=pow(u,a)
      function alpha(w) {
        let x=mul(w,[r,0])
        return j===0?add(unit,x):j===1?add(unit,mul(x,x)):add([2,0],mul([-1,0],x))
      }
      let x=alpha(z),y=alpha(z2)
      return 2*log(mul(x,mul(y,y)))%3
    }
    return {log,row,alt}
  }
  function rank(M){
    let a=M.map(row=>row.slice()),r=0
    for(let j=0;j<a[0].length;j++){
      let i=a.findIndex((v,k)=>k>=r&&v[j]!==0)
      if(i<0)continue
      ;[a[r],a[i]]=[a[i],a[r]]
      let v=a[r]
      for(let k=r+1;k<a.length;k++)a[k]=a[k].map((x,h)=>mod(v[j]*x-a[k][j]*v[h],3))
      r++
    }
    return r
  }
  let blocks=[
    [7,19,31].map(p=>[2,3,13].map(res(p).log)),
    [res(17).row(-39,[5])],
    [5,11].map(p=>res(p).row(13,[3,1])),
    [7,13,19,31,37,43].map(p=>{
      let [a,b,c]=[2,3,5].map(res(p).log)
      return [a*a,b*b,c*c,a*b,a*c,b*c].map(x=>x%3)
    }),
    [11,17,23,29].map(p=>[(p*p-1)/3%3,...[2,2,3].map(res(p).alt)])
  ]
  let rows=blocks.map(b=>b.map(v=>v.join("")).join(","))
  let expected=["210,112,021","1","22,01","111212,110100,111111,011002,111221,011001","1202,0122,2111,1211"]
  must(rows.every((v,j)=>v===expected[j]),rows.join("|"))
  let ranks=blocks.map(rank)
  must(ranks.join()==="3,1,2,6,4")
  const curves=[[-75,-2950,3,75,540,1],[-435,-4210,-15,75,2700,1],[3165,31070,-15,-225,9600,-3],[-18075,-935350,3,-225,120,-3]]
  for(let [a,b,d,x,y,z] of curves){
    let A=a*d*d, B=b*d*d*d
    must(x**3+A*x+B===z*y*y)
    must(3*x**4+6*A*x*x+12*B*x-A*A===0)
  }
  let classes=[]
  for(let [a,b,u,v,w] of [[429,10478,26,-39,1573],[-46371,-3907618,286,21853,-32799]]){
    must(v+w-u*u===2*a && u*(w-v)===4*b && 3*v*w===-a*a)
    let ds=[u*u-4*v,u*u-4*w].map(d=>{
      let c=d>0?13:-39
      must(Number.isInteger(Math.sqrt(d/c)))
      return c
    })
    must(ds[0]*ds[1]===-507); classes.push(ds)
  }
  return {rows,ranks,classes}
}
if(typeof console!=="undefined")console.log(JSON.stringify(checkResidues()))
