// Offline replay for B7. Each check can also run on its own.
import assert from "node:assert/strict";
import {readFileSync,readdirSync,existsSync} from "node:fs";
import {createHash} from "node:crypto";
const base=new URL(".",import.meta.url),file=n=>new URL(n,base);
const read=n=>readFileSync(file(n),"utf8").replace(/\r\n/g,"\n");
for(const [name,digest] of Object.entries({
  "LICENSE":"b40930bbcf80744c86c46a12bc9da056641d722716c378f5659b9e555ef833e1",
  "sporadic.json":"72ad64167e7df3ad8f18a97ff68eb1e2a273b9ed0ff9fed8bc01b1fd1c162a75",
  "ThImages.txt":"cbcb459ea21d52abf86b66273669944dfc70d24445816f9d219de9f137e977cd"
})){
  assert.equal(createHash("sha256").update(read("data/"+name)).digest("hex"),digest,name);
}
const docs=readdirSync(base).filter(n=>n.endsWith(".md"));
for(const doc of docs){
  const md=read(doc);
  for(const [,path] of md.matchAll(/\]\(([^)\s]+)\)/g)){
    if(!path.startsWith("https:")&&!path.startsWith("../"))
      assert(existsSync(file(path)),doc+" -> "+path);
  }
}
console.log("B7 normalized data hashes and local links in",docs.length,"files verified.");
const cases=["graph","boundary","classical","types","recognition","split",
  "intersections","uniqueness","quaternion","semilinear","spread","frattini","shears","f4","sporadic"];
for(const name of cases){
  console.log("\n=== "+name+" ===");
  await import("./"+name+".mjs");
}
console.log("\nB7 replay passed:",cases.length,"test programs.");
