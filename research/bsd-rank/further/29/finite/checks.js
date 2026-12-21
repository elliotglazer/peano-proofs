// Exact finite checks for the row relation, the signed list and the six fixed equations.
function checkRows() {
  const must = s => { if (!s) throw Error("check failed") }
  const seq = n => Array.from({length:n}, (_,i)=>i)
  const matrix = (n,f) => seq(n).map(j=>seq(n).map(k=>f(j,k)))
  const id = n => matrix(n,(i,j)=>i===j?1n:0n)
  const transpose = a=>matrix(a.length,(i,j)=>a[j][i])
  const zero = n=>matrix(n,()=>0n)
  const add = (a,b)=>matrix(a.length,(i,j)=>a[i][j]+b[i][j])
  const scale = (a,x)=>a.map(row=>row.map(y=>y*x))
  const mult = (a,b)=>matrix(a.length,(i,j)=>a[i].reduce((s,x,k)=>s+x*b[k][j],0n))
  const same = (a,b)=>a.every((row,i)=>row.every((x,j)=>x===b[i][j]))
  const commute = (a,b)=>same(mult(a,b),mult(b,a))
  function* choose(list,n) {
    if(n===0){yield []; return}
    for(let i=0;i<=list.length-n;i++)
      for(let x of choose(list.slice(i+1),n-1)) yield [list[i],...x]
  }
  const perms = n=>{
    if(!n)return [[[],1n]]
    let p=[]
    for(let [t,sgn] of perms(n-1)) for(let i=0;i<n;i++)
      p.push([[...t.slice(0,i),n-1,...t.slice(i)],(n-1-i)%2?-sgn:sgn])
    return p
  }
  let checks=0, nonsingular=0, gram=0, empty=0
  function test(a) {
    let n=a[0].length, I=id(n), Z=zero(n), pr=perms(n)
    must(a.every(x=>a.every(y=>commute(x,y))))
    const det=C=>pr.reduce((s,[p,t])=>s+p.reduce((x,j,i)=>x*C[i][j],t),0n)
    function relation(C,L) {
      let D=matrix(n,(i,j)=>a.reduce((s,x,k)=>add(s,scale(x,-L[k][i][j])),scale(I,C[i][j])))
      let res=pr.reduce((s,[p,t])=>add(s,scale(p.reduce((x,j,i)=>mult(x,D[i][j]),I),t)),Z)
      must(same(res,Z)); checks++
    }
    let sums=0n
    for(let rows of choose(seq(n*a.length),n)){
      let C=rows.map(x=>a[Math.floor(x/n)][x%n])
      let d=det(C)
      sums+=d*d
      if (d) nonsingular++
      if (n===0) empty++
      relation(C,a.map((_,i)=>matrix(n,(j,k)=>rows[j]===n*i+k?1n:0n)))
    }
    let G=a.reduce((s,x)=>add(s,mult(transpose(x),x)),Z)
    must(det(G)===sums)
    relation(G,a.map(transpose)); gram++
  }
  test([[]])
  let two=seq(81).map(x=>matrix(2,(i,j)=>BigInt(Math.floor(x/3**(2*i+j))%3-1)))
  let pairs=0
  for(let a of two)for(let b of two)if(commute(a,b)){pairs++;test([a,b])}
  for(let n=1;n<=4;n++){
    let A=matrix(n,(i,j)=>BigInt(i===j?2:(j===i+1?3:0)))
    test([A,mult(A,A),add(A,id(n))])
    if(n>=3)test([matrix(n,(i,j)=>(!i&&j===1)?1n:0n),
                  matrix(n,(i,j)=>(!i&&j===2)?1n:0n),id(n)])
  }
  // Count character agreements on each qualifying double coset in GL_2(F_3).
  const mm=(a,b)=>matrix(2,(i,j)=>(a[i][0]*b[0][j]+a[i][1]*b[1][j])%3)
  const key=A=>A.flat().join("")
  const G=two.map(A=>A.map(row=>row.map(x=>Number(x+1n))))
    .filter(A=>(A[0][0]*A[1][1]-A[0][1]*A[1][0])%3)
  const unit=[[1,0],[0,1]], z=[[1,2],[1,1]]
  let torus=new Map(), t=unit
  for(let i=0;i<8;i++){torus.set(key(t),i);t=mm(t,z)}
  must(G.length===48 && torus.size===8 && key(t)===key(unit))
  const B=G.filter(x=>x[1][0]===0), T=G.filter(x=>torus.has(key(x)))
  let tables=[]
  for(let e of [1,3,5,7]){
    let groups=[T,B], ch=[x=>torus.get(key(x))*e%8,x=>x[0][0]===1?0:4]
    let count=matrix(2,(i,j)=>{
      let seen=new Set(), n=0
      for(let x of G)if(!seen.has(key(x))){
        let good=true
        for(let h of groups[i])for(let k of groups[j]){
          let hx=mm(h,x)
          seen.add(key(mm(hx,k)))
          if(key(hx)===key(mm(x,k)) && ch[i](h)!==ch[j](k))good=false
        }
        if(good)n++
      }
      return n
    })
    must(same(count,[[2,1],[1,1]]));tables.push(count)
  }
  const vals=[[-75,-2950,3],[-435,-4210,-15],[3165,31070,-15],
              [-18075,-935350,3],[429,10478,-3],[-46371,-3907618,-3]]
  const abs=n=>n<0n?-n:n,gcd=(a,b)=>b?gcd(b,a%b):a
  function v(n,p){must(n!==0n);let k=0;while(n%p===0n){n/=p;k++}return k}
  let curves=[]
  for(let [x,y,z] of vals) {
    let A=BigInt(x)*BigInt(z)**2n,B0=BigInt(y)*BigInt(z)**3n
    let C=4n*A**3n+27n*B0**2n,D=-16n*C,R=6912n*A**3n
    let g=gcd(abs(R),abs(C))*(C<0n?-1n:1n)
    let p=[2n,3n,5n,13n],orders=p.map(l=>v(D,l))
    must(p.reduce((n,l,i)=>n*l**BigInt(orders[i]),1n)===abs(D))
    let k=curves.length<4?v(R,5n)-v(C,5n):v(R-1728n*C,13n)-v(C,13n)
    must(curves.length<4?k%3!==0:k%2!==0)
    curves.push([String(R/g)+"/"+String(C/g),orders,k])
  }
  return {pairs,checks,nonsingular,gram,empty,tables,curves}
}
if (typeof console !== "undefined") console.log(JSON.stringify(checkRows()))
