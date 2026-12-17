import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const root=path.dirname(fileURLToPath(import.meta.url));
const origin='http://127.0.0.1:8000';
const target=await(await fetch('http://127.0.0.1:9337/json/new?about:blank',{method:'PUT'})).json();
const socket=new WebSocket(target.webSocketDebuggerUrl);
await new Promise((resolve,reject)=>{socket.onopen=resolve;socket.onerror=reject;});
let sequence=0;const pending=new Map();
socket.onmessage=event=>{const result=JSON.parse(event.data);if(result.id&&pending.has(result.id)){const{resolve,reject,timer}=pending.get(result.id);clearTimeout(timer);pending.delete(result.id);if(result.error)reject(new Error(JSON.stringify(result.error)));else resolve(result.result);}};
function call(method,params={}){return new Promise((resolve,reject)=>{const id=++sequence;const timer=setTimeout(()=>reject(new Error('Timeout: '+method)),15000);pending.set(id,{resolve,reject,timer});socket.send(JSON.stringify({id,method,params}));});}
async function evaluate(expression){const result=await call('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});if(result.exceptionDetails)throw new Error(JSON.stringify(result.exceptionDetails));return result.result.value;}
try{
 await call('Page.enable');await call('Runtime.enable');
 await call('Page.navigate',{url:origin});
 await evaluate("new Promise(r=>{if(document.readyState==='complete')r();else addEventListener('load',r,{once:true})})");
 await call('Runtime.evaluate',{expression:await fs.readFile(path.join(root,'axe.min.js'),'utf8')});
 for(const width of [1440,390]){
  await call('Emulation.setDeviceMetricsOverride',{width,height:950,deviceScaleFactor:1,mobile:width<600});
  if(width===390){await evaluate("document.getElementById('toolkit').scrollIntoView({block:'start'})");await evaluate("new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))");}
  const audit=await evaluate("axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}}).then(r=>({violations:r.violations,incomplete:r.incomplete,passes:r.passes.length}))");
  await fs.writeFile(path.join(root,width===1440?'accessibility-audit.json':'accessibility-mobile.json'),JSON.stringify(audit,null,2));
  assert.equal(audit.violations.length,0,JSON.stringify(audit.violations));
 }
 console.log('PASS: axe-core WCAG 2.0/2.1/2.2 A/AA checks at desktop and mobile widths (zero violations).');
}finally{socket.close();await fetch('http://127.0.0.1:9337/json/close/'+target.id);}
