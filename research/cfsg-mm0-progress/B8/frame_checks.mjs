// Incidence, generation and the 44 shorter relators. No dependencies outside this folder.
import assert from "node:assert/strict";
import {A,G,I,Q,X,W,S,lookup,ev,mul,prod,inv,pow,key,spell,same,conj,
        orbitConj,basis,reduced,expected,allWords} from './co1_checks.mjs';

const F=739298, c=G[2], L=G.filter((v,i)=>i!==2);
const u=spell("efhgfedfahefdcbagfgbcdfe");
const act=(g,x)=>conj(x,inv(g));
const rank=x=>basis(x.map((v,i)=>v^I[i]));
const incident=(x,f)=>f!==0&&!X.has(f)&&reduced(rank(x),f)===0;
const x=act(u,A);
assert(!X.has(F));
assert(incident(x,F));
assert(same(act(c,x),x));
assert(L.every(g=>ev(lookup(g),F)===F));

// The large orbit uses about 50 MB. Its length plus the orbit of x
// determines the incidence counts without listing all the point matrices.
function fullOrbit(){
    const size=8292375;
    const queue=new Uint32Array(size),seen=new Uint8Array(1<<24);
    const gs=G.map(lookup);
    queue[0]=F;seen[F]=1;
    let n=1;
    for(let i=0;i<n;i++)for(let j=0;j<8;j++){
        const y=ev(gs[j],queue[i]);
        if(!seen[y]){
            assert(n<size);
            seen[y]=1;queue[n++]=y;
        }
    }
    assert.equal(n,size);
    return n;
}
const f0=ev(lookup(inv(u)),F);
const fiber=new Set([f0]);
for(let y of fiber)for(let g of S)fiber.add(ev(lookup(g),y));
assert.equal(fiber.size,135);
for(let y of fiber)assert(!X.has(y)&&y&&reduced(W,y)===0);
const nFrames=BigInt(fullOrbit());
assert.equal(expected,nFrames*2048n*244823040n);
assert.equal(expected*135n,nFrames*89181388800n*759n);
const pts=orbitConj(x,L);
assert.equal(pts.length,759);
assert(pts.every(g=>incident(g,F)));
assert(pts.every(g=>same(mul(g,x),mul(x,g))));
const ptkeys=new Set(pts.map(key));
const J=[I],idx=new Set([key(I)]);
for(let g of pts)if(!idx.has(key(g))){
    for(let h of J.slice()){
        const v=mul(g,h);
        assert(!idx.has(key(v)));
        idx.add(key(v));J.push(v);
    }
}
assert.equal(J.length,2048);
for(let g of J.slice(1))assert.equal(rank(g).length,ptkeys.has(key(g))?8:12);
const common=Array.from(fiber,y=>ev(lookup(u),y)).filter(y=>pts.every(g=>incident(g,y)));
assert.deepEqual(common,[F]);

// Recover the local hypotheses used in Golay and Split.
const Qx=Q.map(t=>act(u,t));
const Ax=Qx.filter(t=>idx.has(key(t)));
assert.equal(Ax.length,32);
assert.equal(Ax.filter(t=>ptkeys.has(key(t))).length,31);
const bySize={};
for(let g of pts){
    const gt=lookup(g);
    let n=0;
    for(let t of Qx){
        const tt=lookup(t);
        if(g.every((y,i)=>ev(tt,y)===ev(gt,t[i])))n++;
    }
    const k=n+"_"+ptkeys.has(key(mul(g,x)));
    bySize[k]=(bySize[k]??0)+1;
}
assert.deepEqual(bySize,{'512_false':1,'256_true':30,'128_true':280,'32_false':448});
console.log('Point and frame orbits, 759 commuting points and four core centralizer sizes verified.');

