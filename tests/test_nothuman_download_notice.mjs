import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';
const template=fs.readFileSync(new URL('../tools/template.html',import.meta.url),'utf8');
const source=template.match(/function confirmNotHumanDataDownload\(en\) \{[\s\S]*?\n  \}/)[0];
for(const en of [true,false]){
 let accepted=false,notices=[],downloads=[];
 const context=vm.createContext({window:{confirm(message){notices.push(message);return accepted;},location:{assign(url){downloads.push(url);}}}});
 vm.runInContext(source,context);
 assert.equal(context.confirmNotHumanDataDownload(en),false);
 assert.equal(notices.length,1);assert.equal(downloads.length,0);
 accepted=true;
 assert.equal(context.confirmNotHumanDataDownload(en),true);
 assert.equal(downloads.length,1);
 assert.equal(downloads[0],'https://downloads.wolffsroom.store/v1/download/nothuman/0.20/NotHuman_Data.zip');
 assert.ok(notices[0].includes("Wolff's Store Key")||notices[0].includes("Key válida da Wolff's Store"));
 for(const text of ['Wi-Fi','558 MB','ux0:data/NotHuman/Media'])assert.ok(notices[0].includes(text));
 assert.ok(notices[0].includes(en?'does not grant beta access':'não concede acesso à Beta'));
}
assert.ok(template.includes('downloadNotHumanData: function ()'));
for(const match of template.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/g)){
 if(match[1].trim())new vm.Script(match[1]);
}
console.log('PASS: bilingual closed-beta warning; cancel causes no download; confirmation downloads exactly once; inline JavaScript parses');
