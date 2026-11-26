// Real Chrome/CDP tests, using only Node built-ins. Owns a separate temporary
// browser profile; never connects to or closes the user's GUI browser.
import {spawn,execFileSync} from 'node:child_process';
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
const runtimeErrors=new Map();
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
  browser=spawn(chrome,['--headless=new','--disable-gpu','--disable-crash-reporter','--disable-crashpad','--hide-scrollbars','--force-device-scale-factor=1','--disable-background-networking','--disable-component-update','--disable-extensions','--disable-sync','--no-first-run','--no-default-browser-check','--remote-debugging-port=0','--user-data-dir='+profile,'about:blank'],{stdio:['ignore','ignore','pipe']});
  let launchLog='';
  browser.stderr.on('data',chunk=>{launchLog=(launchLog+chunk.toString()).slice(-5000)});
  let launchError;
  browser.on('error',error=>launchError=error);
  let portInfo;
  for(let attempt=0;attempt<150;attempt++){
    if(launchError)throw launchError;
    if(browser.exitCode!==null)throw new Error('Owned Chrome exited: '+browser.exitCode+' '+launchLog);
    try{portInfo=(await readFile(join(profile,'DevToolsActivePort'),'utf8')).trim().split('\n');break;}catch{await delay(100);}
  }
  if(!portInfo)throw new Error('Owned Chrome did not expose its debugging port. '+launchLog);
  socket=new WebSocket('ws://127.0.0.1:'+portInfo[0]+portInfo[1]);
  await new Promise((resolve,reject)=>{socket.addEventListener('open',resolve,{once:true});socket.addEventListener('error',reject,{once:true});});
  socket.addEventListener('message',event=>{
    const message=JSON.parse(event.data);
    if(message.method==='Runtime.exceptionThrown'){
      const list=runtimeErrors.get(message.sessionId)||[];
      list.push(message.params.exceptionDetails.exception?.description||message.params.exceptionDetails.text);
      runtimeErrors.set(message.sessionId,list);
    }
    if(!message.id)return;
    const item=pending.get(message.id);if(!item)return;
    pending.delete(message.id);clearTimeout(item.timer);
    message.error?item.reject(new Error(JSON.stringify(message.error))):item.resolve(message.result);
  });
  const tests=await readFile(join(root,'source','browser-tests.js'),'utf8');
  const source=await readFile(join(root,'customizer.html'));
  const digest=createHash('sha256').update(source).digest('hex');
  const startup=[];
  const offlineFolder=join(profile,'Standalone copy with spaces');
  await mkdir(offlineFolder,{recursive:true});
  const standalone=join(offlineFolder,'customizer.html');
  const damaged=join(offlineFolder,'incomplete-customizer.html');
  await writeFile(standalone,source);
  await writeFile(damaged,source.toString('utf8').replace(/(<script type="application\/json" id="mascot-data">)[\s\S]*?(<\/script>)/,'$1incomplete artwork$2'));
  for(const scenario of [
    {name:'Source template forwards to the complete studio with its character and action',file:join(root,'source','customizer-template.html'),query:'?character=pip&motion=wave#preview'},
    {name:'Standalone HTML works without sibling assets or local storage',file:standalone,blockedStorage:true},
    {name:'Missing artwork shows a useful message instead of dead controls',file:damaged,expectFailure:true},
  ]){
    const target=await call('Target.createTarget',{url:'about:blank'});
    const {sessionId}=await call('Target.attachToTarget',{targetId:target.targetId,flatten:true});
    await call('Page.enable',{},sessionId);await call('Runtime.enable',{},sessionId);
    if(scenario.blockedStorage)await call('Page.addScriptToEvaluateOnNewDocument',{source:"Object.defineProperty(window,'localStorage',{get(){throw new DOMException('Storage is unavailable','SecurityError')}})"},sessionId);
    await call('Page.navigate',{url:pathToFileURL(scenario.file).href+(scenario.query||'')},sessionId);
    let ready=false;
    for(let attempt=0;attempt<150;attempt++){
      ready=await evaluate(scenario.expectFailure?"Boolean(document.getElementById('startup-notice')&&!document.getElementById('startup-notice').hidden)":"Boolean(window.mascotStudio)",sessionId);
      if(ready)break;
      await delay(50);
    }
    if(!ready)throw new Error(scenario.name+': startup timed out.');
    let pass;
    if(scenario.expectFailure){
      pass=await evaluate("document.querySelector('main').hidden&&document.getElementById('startup-description').textContent.includes('could not start')&&!window.mascotStudio",sessionId);
    }else{
      pass=await evaluate("document.querySelectorAll('button[data-character]').length===11&&document.querySelector('#stage svg')!==null",sessionId);
      if(scenario.query)pass=pass&&await evaluate("location.pathname.endsWith('/customizer.html')&&location.hash==='#preview'&&window.mascotStudio.current.id==='pip'&&document.querySelector('#stage svg').dataset.motion==='wave'",sessionId);
      await evaluate("document.querySelector('button[data-character=dot]').click();document.querySelector('button[data-motion=point]').click()",sessionId);
      pass=pass&&await evaluate("window.mascotStudio.current.id==='dot'&&document.querySelector('#stage svg').dataset.motion==='point'",sessionId);
    }
    const errors=runtimeErrors.get(sessionId)||[];
    const result={name:scenario.name,pass:Boolean(pass)&&errors.length===0,uncaught_errors:errors};
    startup.push(result);
    if(!result.pass)throw new Error(JSON.stringify(result));
    await call('Target.closeTarget',{targetId:target.targetId});
  }
  await writeFile(join(root,'review','startup-tests.json'),JSON.stringify({pass:true,source_sha256:digest,template_sha256:createHash('sha256').update(await readFile(join(root,'source','customizer-template.html'))).digest('hex'),scenarios:startup},null,2)+'\n');
  console.log('Direct-file startup, source forwarding, and standalone fallback checks passed.');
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
    report.uncaught_errors=runtimeErrors.get(sessionId)||[];
    if(report.uncaught_errors.length)throw new Error(name+': '+report.uncaught_errors.join('\n'));
    await call('Emulation.setEmulatedMedia',{features:[{name:'prefers-reduced-motion',value:'reduce'}]},sessionId);
    report.reduced_motion_pass=await evaluate("window.mascotStudio.setMotion('wave');getComputedStyle(document.querySelector('#stage [data-wave-hand]')).animationName==='none'",sessionId);
    await call('Emulation.setEmulatedMedia',{features:[]},sessionId);
    await evaluate("window.mascotStudio.setMotion('still')",sessionId);
    if(!report.reduced_motion_pass)throw new Error(name+': reduced motion failed.');
    report.viewport=[width,height];report.source_sha256=digest;
    await writeFile(join(root,'review',name+'-tests.json'),JSON.stringify(report,null,2)+'\n');
    if(!report.pass)throw new Error(name+': '+report.error);
    if(name==='desktop'){
      await evaluate("window.mascotStudio.selectCharacter('nubi',false);window.mascotStudio.setMotion('wave')",sessionId);
      await delay(520);
      const wave=await call('Page.captureScreenshot',{format:'png',captureBeyondViewport:true},sessionId);
      await writeFile(join(root,'review','nubi-wave.png'),Buffer.from(wave.data,'base64'));
      await evaluate("window.mascotStudio.setMotion('point')",sessionId);
      await delay(520);
      const point=await call('Page.captureScreenshot',{format:'png',captureBeyondViewport:true},sessionId);
      await writeFile(join(root,'review','nubi-point.png'),Buffer.from(point.data,'base64'));
      await evaluate("window.mascotStudio.setMotion('still')",sessionId);
    }
    await evaluate("window.mascotStudio.selectCharacter('fluffy',false);window.mascotStudio.setMotion('still')",sessionId);
    const metrics=await call('Page.getLayoutMetrics',{},sessionId);
    const fullHeight=Math.ceil(metrics.cssContentSize.height);
    const shot=await call('Page.captureScreenshot',{format:'png',captureBeyondViewport:true,clip:{x:0,y:0,width,height:fullHeight,scale:1}},sessionId);
    await writeFile(join(root,'review',name+'.png'),Buffer.from(shot.data,'base64'));
    reports.push({viewport:name,size:[width,height],checks:report.checks,pass:report.pass});
    if(name==='desktop'&&process.argv.includes('--motion')){
      const frameRoot=join(profile,'motion-frames');
      await mkdir(frameRoot,{recursive:true});
      await call('Emulation.setDeviceMetricsOverride',{width:480,height:480,deviceScaleFactor:1,mobile:false},sessionId);
      await evaluate(`(()=>{const style=document.createElement('style');style.textContent='header,.roster,.controls,.caption,.backdrop,.preview-title{display:none!important}.studio,.work{display:block!important;padding:0!important;min-height:0!important}.stage{margin:0!important;width:480px!important;height:480px!important;max-width:none!important;border-radius:0!important;background:#F6F5F0!important}';document.head.append(style)})()`,sessionId);
      // Capture all principal poses together before spending time on clips.
      for(const [motion,duration]of [['idle',4200],['wave',3200],['point',3600],['cheer',2800],['think',4200],['oops',3400]]){
        await evaluate(`window.mascotStudio.selectCharacter('fluffy',false);window.mascotStudio.setMotion('${motion}');document.getAnimations().forEach(a=>{a.pause();a.currentTime=${duration*.4}})`,sessionId);
        const pose=await call('Page.captureScreenshot',{format:'png',clip:{x:0,y:0,width:480,height:480,scale:1}},sessionId);
        await writeFile(join(root,'review','fluffy-'+motion+'-pose.png'),Buffer.from(pose.data,'base64'));
      }
      console.log('Fluffy principal acting poses saved. Rendering continuous 60 FPS clips next.');
      const clips=[];
      for(const [character,motion,duration]of [['fluffy','idle',4200],['fluffy','wave',3200],['fluffy','point',3600],['fluffy','cheer',2800],['fluffy','think',4200],['fluffy','oops',3400],['mimi','wave',3200],['zip','cheer',2800],['dot','cheer',2800]]){
        const title=character+'-'+motion;
        const count=Math.round(duration*60/1000);
        await evaluate(`window.mascotStudio.selectCharacter('${character}',false);window.mascotStudio.setMotion('${motion}');document.getAnimations().forEach(a=>{a.pause();a.currentTime=0})`,sessionId);
        for(let frame=0;frame<count;frame++){
          await evaluate(`document.getAnimations().forEach(a=>{a.currentTime=${frame*1000/60}})`,sessionId);
          const shot=await call('Page.captureScreenshot',{format:'png',clip:{x:0,y:0,width:480,height:480,scale:1}},sessionId);
          await writeFile(join(frameRoot,title+'-'+String(frame).padStart(3,'0')+'.png'),Buffer.from(shot.data,'base64'));
        }
        clips.push({name:title,frames:count,duration_ms:duration,fps:60});
        console.log('Rendered '+title+' at 60 FPS ('+count+' frames).');
      }
      await writeFile(join(frameRoot,'clips.json'),JSON.stringify(clips));
      console.log(execFileSync(process.env.PYTHON||'python',['-B',join(root,'source','assemble_motion.py'),frameRoot],{encoding:'utf8'}));
    }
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