// Every short word stays at the base frame except for appearances of c.
// Prefix products act on the left. Crossing c uses the transported point x.
function crossings(w){
    let h=I;
    const T=[];
    for(let a of w){
        if(a==='c'){
            const p=act(h,x);
            assert(incident(p,ev(lookup(h),F)));
            assert(incident(p,ev(lookup(mul(h,c)),F)));
            T.push(p);
        }
        h=mul(h,spell(a));
    }
    assert(same(h,I));
    return T;
}
function face(f,...points){assert(points.every(p=>incident(p,f)));}
const pentagon={
    apex:"aefhfeabcbgfhgfhefdcbagfgbcdfe",
    faces:[4747165,11615496,3391883,16561238,6134354]
};
const heptagon={
    start:"bfhefedcfhgfahefhbcbagfgbcdfe",
    outer:[15796722,5075573,12750346,12984826,9922046,13507714,12767049],
    middle:[6075143,2670044,4567901,4976406,6806502,10378257,960017],
    center:13120038
};
const results={stationary:0,backtrack:0,triangles:0,pentagon:0,heptagon:0};
for(let w of allWords.slice(0,-1)){
    const T=crossings(w);
    if(!T.length)results.stationary++;
    else if(T.every(p=>same(p,T[0])))results.backtrack++;
    else if(w==="cd".repeat(3)||w==="ce".repeat(3)){
        assert.equal(T.length,3);
        face(w[1]==="d"?14727383:10442011,...T);
        results.triangles++;
    }else if(w==="bc".repeat(5)){
        assert.equal(T.length,5);
        const y=act(spell(pentagon.apex),A);
        for(let i=0;i<5;i++)face(pentagon.faces[i],T[i],T[(i+1)%5],y);
        results.pentagon++;
    }else if(w==="cef".repeat(7)){
        assert.equal(T.length,7);
        const Y=[act(spell(heptagon.start),A)];
        for(let i=1;i<7;i++)Y.push(act(spell("cef"),Y.at(-1)));
        for(let i=0;i<7;i++){
            const j=(i+1)%7;
            face(heptagon.outer[i],T[i],T[j],Y[i]);
            face(heptagon.middle[i],T[j],Y[i],Y[j]);
        }
        face(heptagon.center,...Y);
        assert(!T.every(p=>incident(p,heptagon.center)));
        results.heptagon++;
    }else throw Error('Unverified word '+w);
}
console.log('Fillings',results);
assert.equal(Object.values(results).reduce((a,b)=>a+b),44);

// Generation inside the point stabilizer. First recover x, then any
// conjugate by the other seven letters, including the five used below.
const spellings=["c","efhadahfeb","baehfdghgfheab","efhaefdgfbfgdfeahfe",
                 "befghafdefdhaeahbgfeaedfhgfeb"];
assert(spellings.slice(1).every(w=>!w.includes('c')));
const HH=spellings.map(spell);
for(let v of HH)assert(same(mul(v,x),mul(x,v)));
const centralWord="04220341122420011044";
assert(same(pow(prod([...centralWord].map(i=>HH[+i])),12),x));
for(let w of ['bcbagfgbcdfe','abcbagfgbcdfe','gabcbagfgbcdfe',
              'ahgcbagfgbcdfe','dfhgbcbagfgbcdfe']){
    const y=act(spell(w),A);
    assert(ptkeys.has(key(y)));
    HH.push(y);
}
function orbTrack(gens,v){
    const tr=new Map([[v,0]]),pr=[-1],label=[],L=gens.map(lookup);
    for(let [y,i] of tr)for(let j=0;j<L.length;j++){
        const z=ev(L[j],y);
        if(!tr.has(z)){pr.push(i);label.push(j);tr.set(z,tr.size);}
    }
    const M=new Map([[0,I]]);
    function rep(i){
        if(!M.has(i))M.set(i,mul(gens[label[i-1]],rep(pr[i])));
        return M.get(i);
    }
    const T=new Map();
    out:for(let [y,i] of tr)for(let j=0;j<L.length;j++){
        const z=ev(L[j],y),r=mul(inv(rep(tr.get(z))),mul(gens[j],rep(i)));
        if(!same(r,I))T.set(key(r),r);
        if(T.size===20)break out;
    }
    return [tr.size,[...T.values()]];
}

const vectors=[10303381,3050853,6054145];
let lower=1n,H=HH;
for(let i=0;i<vectors.length;i++){
    const [n,stabilizers]=orbTrack(H,vectors[i]);
    assert.equal(n,[34560,15360,168][i]);
    assert(stabilizers.every(g=>vectors.slice(0,i+1).every(v=>ev(lookup(g),v)===v)));
    lower*=BigInt(n);
    H=stabilizers;
}
assert.equal(lower,89181388800n);
console.log('The lifted generators recover the point centralizer of order',lower);
