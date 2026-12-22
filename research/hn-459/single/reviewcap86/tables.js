'use strict';
// Compare both displayed numerical tables.
function checkTables(article,bounds,engine){
  function check(x){if(!x)throw Error('table disagreement');}
  const tab=article.split('\\begin{table}[tbp]')[1].split('\\end{table}')[0];
  const rows=tab.split('\n').filter(x=>x.startsWith('$')&&!x.includes('backslash')).map(x=>[...x.matchAll(/-?\d+/g)].map(m=>Number(m[0])));
  const data=new Map(bounds.trim().split(/\r?\n/).map(x=>{
    const [k,i,v]=x.split(/\s+/).map(Number);
    return [k+','+i,v];
  }));
  check(rows.length===23&&data.size===132&&rows[1][0]===3);
  const seen=new Set();
  function entry(k,i,z){
    const index=k+','+i;
    check(!seen.has(index)&&data.get(index)===z);
    seen.add(index);
  }
  for(let j=0;j<6;j++)entry(3,rows[0][j],rows[1][1+j]);
  for(const row of rows.slice(2)){
    check(row.length===7);
    for(let j=0;j<6;j++)entry([4,5,6,8,12,15][j],row[0],row[1+j]);
  }
  check(seen.size===132);
  const table=article.split('\\begin{table}[p]')[1].split('\\end{table}')[0];
  const coefficients=table.split('\n').filter(x=>x.includes(' & ')&&!x.includes('^')).map(x=>x.split(' & ').slice(1).map(y=>parseInt(y,10)));
  const reference=JSON.parse(engine.split('const coef=')[1].split('].map(r=>r.map(BigInt));')[0]+']');
  check(reference.length===35&&JSON.stringify(coefficients)===JSON.stringify(reference));
  console.log('132 angular bounds and 210 coefficient entries verified');
}
if(typeof module!=='undefined'&&require.main===module){
  const fs=require('fs'),p=require('path'),root=__dirname;
  const read=rel=>fs.readFileSync(p.join(root,rel),'utf8');
  const path='../../lower/eighty-six/five/';
  checkTables(read(path+'edition149/lower.tex'),read(path+'ordered/bounds.txt'),read('../review46/replay.js'));
}
