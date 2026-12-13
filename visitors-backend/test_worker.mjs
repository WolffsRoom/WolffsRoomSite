import assert from 'node:assert/strict';
import worker from './worker.mjs';
let calls=[];
const env={VISITORS:{idFromName(name){assert.equal(name,'site');return name},get(){return {async fetch(url,opt){calls.push(JSON.parse(opt.body));return Response.json({visits:3572,unique:2109},{headers:{'Cache-Control':'no-store'}})}}}}};
const base='https://stats.example/api/visitors';
const allowed=['https://wolffsroom.store','https://www.wolffsroom.store','https://wolffsroom.github.io'];
for(const origin of allowed){
 let r=await worker.fetch(new Request(base,{headers:{Origin:origin}}),env);
 assert.equal(r.status,200);assert.equal(r.headers.get('Access-Control-Allow-Origin'),origin);
 assert.equal((await r.json()).visits,3572);
 r=await worker.fetch(new Request(base+'/visit',{method:'OPTIONS',headers:{Origin:origin,'Access-Control-Request-Method':'POST'}}),env);
 assert.equal(r.status,204);assert.equal(r.headers.get('Access-Control-Allow-Origin'),origin);
 r=await worker.fetch(new Request(base+'/visit',{method:'POST',headers:{Origin:origin,'Content-Type':'application/json'},body:JSON.stringify({visitor:'00000000-0000-0000-0000-000000000001',session:'00000000-0000-0000-0000-000000000002',mode:'read'})}),env);
 assert.equal(r.status,200);assert.equal(r.headers.get('Access-Control-Allow-Origin'),origin);assert.equal(calls.at(-1).mode,'visit');
}
const n=calls.length;
for(const origin of ['https://evil.example','https://wolffsroom.store.evil.example','null']){
 const r=await worker.fetch(new Request(base,{headers:{Origin:origin}}),env);
 assert.equal(r.status,403);assert.equal(r.headers.get('Access-Control-Allow-Origin'),null);
}
assert.equal(calls.length,n);
let r=await worker.fetch(new Request(base),env);assert.equal(r.status,200);assert.equal(r.headers.get('Access-Control-Allow-Origin'),null);
r=await worker.fetch(new Request(base+'/visit',{method:'POST',headers:{Origin:allowed[0]},body:'null'}),env);assert.equal(r.status,400);assert.equal(r.headers.get('Access-Control-Allow-Origin'),allowed[0]);
console.log('PASS: GET, POST, preflight, legacy domain, rejected origins, preserved object ID and strict visit mode');
