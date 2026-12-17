import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath} from 'node:url';

const root=path.dirname(fileURLToPath(import.meta.url));
const origin='http://127.0.0.1:8000';
const response=await fetch(origin);
assert.equal(response.status,200);
const html=await response.text();
const localAssets=[...html.matchAll(/(?:href|src)="(assets\/[^"]+)"/g)].map(match=>match[1]);
for(const asset of new Set(localAssets)) assert.equal((await fetch(new URL(asset,origin))).status,200,asset);
assert.match(html,/class="work-card"/);
assert.match(html,/id="tool-description">Repository and pipeline inventory/);
assert.match(html,/id="education"/);
assert.equal((html.match(/disabled class="tool-button"/g)||[]).length,9);
assert.match(response.headers.get('content-security-policy'),/frame-ancestors 'none'/);
assert.equal(response.headers.get('x-content-type-options'),'nosniff');
for(const route of ['/_headers','/serve.py','/%2e%2e/serve.py','/assets/','/.git/config','/assets/cloud.png']){
 assert.equal((await fetch(origin+route)).status,404,route);
}
const target=await(await fetch('http://127.0.0.1:9337/json/new?about:blank',{method:'PUT'})).json();
const socket=new WebSocket(target.webSocketDebuggerUrl);
await new Promise((resolve,reject)=>{socket.onopen=resolve;socket.onerror=reject;});
let sequence=0;
const pending=new Map();
const errors=[];
socket.onmessage=event=>{
 const result=JSON.parse(event.data);
 if(result.id&&pending.has(result.id)){
  const {resolve,reject,timer}=pending.get(result.id);
  clearTimeout(timer);pending.delete(result.id);
  if(result.error)reject(new Error(JSON.stringify(result.error)));else resolve(result.result);
 }
 if(result.method==='Runtime.exceptionThrown')errors.push(result.params.exceptionDetails.text);
 if(result.method==='Log.entryAdded'&&result.params.entry.level==='error')errors.push(result.params.entry.text);
};
function call(method,params={}){
 return new Promise((resolve,reject)=>{
  const id=++sequence;const timer=setTimeout(()=>reject(new Error('Timeout: '+method)),15000);
  pending.set(id,{resolve,reject,timer});socket.send(JSON.stringify({id,method,params}));
 });
}
async function evaluate(expression){
 const result=await call('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});
 if(result.exceptionDetails)throw new Error(JSON.stringify(result.exceptionDetails));
 return result.result.value;
}
async function waitFrame(){await evaluate('new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))');}
async function setViewport(width,mobile=false){
 await call('Emulation.setDeviceMetricsOverride',{width,height:950,deviceScaleFactor:1,mobile});
 await waitFrame();
}
try{
 await call('Page.enable');await call('Runtime.enable');await call('Log.enable');
 await call('Page.navigate',{url:origin});
 await evaluate("new Promise(r=>{if(document.readyState==='complete')r();else addEventListener('load',r,{once:true})})");
 await evaluate("Promise.all([...document.images].map(i=>{i.loading='eager';return i.decode().catch(()=>null)}))");
 assert.deepEqual(await evaluate("[...document.images].filter(i=>!i.complete||i.naturalWidth===0).map(i=>i.src)"),[]);
 assert.deepEqual(await evaluate("[...document.querySelectorAll('a[href^=\"#\"]')].filter(a=>a.hash.length>1&&!document.getElementById(a.hash.slice(1))).map(a=>a.hash)"),[]);
 assert.deepEqual(await evaluate("[...document.querySelectorAll('a[target=\"_blank\"]')].filter(a=>!a.rel.includes('noopener')||!a.rel.includes('noreferrer')).map(a=>a.href)"),[]);
 assert.equal(await evaluate("document.querySelectorAll('.project-feature,.project-card').length"),4);
 assert.equal(await evaluate("document.querySelectorAll('.site-header nav a').length"),5);
 assert.equal(await evaluate("document.querySelector('.degree-link')"),null);
 assert.equal(await evaluate("document.querySelector('.study-date').innerText.includes('June 2024') && document.querySelector('.study-date').innerText.includes('July 2024')"),true);
 assert.match(await evaluate("document.querySelector('.degree-involvement').innerText"),/Upsilon Pi Epsilon.*Business Technology Association/);


 assert.equal(await evaluate("document.querySelector('.email-address').getAttribute('href')"),'mailto:SJ.Miller2k@gmail.com');
 assert.equal(await evaluate("document.querySelector('.hero-connect').getAttribute('href')"),'https://www.linkedin.com/in/booleanmethods/');
 assert.equal(await evaluate("document.querySelector('.hero-connect').getAttribute('target')"),'_blank');
 assert.equal(await evaluate("document.querySelectorAll('.contact-links a').length"),3);
 assert.equal(await evaluate("document.querySelectorAll('.project-image-link img:not([alt])').length"),0);
 assert.equal(await evaluate("document.querySelectorAll('[aria-controls]').length"),9);
 assert.equal(await evaluate("document.getElementById('tool-detail').getAttribute('aria-live')"),'polite');
 assert.equal(await evaluate("document.getElementById('year').textContent"),String(new Date().getFullYear()));
 assert.equal(await evaluate("document.body.innerText.includes('No inside baseball: client code, findings, and internal artifacts stay private.')"),true);
 assert.equal(await evaluate("/\\b(?:132 unique|645 raw|213 findings)\\b/i.test(document.body.innerText)"),false);
 assert.equal(await evaluate("document.querySelector('#d20-roll').disabled"),false);
 await evaluate("document.querySelector('#d20-roll').scrollIntoView({block:'center'})");await waitFrame();
 assert.equal(await evaluate("document.querySelector('#d20-result').textContent"),'Roll for initiative.');
 assert.equal(await evaluate("document.querySelector('#d20-connect').hidden"),true);
 const diePoint=await evaluate("(()=>{const r=document.querySelector('#d20-roll').getBoundingClientRect();return{x:r.x+r.width/2,y:r.y+r.height/2}})()");
 await evaluate("Math.random=()=>0");
 await call('Input.dispatchMouseEvent',{type:'mouseMoved',x:diePoint.x,y:diePoint.y});
 await call('Input.dispatchMouseEvent',{type:'mousePressed',x:diePoint.x,y:diePoint.y,button:'left',clickCount:1});
 await call('Input.dispatchMouseEvent',{type:'mouseReleased',x:diePoint.x,y:diePoint.y,button:'left',clickCount:1});
 assert.equal(await evaluate("document.querySelector('#d20-result').textContent"),'Rolling...');
 assert.equal(await evaluate("document.querySelector('#d20-roll').getAttribute('aria-busy')"),'true');
 // Extra clicks must not advance the secret-door cycle or restart the roll.
 await evaluate("document.querySelector('#d20-roll').click();document.querySelector('#d20-roll').click();Math.random=()=>0.999999");
 await evaluate("new Promise(r=>setTimeout(r,180))");
 assert.equal(await evaluate("document.querySelector('#d20-number').textContent"),'20');
 assert.equal(await evaluate("document.querySelector('#d20-roll').classList.contains('is-rolling')"),true);
 assert.equal(await evaluate("getComputedStyle(document.querySelector('#d20-number')).fontFamily.includes('Georgia')"),true);
 await evaluate("new Promise(r=>setTimeout(r,1100))");
 assert.equal(await evaluate("document.querySelector('#d20-number').textContent"),'1');
 assert.equal(await evaluate("document.querySelector('#d20-result').textContent"),'Natural 1. Happens.');
 assert.equal(await evaluate("document.querySelector('#d20-roll').getAttribute('aria-busy')"),'false');
 assert.equal(await evaluate("document.querySelector('#d20-connect').hidden"),true);
 assert.equal(await evaluate("getComputedStyle(document.querySelector('#d20-connect')).display"),'none');
 await evaluate("document.querySelector('#d20-roll').focus()");
 await call('Input.dispatchKeyEvent',{type:'keyDown',key:'Enter',code:'Enter',windowsVirtualKeyCode:13,text:String.fromCharCode(13)});
 await call('Input.dispatchKeyEvent',{type:'keyUp',key:'Enter',code:'Enter',windowsVirtualKeyCode:13});
 await evaluate("new Promise(r=>setTimeout(r,1100))");
 assert.equal(await evaluate("document.querySelector('#d20-number').textContent"),'20');
 assert.equal(await evaluate("document.querySelector('#d20-result').textContent"),'Natural 20. Nice.');
 await evaluate("Math.random=()=>0.35;document.querySelector('#d20-roll').focus()");
 await call('Input.dispatchKeyEvent',{type:'keyDown',key:'Enter',code:'Enter',windowsVirtualKeyCode:13,text:String.fromCharCode(13)});
 await call('Input.dispatchKeyEvent',{type:'keyUp',key:'Enter',code:'Enter',windowsVirtualKeyCode:13});
 await evaluate("new Promise(r=>setTimeout(r,1100))");
 assert.equal(await evaluate("document.querySelector('#d20-number').textContent"),'8');
 assert.equal(await evaluate("document.querySelector('#d20-result').textContent"),'Rolled 8. Secret door found.');
 assert.equal(await evaluate("document.querySelector('#d20-connect').hidden"),false);
 assert.equal(await evaluate("document.querySelector('#d20-connect').getAttribute('href')"),'https://www.linkedin.com/in/booleanmethods/');
 assert.equal(await evaluate("document.querySelector('#d20-connect').getAttribute('target')"),'_blank');
 assert.equal(await evaluate("document.querySelector('#d20-connect').getAttribute('rel')"),'noopener noreferrer');
 await evaluate("Math.random=()=>0.55;document.querySelector('#d20-roll').click()");
 await evaluate("new Promise(r=>setTimeout(r,1100))");
 assert.equal(await evaluate("document.querySelector('#d20-number').textContent"),'12');
 assert.equal(await evaluate("document.querySelector('#d20-result').textContent"),'Rolled 12.');
 assert.equal(await evaluate("document.querySelector('#d20-connect').hidden"),true);
 await evaluate("Math.random=()=>0.5;document.querySelector('#d20-roll').focus()");
 await call('Input.dispatchKeyEvent',{type:'keyDown',key:'Enter',code:'Enter',windowsVirtualKeyCode:13,text:String.fromCharCode(13)});
 await call('Input.dispatchKeyEvent',{type:'keyUp',key:'Enter',code:'Enter',windowsVirtualKeyCode:13});
 await evaluate("new Promise(r=>setTimeout(r,1100))");
 assert.equal(await evaluate("document.querySelector('#d20-result').textContent"),'Rolled 11.');

 await evaluate("document.querySelector('[data-tool=\"snyk\"]').scrollIntoView({block:'center'})");await waitFrame();
 const mousePoint=await evaluate("(()=>{const r=document.querySelector('[data-tool=\"snyk\"]').getBoundingClientRect();return{x:r.x+r.width/2,y:r.y+r.height/2}})()");
 await call('Input.dispatchMouseEvent',{type:'mouseMoved',x:mousePoint.x,y:mousePoint.y});
 await call('Input.dispatchMouseEvent',{type:'mousePressed',x:mousePoint.x,y:mousePoint.y,button:'left',clickCount:1});
 await call('Input.dispatchMouseEvent',{type:'mouseReleased',x:mousePoint.x,y:mousePoint.y,button:'left',clickCount:1});
 assert.equal(await evaluate("document.querySelector('[data-tool=\"snyk\"]').getAttribute('aria-pressed')"),'true');
 assert.equal(await evaluate("document.getElementById('tool-name').textContent"),'Snyk');
 assert.match(await evaluate("document.getElementById('tool-use').textContent"),/vulnerability and dependency data/);
 assert.match(await evaluate("document.getElementById('tool-description').textContent"),/AppSec reporting and analysis/);

 await evaluate("document.querySelector('[data-tool=\"graphql\"]').focus()");
 await call('Input.dispatchKeyEvent',{type:'keyDown',key:'Enter',code:'Enter',windowsVirtualKeyCode:13,text:String.fromCharCode(13)});
 await call('Input.dispatchKeyEvent',{type:'keyUp',key:'Enter',code:'Enter',windowsVirtualKeyCode:13});
 assert.equal(await evaluate("document.querySelector('[data-tool=\"graphql\"]').getAttribute('aria-pressed')"),'true');
 assert.equal(await evaluate("document.getElementById('tool-name').textContent"),'GraphQL');
 const focusOutline=await evaluate("getComputedStyle(document.querySelector('[data-tool=\"graphql\"]')).outlineWidth");
 assert.equal(focusOutline,'3px');

 await evaluate("document.querySelector('[data-tool=\"postman\"]').focus()");
 await call('Input.dispatchKeyEvent',{type:'keyDown',key:' ',code:'Space',windowsVirtualKeyCode:32,text:' '});
 await call('Input.dispatchKeyEvent',{type:'keyUp',key:' ',code:'Space',windowsVirtualKeyCode:32});
 assert.equal(await evaluate("document.querySelector('[data-tool=\"postman\"]').getAttribute('aria-pressed')"),'true');

 await evaluate("document.querySelector('[data-tool-link=\"python\"]').click()");
 assert.equal(await evaluate("location.hash"),'#toolkit');
 assert.equal(await evaluate("document.querySelector('[data-tool=\"python\"]').getAttribute('aria-pressed')"),'true');

 for(const key of ['python','graphql','gitlab','snyk','postgresql','elastic','googlecloud','putty','postman']){
  await evaluate("document.querySelector('[data-tool=\""+key+"\"]').click()");
  assert.equal(await evaluate("document.querySelectorAll('[data-tool][aria-pressed=\"true\"]').length"),1,key);
  assert.equal(await evaluate("document.getElementById('tool-name').textContent"),await evaluate("document.querySelector('[data-tool=\""+key+"\"] .tool-name').textContent"),key);
  assert.ok((await evaluate("document.getElementById('tool-use').textContent")).length>10,key);
  assert.ok((await evaluate("document.getElementById('tool-description').textContent")).length>10,key);
 }

 for(const width of [1440,1024,820,768,620,390,360,320]){
  await setViewport(width,width<=620);
  await evaluate("window.scrollTo(0,0);document.activeElement.blur()");await waitFrame();
  const metrics=await evaluate("({width:innerWidth,scroll:document.documentElement.scrollWidth,nav:[...document.querySelectorAll('.site-header nav a')].map(a=>{const r=a.getBoundingClientRect();return[r.left,r.right]})})");
  assert.ok(metrics.scroll<=metrics.width,'Horizontal overflow '+JSON.stringify(metrics));
  assert.ok(metrics.nav.every(([left,right])=>left>=0&&right<=metrics.width+1),'Navigation overflow '+JSON.stringify(metrics));
  if(width===1440||width===390){
   await evaluate("document.querySelector('[data-tool=\"python\"]').click();document.activeElement.blur();window.scrollTo(0,0)");await waitFrame();
   const height=await evaluate('document.documentElement.scrollHeight');
   const shot=await call('Page.captureScreenshot',{format:'png',captureBeyondViewport:true,clip:{x:0,y:0,width,height,scale:1}});
   await fs.writeFile(path.join(root,width===1440?'desktop-preview.png':'mobile-preview.png'),Buffer.from(shot.data,'base64'));
  }
 }
 await call('Emulation.setEmulatedMedia',{features:[{name:'prefers-reduced-motion',value:'no-preference'}]});
 await setViewport(390,true);
 
 await evaluate("document.querySelector('[data-tool=\"gitlab\"]').scrollIntoView({block:'center'})");await waitFrame();
 await call('Emulation.setTouchEmulationEnabled',{enabled:true,maxTouchPoints:1});
 const touch=await evaluate("(()=>{const r=document.querySelector('[data-tool=\"gitlab\"]').getBoundingClientRect();return{x:r.x+r.width/2,y:r.y+r.height/2}})()");
 await call('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x:touch.x,y:touch.y,radiusX:3,radiusY:3,force:1,id:1}]});
 await call('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});
 await waitFrame();
 assert.equal(await evaluate("document.querySelector('[data-tool=\"gitlab\"]').getAttribute('aria-pressed')"),'true');
 assert.equal(await evaluate("document.getElementById('tool-name').textContent"),'GitLab');
 await evaluate("document.querySelector('#d20-roll').scrollIntoView({block:'center'})");await waitFrame();
 await evaluate("Math.random=()=>0.2");
 const dieTouch=await evaluate("(()=>{const r=document.querySelector('#d20-roll').getBoundingClientRect();return{x:r.x+r.width/2,y:r.y+r.height/2}})()");
 await call('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x:dieTouch.x,y:dieTouch.y,radiusX:3,radiusY:3,force:1,id:2}]});
 await call('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});
 await waitFrame();
 assert.equal(await evaluate("getComputedStyle(document.querySelector('#d20-roll .d20')).animationName"),'d20-roll-mobile');
 assert.equal(await evaluate("getComputedStyle(document.querySelector('#d20-roll .d20')).animationDuration"),'0.62s');
 await evaluate("new Promise(r=>setTimeout(r,750))");
 assert.equal(await evaluate("document.querySelector('#d20-number').textContent"),'5');
 await call('Emulation.setTouchEmulationEnabled',{enabled:false});

 
 await call('Emulation.setEmulatedMedia',{features:[{name:'prefers-reduced-motion',value:'reduce'}]});
 await evaluate("Math.random=()=>0.7;document.querySelector('#d20-roll').click()");
 assert.equal(await evaluate("getComputedStyle(document.querySelector('#d20-number')).fontFamily.includes('Georgia')"),true);
 assert.equal(await evaluate("document.querySelector('#d20-roll').classList.contains('is-rolling')"),true);
 await evaluate("new Promise(r=>setTimeout(r,750))");
 assert.equal(await evaluate("document.querySelector('#d20-number').textContent"),'15');

 assert.equal(await evaluate("getComputedStyle(document.documentElement).scrollBehavior"),'auto');
 const clockBounds=await evaluate("(()=>{const r=document.querySelector('.off-clock').getBoundingClientRect();return{x:r.x+scrollX,y:r.y+scrollY,width:r.width,height:r.height,scale:2}})()");
 const diceShot=await call('Page.captureScreenshot',{format:'png',captureBeyondViewport:true,clip:clockBounds});
 await fs.writeFile(path.join(root,'dice-mobile-preview.png'),Buffer.from(diceShot.data,'base64'));


 assert.deepEqual(errors,[]);
 console.log('PASS: security headers and path restrictions; links, images, anchors, and metadata; mouse, keyboard, and touch tool selection; selected state and descriptions; eight viewport widths; reduced motion; static no-JavaScript content fallback; zero browser errors.');
}finally{
 socket.close();
 await fetch('http://127.0.0.1:9337/json/close/'+target.id);
}
