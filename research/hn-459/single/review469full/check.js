"use strict";
// Compare both complete coefficient tables with the data for the independent replays.
function ck(ok,t){if(!ok)throw Error(t);}
const abs=x=>x<0n?-x:x;
function gcd(x,y){while(y)[x,y]=[y,x%y];return abs(x);}
class Q{
 constructor(a,b=1n){
   a=BigInt(a);b=BigInt(b);ck(b!==0n,"denominator");
   const g=(b<0n?-1n:1n)*gcd(a,b);this.n=a/g;this.d=b/g;
 }
 add(z){z=q(z);return q(this.n*z.d+z.n*this.d,this.d*z.d);}
 sub(z){return this.add(q(z).mul(-1));}
 mul(z){z=q(z);return q(this.n*z.n,this.d*z.d);}
 div(z){z=q(z);return q(this.n*z.d,this.d*z.n);}
 pow(j){j=BigInt(j);return q(this.n**j,this.d**j);}
 lt(z){return this.sub(z).n<0n;}
 eq(z){return this.sub(z).n===0n;}
 toString(){return this.n+"/"+this.d;}
}
function q(x,b){return x instanceof Q?x:new Q(x,b);}

function review(text,a,b) {
  const lines=text.trim().split(/\r?\n/).map(t=>t.trim());
  const pars=lines.filter(t=>/^(\\gamma|\\beta|\\eta|A_[12]|B_[12345])&-?\d+&-?\d+/.test(t)).map(t=>t.match(/&(-?\d+)&(-?\d+)/).slice(1));
  const rows=lines.filter(t=>/^(\d+|unit)(&-?\d+){7}\\\\$/.test(t)).map(t=>t.slice(0,-2).split('&'));
  ck(pars.length===10&&rows.length===198,'table sizes');
  const x=q(233,100),k=q(29,40);
  let c=q(1),s=x,C=q(1),S=x;
  for(let r=1;r<=7;r++){
    C=C.mul(x.pow(2)).div(-2*r*(2*r-1));
    S=S.mul(x.pow(2)).div(-2*r*(2*r+1));
    c=c.add(C);s=s.add(S);
    if(r===6||r===7){
      const f=k.mul(x).sub(1).add(c),d=k.sub(s);
      ck(q(9,10000).lt(f)&&q(-4,10000).lt(d)&&d.lt(q(4,10000)),'tangent');
      console.log('cosine tangent index '+r+' value '+f+' slope '+d);
    }
  }
  for(let delta=0;delta<=1;delta++){
    const input=[a,b][delta].trim().split(/\r?\n/).map(t=>t.trim().split(/\s+/));
    const K=delta?32:16, H=10000000;
    ck(input[0][0]===String(K),'spacing');
    const params=input.slice(1,4).flat();
    ck(params.length===10&&pars.every((t,i)=>t[delta]===params[i]),'parameters');
    for(let i=4;i<input.length;i++){
       const row=rows.shift();
       const expected=i===input.length-1?'unit':String((i-4)%(2*K+1));
       ck(row[0]===expected&&row.slice(1).join(',')===input[i].join(','),'row '+[delta,i]);
    }
    const unit=input.at(-1).map(t=>q(t,H));
    const [gamma,beta,eta,...A]=params.map(t=>q(t,H));
    const weight=[86,86,43,85,43,85,43];
    const h=unit.reduce((w,x,i)=>w.add(x.mul(A[i]).div(weight[i]).mul(i<2?2:1)),q(0));
    const slope=gamma.add(A[0].mul(q(31,5)).add(A[1].mul(16)).div(43));
    const intercept=A.reduce((w,x,i)=>w.sub(x.mul(i<2?2:1)),h.mul(2).add(eta).sub(gamma.mul(2)));
    const D=n=>slope.mul(n).add(intercept);
    ck(slope.eq(delta?q(219495283,430000000):q(275700829,537500000)),'slope');
    ck(intercept.eq(delta?q(-17110886078826413n,3655000000000000n):q(-853602214203n,182750000000n)),'intercept');
    let sm,lg;
    for(let n=3;n<=86;n++){
       const m0=5*n+41-delta;
       const U=q(n*(n-1)).sub(delta?q(4*(37*m0-155*(n-2)),9):q(2*(73*m0-305*(n-2)),9));
       const elem=q(20*m0-55*n).sub(U);
       if(n<=79){if(!sm||elem.lt(sm))sm=elem;continue;}
       const big=elem.add(14*(n-7));
       if(!lg||big.lt(lg))lg=big;
       const bonus=q(4*n*delta,27*86).mul(q(m0).sub(k.mul(q(22*n,7))));
       const margin=beta.mul(n*(n-1)/2).add(D(n).mul(m0)).add(bonus).sub(U);
       ck(q(0).lt(D(n))&&q(0).lt(margin),'strict inequality');
       if(n===80)ck(q(delta?157:162).lt(margin),'endpoint 80');
       if(n===86)ck(q(delta?1:3).lt(margin),'endpoint 86');
       console.log('case '+delta+' n '+n+' excess '+margin);
    }
    ck(sm.eq(delta?q(377,9):q(67))&&lg.eq(delta?q(3674,9):q(1300,3)),'elementary margins');
    console.log('case '+delta+' small '+sm+' large '+lg+' rows '+(input.length-4));
  }
  ck(!rows.length,'all table rows');
  console.log('PASS');
}
if(typeof module!=='undefined'&&require.main===module){
  const p=require('path'),fs=require('fs');
  const read=x=>fs.readFileSync(p.join(__dirname,'../../lower/eighty-six/five/after466',x),'utf8');
  review(read('limit469/distances.tex'),read('line.txt'),read('limit469/biased.txt'));
}
