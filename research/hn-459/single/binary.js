"use strict";
// F64 = F2[t]/(t^6+t+1). Integer bit i is the coefficient of t^i.
function multiply(a,b) {
 let c=0;
 for(let j=0;j<6;j++) {
    if(b&(1<<j))c^=a;
    a<<=1;
    if(a&64)a^=67;
 }
 return c;
}
const inverse=[0],hist=new Map();
for(let a=1;a<=63;a++){
 let b=1;
 while(b<=63&&multiply(a,b)!==1)b++;
 if(b>63)throw Error("field");
 inverse[a]=b;
}
for(let c=1;c<=63;c++) {
 let s=0;
 for(let u=1;u<=63;u++)s+=((u^multiply(c,inverse[u]))&1)?-1:1;
 if(4*Math.abs(s)>=63)throw Error("spectral test");
 hist.set(s,(hist.get(s)||0)+1);
}
console.log("sum multiplicity");
for(const [s,n] of Array.from(hist).sort(([x],[y])=>x-y))console.log(s+" "+n);
