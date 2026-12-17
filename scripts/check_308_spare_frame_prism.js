// Exact rational frame matrix tests, not a spectrum or ACA0 verification.
console.log((()=>{
const z=(m,n)=>Array.from({length:m},()=>Array(n).fill(0n));
const eye=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>BigInt(i===j)));
const T=A=>A[0].map((_,j)=>A.map(row=>row[j]));
const mul=(A,B)=>A.map(row=>T(B).map(col=>row.reduce((x,y,j)=>x+y*col[j],0n)));
const scl=(A,c)=>A.map(row=>row.map(x=>c*x));
let checks=0;
function eq(A,B){if(A.length!==B.length||A.some((r,i)=>r.length!==B[i].length||r.some((x,j)=>x!==B[i][j])))throw Error("exact rational identity failed");checks++}
function frame(n,r,shift,rev,sign){
 const A=z(n,r);for(let j=0;j<r;j++)A[(shift+(rev?r-1-j:j))%n][j]=j%2&&sign?-5n:5n;
 return A;
}
function R(A,a,b){
 const n=A.length,r=A[0].length,D=a*a+b*b,c=b*b-a*a,s=2n*a*b,M=25n*D;
 const out=scl(eye(n+r),M),P=mul(A,T(A));
 for(let i=0;i<n;i++)for(let j=0;j<n;j++)out[i][j]+=(c-D)*P[i][j];
 for(let i=0;i<n;i++)for(let j=0;j<r;j++){out[i][n+j]=-5n*s*A[i][j];out[n+j][i]=5n*s*A[i][j];}
 for(let j=0;j<r;j++)out[n+j][n+j]=25n*c;
 return [out,M];
}
function pin(A){
 const out=z(A.length+A[0].length,A[0].length);A.forEach((row,i)=>{out[i]=row.slice()});return out;
}
function spare(n,r){
 const v=z(n+r,r);for(let j=0;j<r;j++)v[n+j][j]=5n;return v;
}
let triples=0;
for(let n=2;n<=7;n++)for(let r=1;r<=n;r++)for(let s=0;s<n;s++){
 const A=frame(n,r,s,false,false),B=frame(n,r,s+1,true,true),C=frame(n,r,s+2,false,true);
 if(n>r){const k=(s+r)%n;A[s][0]=3n;A[k][0]=4n;}
 for(const [a,b] of [[0n,1n],[1n,3n],[1n,2n],[3n,4n],[1n,1n]]){
  const [X,d]=R(A,a,b),[Y]=R(B,a,b),[Z]=R(C,a,b);
  eq(mul(T(X),X),scl(eye(n+r),d*d));
  eq(mul(T(Y),Y),scl(eye(n+r),d*d));
  const F=mul(T(Y),X),G=mul(T(Z),Y),H=mul(T(Z),X);
  eq(mul(G,F),scl(H,d*d));
  eq(mul(T(F),F),scl(eye(n+r),d**4n));
  if(a===0n){eq(F,scl(eye(n+r),d*d));}
  if(a===b){eq(mul(X,pin(A)),scl(spare(n,r),d));eq(mul(F,pin(A)),scl(pin(B),d*d));}
  const U=eye(n),V=eye(r);U.reverse();V.reverse();
  const block=z(n+r,n+r);U.forEach((row,i)=>row.forEach((v,j)=>block[i][j]=v));
  V.forEach((row,i)=>row.forEach((v,j)=>block[n+i][n+j]=v));
  const [XX]=R(mul(mul(U,A),T(V)),a,b);
  eq(XX,mul(mul(block,X),T(block)));
  triples++;
 }
}
return {frameTriplesAndTimes:triples,exactChecks:checks};
})());
