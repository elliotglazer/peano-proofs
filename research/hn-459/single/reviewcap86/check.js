'use strict';
// Reuse the independent interval engine of the order-85 review.
// Compare the pinned source, change only parameters and the diagonal
// range, and run a separate affine-in-n crossing check.
function check86(engine,logger){
  let code=engine.split('function cross(){')[0];
  const substitutions=[
    ['N===85n?9893n:10000n','9775n'],
    ['N===85n?-346n:-330n','-337n'],
    ['N===85n?[64690n,159215n]:[65000n,160000n]','[64257n,158205n]'],
    ['N===85n?-35140n:-35137n','-35140n'],
    ['N===85n&&c===2n?','c===2n?']
  ];
  for(const [s,t] of substitutions){
    if(code.split(s).length!==2) throw Error('unexpected source');
    code=code.replace(s,t);
  }
  function supplement(){
    const N=86n,t=q(9775,10000),u=[q(64257,10000),q(158205,10000)];
    const beta=q(-1757,500),eta=q(-337,10000);
    let H=q(0);
    for(let i=0;i<6;i++)H=H.add(q((i<2?2n:1n)*unit[i]*W[i],Y*Z));
    ck(H.eq(q(20643,1328000)),'H(1,0)');
    let slope=G,intercept=eta.add(H.mul(2)).sub(G.mul(2));
    for(let i=0;i<6;i++){
      let w=q(W[i],Z);
      if(i<2)slope=slope.add(w.mul(2).mul(u[i]));
      const h=i<2?2n*N:i%2?N/2n:N-1n;
      intercept=intercept.sub(t.mul(w).mul(h));
    }
    console.log('slope '+slope+' intercept '+intercept);
    let elementary=null,diameter=null;
    for(let n=3;n<=86;n++){
      const m=5*n+43;
      const cap=j=>q(n*(n-1)).sub(q(2*(73*j-305*(n-2)),9));
      const journal=j=>q(n*(n-1)).sub(q(4*(37*j-155*(n-2)),9));
      ck(journal(m).lt(cap(m)),'conference comparison');
      let g=q(20*m-55*n).sub(cap(m));
      if(n<=80){if(!elementary||g.lt(elementary))elementary=g;continue;}
      g=g.add(14*(n-7));
      if(!diameter||g.lt(diameter))diameter=g;
      const coeff=slope.mul(n).add(intercept);
      const lower=j=>coeff.mul(j).add(beta.mul(n*(n-1)/2));
      ck(q(0).lt(coeff)&&cap(m).lt(lower(m)),'strict margin');
      console.log('n '+n+' m '+m+' D '+coeff+' lower '+lower(m)+' excess '+lower(m).sub(cap(m)));
      if(n===86){
        ck(lower(m-1).lt(journal(m-1)),'threshold control');
        console.log('negative control at 472, journal excess '+lower(m-1).sub(journal(m-1)));
      }
    }
    ck(q(0).lt(elementary)&&q(0).lt(diameter),'small and large diameter cases');
    console.log('minimum degree-sum excess '+elementary+' minimum large diameter excess '+diameter);
    triples();
    const counts=[pair(N,0n),pair(N,1n),pair(N,2n),pair(N,0n,true)];
    ck(counts.join(',')==='335,5993,9466,683','pair counts');
    console.log('PASS');
  }
  new Function('console',code+'\n('+supplement.toString()+')();')(logger);
}
if(typeof module!=='undefined'&&require.main===module){
  const data=require('fs').readFileSync(require('path').join(__dirname,'../review46/replay.js'));
  if(require('crypto').createHash('sha256').update(data).digest('hex')!=='12a4d5ea44af8eec01582b9750da034fe894ead7a860ea54cafc4008940114ce')
    throw Error('unrecognized independent engine');
  check86(data.toString('utf8'),console);
}
