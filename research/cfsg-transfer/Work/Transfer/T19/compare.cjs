"use strict";
// Usage: node compare.cjs <root of pinned CFSG checkout>
const fs = require("node:fs");
const path = require("node:path");
const files = [
  "Open/QuasithinDefs.lean",
  "Blueprint/Data/J2G1-f5r14B0.m1",
  "Blueprint/Data/J2G1-f5r14B0.m2",
  "Blueprint/Data/J3G1-f2r80B0.m1",
  "Blueprint/Data/J3G1-f2r80B0.m2"
];
function compareSeeds(input, print) {
  const defs = input["Open/QuasithinDefs.lean"];
  for (const [name,p,d] of [["J2",5,14],["J3",2,80]]) {
    for (const i of [1,2]) {
      const marker = "def quasithin"+name+"Data"+i+' : String := "';
      const parts = defs.split(marker);
      if (parts.length !== 2) throw Error("Unexpected string declaration count");
      const body = parts[1].split('"')[0];
      const left = body.replace(/[^0-9]/g,"");
      const file = input["Blueprint/Data/"+name+"G1-f"+p+"r"+d+"B0.m"+i];
      const cut = file.indexOf("\n");
      if (cut < 0) throw Error("No header");
      const right = file.slice(cut+1).replace(/[ \t\n\r\v\f]/g,"");
      function same(a,b) {
        return a.length === d*d && b.length === d*d && a === b &&
          [...b].every(x => x >= '0' && x < String(p));
      }
      if (!same(left,right)) throw Error("Seed mismatch");
      const changed = String((Number(right[0])+1)%p) + right.slice(1);
      if (same(left,changed) || same(left,right.slice(1))) throw Error("Bad comparison");
      print(name+"."+i+" entries="+left.length+" equal, change and truncation rejected");
    }
  }
}
const input = Object.fromEntries(files.map(file =>
  [file,fs.readFileSync(path.join(process.argv[2],"CFSG",file),"utf8")]));
compareSeeds(input,console.log);
