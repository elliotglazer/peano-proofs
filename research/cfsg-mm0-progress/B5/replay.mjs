// Run node B5/replay.mjs [work/b5] from the workspace.
// With a source directory the two upstream-constant comparisons are mandatory.
import {spawnSync} from "node:child_process";
import {fileURLToPath} from "node:url";
import {resolve} from "node:path";
import {statSync} from "node:fs";
const source=process.argv[2];
const scripts=[
  ["alternating"],["components"],["covers"],["exceptional"],
  ["special","half-certificate.json"],["sporadic-lifts","words-source.json"],
  ["paired"],["directions"]
];
for(const [script,artifact] of scripts){
  const args=[fileURLToPath(new URL(script+".mjs",import.meta.url))];
  if(source&&artifact){
    const p=resolve(source,artifact);
    if(!statSync(p).isFile())throw new Error("Expected source file "+p);
    args.push(p);
  }
  console.log("\nRunning",script);
  const result=spawnSync(process.execPath,args,{stdio:"inherit"});
  if(result.error)throw result.error;
  if(result.status!==0)throw new Error(script+" did not pass");
}
console.log("\nAll B5 finite checks passed",source?"with both upstream comparisons.":"without upstream comparisons.");
