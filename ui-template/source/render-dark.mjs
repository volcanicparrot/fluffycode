// Render the local prototype and record editable layout data for later Figma sync.
// Uses an owned Chrome process and only Node built-ins; does not attach to a user browser.
import assert from 'node:assert/strict';
import {spawn} from 'node:child_process';
import {mkdtemp,readFile,writeFile,mkdir,rm} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join,resolve,dirname,sep} from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';

const root=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const profile=await mkdtemp(join(tmpdir(),'fluffy-ui-render-'));
const delay=ms=>new Promise(r=>setTimeout(r,ms));
const chrome=process.env.CHROME_PATH||'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
let socket,browser,nextId=1;const pending=new Map();
function call(method,params={},sessionId){const id=nextId++;return new Promise((resolve,reject)=>{const timer=setTimeout(()=>{pending.delete(id);reject(new Error('Chrome timeout: '+method));},30000);pending.set(id,{resolve,reject,timer});socket.send(JSON.stringify({id,method,params,...(sessionId?{sessionId}:{})}));});}
async function evaluate(expression,sessionId){const r=await call('Runtime.evaluate',{expression,awaitPromise:true,returnByValue:true},sessionId);if(r.exceptionDetails)throw Error(JSON.stringify(r.exceptionDetails));return r.result.value;}
const exportExpression=`(()=>{
 const root=document.querySelector('.screen.visible');const base=root.getBoundingClientRect();let sequence=0;
 const transparent=c=>!c||c==='rgba(0, 0, 0, 0)'||c==='transparent';
 function visit(el,parentBox){
  const c=getComputedStyle(el),b=el.getBoundingClientRect();if(c.display==='none'||c.visibility==='hidden'||b.width<=0||b.height<=0||el.tagName==='DIALOG')return null;
  const item={name:el.dataset.component||el.getAttribute('aria-label')||el.className?.baseVal||el.className||el.tagName,id:++sequence,x:b.x-parentBox.x,y:b.y-parentBox.y,width:b.width,height:b.height};
  if(el.dataset.component)item.component=el.dataset.component;
  if(el.dataset.view)item.view=el.dataset.view;
  if(el.tagName==='svg'){const clone=el.cloneNode(true);const originals=[el,...el.querySelectorAll('*')],copies=[clone,...clone.querySelectorAll('*')];for(let j=0;j<originals.length;j++){const style=getComputedStyle(originals[j]);for(const key of ['fill','stroke','stroke-width','stroke-linecap','stroke-linejoin','stroke-dasharray','opacity'])copies[j].setAttribute(key,style.getPropertyValue(key));}clone.setAttribute('width',b.width);clone.setAttribute('height',b.height);item.kind='svg';item.svg=clone.outerHTML.replace(/currentColor/g,c.color);return item;}
  if(el.tagName==='IMG'){item.kind='mascot';return item;}
  item.kind='frame';item.background=transparent(c.backgroundColor)?null:c.backgroundColor;item.gradient=c.backgroundImage==='none'?null:c.backgroundImage;item.radius=parseFloat(c.borderTopLeftRadius)||0;item.border={color:c.borderTopColor,width:parseFloat(c.borderTopWidth)||0};item.shadow=c.boxShadow;item.opacity=Number(c.opacity);item.clip=c.overflow==='hidden';item.children=[];
  for(const node of el.childNodes){if(node.nodeType===1){const child=visit(node,b);if(child)item.children.push(child);}else if(node.nodeType===3&&node.textContent.trim()){
   const range=document.createRange();range.selectNodeContents(node);const rb=range.getBoundingClientRect();const text=node.textContent.replace(/\\s+/g,' ').trim();if(rb.width&&rb.height)item.children.push({kind:'text',id:++sequence,name:text.slice(0,40),text,x:rb.x-b.x,y:rb.y-b.y,width:rb.width+.6,height:rb.height,font:c.fontFamily.split(',')[0].replace(/"/g,''),weight:Number(c.fontWeight),size:parseFloat(c.fontSize),lineHeight:parseFloat(c.lineHeight)||parseFloat(c.fontSize)*1.2,color:c.color,spacing:c.letterSpacing==='normal'?0:parseFloat(c.letterSpacing),align:c.textAlign});
  }}
  return item;
 }
 return {name:root.dataset.screen,id:root.id,width:base.width,height:base.height,root:visit(root,base)};
})()`;
try{
 await mkdir(join(root,'review','dark'),{recursive:true});
 browser=spawn(chrome,['--headless=new','--no-sandbox','--disable-gpu','--disable-crash-reporter','--disable-crashpad','--hide-scrollbars','--force-device-scale-factor=1','--disable-background-networking','--disable-extensions','--no-first-run','--no-default-browser-check','--remote-debugging-port=0','--user-data-dir='+profile,'about:blank'],{stdio:['ignore','ignore','pipe'],windowsHide:true});
 let launchLog='',launchError;browser.stderr.on('data',chunk=>{launchLog+=String(chunk);});browser.on('error',error=>{launchError=error;});
 let port,endpoint;for(let i=0;i<300;i++){if(launchError)throw launchError;endpoint=launchLog.match(/DevTools listening on (ws:\/\/[^\s]+)/)?.[1];if(endpoint)break;try{port=(await readFile(join(profile,'DevToolsActivePort'),'utf8')).trim().split('\n');break;}catch{await delay(100);}}
 if(!port&&!endpoint)throw Error('Chrome startup failed. '+launchLog);socket=new WebSocket(endpoint||'ws://127.0.0.1:'+port[0]+port[1]);await new Promise((r,j)=>{socket.addEventListener('open',r,{once:true});socket.addEventListener('error',j,{once:true});});
 socket.addEventListener('message',e=>{const m=JSON.parse(e.data);const p=pending.get(m.id);if(!p)return;pending.delete(m.id);clearTimeout(p.timer);m.error?p.reject(Error(JSON.stringify(m.error))):p.resolve(m.result);});
 const layouts=[];
 for(const [id,width,height,name,stage] of [['desktop',1440,1000,'desktop-dashboard'],['desktop',1280,1000,'desktop-compact','compact'],['learn',390,844,'mobile-learn'],['learn',390,844,'mobile-resume','resume'],['lesson',390,844,'mobile-lesson'],['lesson',390,844,'mobile-feedback','feedback'],['lesson',390,844,'mobile-retry','retry'],['lesson',390,844,'mobile-fill','fill'],['complete',390,844,'mobile-complete','complete'],['lesson',1440,1000,'desktop-lesson','feedback'],['desktop',1440,1000,'field-guide','guide'],['learn',390,844,'mobile-field-guide','mobile-guide'],['lesson',390,844,'mobile-mini-sandbox','mini-sandbox'],['lesson',1440,1000,'desktop-mini-sandbox','mini-sandbox']]){
  const target=await call('Target.createTarget',{url:'about:blank'});const attached=await call('Target.attachToTarget',{targetId:target.targetId,flatten:true});const sid=attached.sessionId;
  await call('Page.enable',{},sid);await call('Runtime.enable',{},sid);await call('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile:false},sid);
  await call('Page.addScriptToEvaluateOnNewDocument',{source:"if(!sessionStorage.getItem('fluffyCaptureStarted')){localStorage.removeItem('fluffycode-learning-loop-v4');sessionStorage.setItem('fluffyCaptureStarted','1');}"},sid);
  await call('Page.navigate',{url:pathToFileURL(join(root,'dark','index.html')).href+'#'+id},sid);
  for(let i=0;i<100;i++){if(await evaluate('Boolean(window.fluffyTemplate)',sid))break;await delay(50);}
  await evaluate('document.fonts.ready.then(()=>Promise.all([...document.images].map(i=>i.decode().catch(()=>{}))))',sid);
  await evaluate('new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))',sid);
  if(stage==='feedback')await evaluate("window.fluffyTemplate.start('named');window.fluffyTemplate.choose(1);window.fluffyTemplate.submit();",sid);
  if(stage==='retry')await evaluate("window.fluffyTemplate.start('named');window.fluffyTemplate.choose(0);window.fluffyTemplate.submit();",sid);
  if(stage==='fill')await evaluate("window.fluffyTemplate.start('named');window.fluffyTemplate.choose(1);window.fluffyTemplate.submit();window.fluffyTemplate.submit();window.fluffyTemplate.choose(0);",sid);
  if(stage==='guide')await evaluate("document.querySelector('#desktop .unit-heading .icon-button').click();",sid);
  if(stage==='mobile-guide')await evaluate("document.querySelector('#learn .mobile-guide-button').click();",sid);
  if(stage==='guide'||stage==='mobile-guide'){
   assert.equal(await evaluate("document.querySelectorAll('.guide-toc [data-guide-index]').length",sid),7,'The field guide should contain seven chapters.');
   const examples=['Nova','5','Nubi\nHello!','Nubi scored 7!','Level 5','12','3 apples: 12'];
   for(const [index,expected]of examples.entries()){
    await evaluate(`document.querySelector('[data-guide-index="${index}"]').click();document.querySelector('#guide-try').click();document.querySelector('#run-mini-code').click();`,sid);
    assert.equal(await evaluate("document.querySelector('#mini-output').textContent",sid),expected,`Guide example ${index+1} should run.`);
    await evaluate("document.querySelector('#mini-lab').close();",sid);
   }
   assert.equal(await evaluate("(()=>{try{window.fluffyTemplate.runMiniProgram('import os');return false;}catch(error){return error.message.startsWith('Line 1:');}})()",sid),true,'Unsupported Python must fail with an actionable message.');
   await evaluate("document.querySelector('[data-guide-index=\"0\"]').click();",sid);
  }
  if(stage==='mini-sandbox'){
   await evaluate("window.fluffyTemplate.start('named');document.querySelector('#open-sandbox').click();document.querySelector('#run-mini-code').click();",sid);
   assert.equal(await evaluate("document.querySelector('#mini-output').textContent",sid),'Hi, Nubi!','Quiz code should run in the mini sandbox.');
   assert.equal(await evaluate("document.querySelector('#mini-line-numbers').textContent",sid),'1\n2','The editor gutter should match the starter.');
   await evaluate("const code=document.querySelector('#mini-code');code.value='score = 3\\nscore = score * 4\\nprint(f\"Score: {score}\")';code.dispatchEvent(new Event('input',{bubbles:true}));code.setSelectionRange(0,0);code.dispatchEvent(new KeyboardEvent('keydown',{key:'Tab',bubbles:true,cancelable:true}));document.querySelector('#run-mini-code').click();",sid);
   assert.equal(await evaluate("document.querySelector('#mini-output').textContent",sid),'Score: 12','Edited quiz code should run.');
   assert.equal(await evaluate("document.querySelector('#mini-line-numbers').textContent",sid),'1\n2\n3','Editor line numbers should follow edits.');
   assert.equal(await evaluate("document.querySelector('#mini-code').value.startsWith('    score = 3')",sid),true,'Tab should indent in the code editor.');
   await evaluate("document.querySelector('#mini-code').value='import os';document.querySelector('#run-mini-code').click();",sid);
   assert.ok((await evaluate("document.querySelector('#mini-output').textContent",sid)).startsWith('Line 1:'),'Unsupported code should produce a safe, visible error.');
   await evaluate("document.querySelector('#reset-mini-code').click();document.querySelector('#run-mini-code').click();",sid);
   assert.equal(await evaluate("document.querySelector('#mini-output').textContent",sid),'Hi, Nubi!','Reset should restore the current quiz example.');
   assert.equal(await evaluate("document.querySelector('#mini-line-numbers').textContent",sid),'1\n2','Reset should also restore editor line numbers.');
  }
  if(stage==='resume'){
   await evaluate("window.fluffyTemplate.start('named');window.fluffyTemplate.choose(1);window.fluffyTemplate.submit();document.querySelector('[data-view=pause]').click();",sid);
   await call('Page.reload',{},sid);await delay(250);
   for(let attempt=0;attempt<100;attempt++){if(await evaluate('Boolean(window.fluffyTemplate)',sid))break;await delay(50);}
   await evaluate('document.fonts.ready',sid);
  }
  if(stage==='complete')await evaluate("window.fluffyTemplate.start('named');for(const index of [1,0,2]){window.fluffyTemplate.choose(index);window.fluffyTemplate.submit();window.fluffyTemplate.submit();}",sid);
  await evaluate('new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))',sid);
  await evaluate('document.activeElement?.blur()',sid);
  if(!stage||stage==='complete')layouts.push(await evaluate(exportExpression,sid));
  const shot=await call('Page.captureScreenshot',{format:'png',captureBeyondViewport:false},sid);await writeFile(join(root,'review','dark',name+'.png'),Buffer.from(shot.data,'base64'));
  console.log(name+'.png');await call('Target.closeTarget',{targetId:target.targetId});
 }
 await writeFile(join(root,'dark','layout.json'),JSON.stringify(layouts,null,2)+'\n');
}finally{
 if(socket?.readyState===WebSocket.OPEN){try{await call('Browser.close');}catch{}socket.close();}
 if(browser&&browser.exitCode===null){await Promise.race([new Promise(r=>browser.once('exit',r)),delay(1500)]);if(browser.exitCode===null)browser.kill();}
 if(resolve(profile).startsWith(resolve(tmpdir())+sep+'fluffy-ui-render-')){try{await rm(profile,{recursive:true,force:true,maxRetries:3,retryDelay:200});}catch{}}
}
