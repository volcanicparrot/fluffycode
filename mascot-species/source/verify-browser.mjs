// Real Chrome/CDP tests, using only Node built-ins. Owns a separate temporary
// browser profile; never connects to or closes the user's GUI browser.
import {spawn} from 'node:child_process';
import {mkdtemp,readFile,writeFile,mkdir,rm} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join,resolve,dirname} from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';
import {createHash} from 'node:crypto';

const root=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const chrome=process.env.CHROME_PATH||'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const profile=await mkdtemp(join(tmpdir(),'fluffy-owned-test-'));
const delay=ms=>new Promise(resolve=>setTimeout(resolve,ms));
let browser;
let socket;
let nextId=1;
const pending=new Map();
function call(method,params={},sessionId){
  const id=nextId++;
  return new Promise((resolve,reject)=>{
    const timer=setTimeout(()=>{pending.delete(id);reject(new Error('CDP timeout: '+method));},120000);
    pending.set(id,{resolve,reject,timer});
    socket.send(JSON.stringify({id,method,params,...(sessionId?{sessionId}:{})}));
  });
}
async function evaluate(expression,sessionId){
  const result=await call('Runtime.evaluate',{expression,awaitPromise:true,returnByValue:true,timeout:110000},sessionId);
  if(result.exceptionDetails)throw new Error(result.exceptionDetails.text+' '+JSON.stringify(result.exceptionDetails.exception));
  return result.result.value;
}
try{
  if(typeof WebSocket!=='function')throw new Error('This verifier needs Node 22+ with the built-in WebSocket API.');
  await mkdir(join(root,'review'),{recursive:true});
  browser=spawn(chrome,['--headless=new','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--disable-background-networking','--disable-component-update','--disable-extensions','--disable-sync','--no-first-run','--no-default-browser-check','--remote-debugging-port=0','--user-data-dir='+profile,'about:blank'],{stdio:'ignore'});
  let launchError;
  browser.on('error',error=>launchError=error);
  let portInfo;
  for(let attempt=0;attempt<150;attempt++){
    if(launchError)throw launchError;
    try{portInfo=(await readFile(join(profile,'DevToolsActivePort'),'utf8')).trim().split('\n');break;}catch{await delay(100);}
  }
  if(!portInfo)throw new Error('Owned Chrome did not expose its debugging port.');
  socket=new WebSocket('ws://127.0.0.1:'+portInfo[0]+portInfo[1]);
  await new Promise((resolve,reject)=>{socket.addEventListener('open',resolve,{once:true});socket.addEventListener('error',reject,{once:true});});
  socket.addEventListener('message',event=>{
    const message=JSON.parse(event.data);if(!message.id)return;
    const item=pending.get(message.id);if(!item)return;
    pending.delete(message.id);clearTimeout(item.timer);
    message.error?item.reject(new Error(JSON.stringify(message.error))):item.resolve(message.result);
  });
  const tests=await readFile(join(root,'source','browser-tests.js'),'utf8');
  const source=await readFile(join(root,'customizer.html'));
  const digest=createHash('sha256').update(source).digest('hex');
  const reports=[];
  for(const [name,width,height]of [['desktop',1440,960],['mobile',390,844]]){
    const target=await call('Target.createTarget',{url:'about:blank'});
    const attached=await call('Target.attachToTarget',{targetId:target.targetId,flatten:true});
    const sessionId=attached.sessionId;
    await call('Page.enable',{},sessionId);
    await call('Runtime.enable',{},sessionId);
    await call('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile:name==='mobile'},sessionId);
    await call('Page.navigate',{url:pathToFileURL(join(root,'customizer.html')).href},sessionId);
    // Wait for this page's own initialization, not an arbitrary screenshot delay.
    for(let attempt=0;attempt<150;attempt++){
      if(await evaluate('Boolean(window.mascotStudio)',sessionId))break;
      if(attempt===149)throw new Error('Customizer initialization failed.');
      await delay(50);
    }
    await evaluate(tests,sessionId);
    const report=await evaluate("JSON.parse(document.getElementById('test-results').textContent)",sessionId);
    report.viewport=[width,height];report.source_sha256=digest;
    await writeFile(join(root,'review',name+'-tests.json'),JSON.stringify(report,null,2)+'\n');
    const metrics=await call('Page.getLayoutMetrics',{},sessionId);
    const fullHeight=Math.ceil(metrics.cssContentSize.height);
    const shot=await call('Page.captureScreenshot',{format:'png',captureBeyondViewport:true,clip:{x:0,y:0,width,height:fullHeight,scale:1}},sessionId);
    await writeFile(join(root,'review',name+'.png'),Buffer.from(shot.data,'base64'));
    if(!report.pass)throw new Error(name+': '+report.error);
    reports.push({viewport:name,size:[width,height],checks:report.checks,pass:report.pass});
    await call('Target.closeTarget',{targetId:target.targetId});
  }
  await writeFile(join(root,'browser-validation.json'),JSON.stringify({actual_chrome_tests:reports},null,2)+'\n');
  console.log(JSON.stringify(reports,null,2));
}finally{
  if(socket?.readyState===WebSocket.OPEN){try{await call('Browser.close');}catch{}socket.close();}
  for(const item of pending.values()){clearTimeout(item.timer);item.reject(new Error('Verifier closing'));}pending.clear();
  if(browser&&browser.exitCode===null){await Promise.race([new Promise(resolve=>browser.once('exit',resolve)),delay(3000)]);if(browser.exitCode===null)browser.kill();}
  // Only our own mkdtemp-created profile can be removed here.
  if(resolve(profile).startsWith(resolve(tmpdir())+'\\fluffy-owned-test-')||resolve(profile).startsWith(resolve(tmpdir())+'/fluffy-owned-test-')){
    try{await rm(profile,{recursive:true,force:true,maxRetries:5,retryDelay:200});}catch(error){console.warn('Owned test-profile cleanup incomplete: '+error.message);}
  }
}
