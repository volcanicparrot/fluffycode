/* Browser-level functional checks for the offline colour editor.
   Injected only by the local verification script, never shipped in customizer.html. */
(async function(){
  const results=[];
  const app=window.mascotStudio;
  const check=(name,condition)=>{results.push({name,pass:Boolean(condition)});if(!condition)throw new Error(name);};
  const fire=(id,event)=>document.getElementById(id).dispatchEvent(new Event(event,{bubbles:true}));
  const selectedSVG=()=>document.getElementById('stage').querySelector('svg');
  try{
    check('Fluffy and ten friends are available',app.characters.length===11&&app.characters[0].id==='fluffy');
    check('Every character has a labelled selection button',document.querySelectorAll('[data-character]').length===app.characters.length);
    check('Generated studio starts without a template or startup error',document.documentElement.dataset.studioTemplate==='false'&&document.getElementById('startup-notice').hidden);
    await Promise.all([...document.querySelectorAll('#characters img')].map(image=>image.decode()));
    check('Every character thumbnail is a decoded image',[...document.querySelectorAll('#characters img')].every(image=>image.naturalWidth>0&&image.naturalHeight>0));
    const geometry=[];
    for(const character of app.characters){
      document.querySelector('[data-character="'+character.id+'"]').click();
      check(character.name+' selection renders correct title',document.getElementById('character-name').textContent===character.name&&selectedSVG().querySelector('title').textContent.startsWith(character.name+','));
      check(character.name+' has its intended head anatomy',character.id==='fluffy'?selectedSVG().querySelectorAll('g[data-ear]').length===2&&selectedSVG().querySelector('[data-tail]'):selectedSVG().querySelectorAll('g[data-tentacle]').length===2);
      check(character.name+' has an articulated right arm',selectedSVG().querySelector('[data-arm="right"]')!==null&&selectedSVG().querySelector('.point-finger')!==null);
      for(const action of ['idle','wave','point','cheer','think','oops']){
        document.querySelector('button[data-motion="'+action+'"]').click();
        check(character.name+' supports '+action+' action',selectedSVG().dataset.motion===action&&getComputedStyle(selectedSVG().querySelector('[data-character-body]')).animationName!=='none');
        const animations=selectedSVG().getAnimations({subtree:true});
        for(const animation of animations){animation.pause();animation.currentTime=animation.effect.getTiming().duration*.4;}
        check(character.name+' '+action+' has a posed body at its acting beat',getComputedStyle(selectedSVG().querySelector('[data-character-body]')).transform!=='none');
        const exported=app.animatedSVG(character.id,action);
        check(character.name+' '+action+' exports valid standalone motion',!new DOMParser().parseFromString(exported,'image/svg+xml').querySelector('parsererror')&&exported.includes('data-motion="'+action+'"')&&!exported.includes('var(--skin'));
      }
      app.setMotion('still');
      geometry.push([...selectedSVG().querySelectorAll('path')].map(path=>path.getAttribute('d')).join('|'));
    }
    check('Every character has distinct geometry',new Set(geometry).size===app.characters.length);
    app.selectCharacter('nubi',false);
    const original={...app.palettes.nubi};
    for(const [role,value]of [['skin','#B65DCA'],['outfit','#32847A'],['accent','#E8B36A']]){
      document.getElementById(role).value=value;fire(role,'input');fire(role,'change');
      check(role+' picker updates the actual SVG',getComputedStyle(selectedSVG()).getPropertyValue('--'+role).trim().toUpperCase()===value);
      check(role+' picker updates the hex field',document.getElementById(role+'-hex').value===value);
    }
    const lightBefore=getComputedStyle(selectedSVG()).getPropertyValue('--skin-light').trim();
    document.getElementById('skin-hex').value='#4A92CE';fire('skin-hex','input');fire('skin-hex','change');
    check('Hex field changes the picker and SVG',document.getElementById('skin').value.toUpperCase()==='#4A92CE'&&app.palettes.nubi.skin==='#4A92CE');
    check('Highlight tones follow the selected colour',getComputedStyle(selectedSVG()).getPropertyValue('--skin-light').trim()!==lightBefore);
    document.getElementById('skin-hex').value='broken';fire('skin-hex','input');
    check('Invalid hex is rejected and explained',document.getElementById('skin-hex').getAttribute('aria-invalid')==='true'&&document.getElementById('skin-error').textContent.length>0&&app.palettes.nubi.skin==='#4A92CE');
    document.getElementById('skin-hex').value='#4A92CE';fire('skin-hex','input');
    document.querySelector('[data-character="zip"]').click();document.querySelector('[data-character="nubi"]').click();
    check('Character switching preserves colour changes',document.getElementById('skin').value.toUpperCase()==='#4A92CE');
    document.getElementById('shadow').checked=false;fire('shadow','change');
    check('Ground shadow toggle updates live SVG',getComputedStyle(selectedSVG()).getPropertyValue('--ground-opacity').trim()==='0');
    const exported=app.standaloneSVG();const parsed=new DOMParser().parseFromString(exported,'image/svg+xml');
    check('Export is valid standalone SVG',!parsed.querySelector('parsererror'));
    check('Export has resolved colours, no CSS variable dependencies',!exported.includes('var(--')&&exported.includes('#4A92CE'));
    check('Shadow preference is baked into the export',parsed.querySelector('[data-ground-shadow]').getAttribute('style')==='opacity:0');
    const png=await app.rasterBlob(exported);
    check('PNG export returns a real PNG blob',png.type==='image/png'&&png.size>50000);
    const bitmap=await createImageBitmap(png);check('PNG export is 1536 square',bitmap.width===1536&&bitmap.height===1536);
    const canvas=document.createElement('canvas');canvas.width=1536;canvas.height=1536;const context=canvas.getContext('2d');context.drawImage(bitmap,0,0);
    check('PNG retains a transparent corner',context.getImageData(0,0,1,1).data[3]===0);
    check('PNG contains visible rendered character artwork',context.getImageData(768,768,1,1).data[3]===255);bitmap.close();
    document.getElementById('backdrop').value='dark';fire('backdrop','change');
    check('Background control changes the preview',document.getElementById('stage').dataset.backdrop==='dark');
    document.getElementById('apply-all').click();check('Apply palette to all changes all ten characters',app.characters.every(c=>app.palettes[c.id].skin==='#4A92CE'));
    const downloads=[];const originalClick=HTMLAnchorElement.prototype.click;
    HTMLAnchorElement.prototype.click=function(){downloads.push({name:this.download,url:this.href});};
    document.getElementById('export-svg').click();
    check('SVG download button produces a named Blob download',downloads.some(d=>d.name==='nubi-custom.svg'&&d.url.startsWith('blob:')));
    document.querySelector('button[data-motion="wave"]').click();
    document.getElementById('export-animation').click();
    check('Animation button exports the chosen motion',downloads.some(d=>d.name==='nubi-wave.svg'&&d.url.startsWith('blob:')));
    HTMLAnchorElement.prototype.click=originalClick;
    for(const character of app.characters){app.selectCharacter(character.id,false);document.getElementById('reset').click();check(character.name+' reset restores default palette',app.palettes[character.id].skin===character.skin&&app.palettes[character.id].outfit===character.outfit&&app.palettes[character.id].accent===character.accent);}
    app.selectCharacter('nubi',false);document.getElementById('shadow').checked=true;fire('shadow','change');document.getElementById('backdrop').value='light';fire('backdrop','change');
    check('No document horizontal overflow',document.documentElement.scrollWidth<=window.innerWidth);
    check('Main controls have touch-size targets',document.getElementById('export-svg').getBoundingClientRect().height>=44&&document.getElementById('export-png').getBoundingClientRect().height>=44);
    app.setMotion('wave');check('Wave action starts a smooth hand animation',document.getElementById('stage').dataset.motion==='wave'&&getComputedStyle(selectedSVG().querySelector('[data-wave-hand]')).animationName==='hand-wave');
    app.setMotion('point');check('Point action reveals the pointing hand',getComputedStyle(selectedSVG().querySelector('.point-finger')).opacity==='1');
    app.setMotion('cheer');check('Cheer action animates the character body',getComputedStyle(selectedSVG().querySelector('[data-character-body]')).animationName==='victory-hop');
    app.setMotion('still');check('Still action stops the character animations',getComputedStyle(selectedSVG().querySelector('[data-arm="right"]')).animationName==='none');
    const animation=app.animatedSVG('nubi','wave');check('Animated export is standalone with the selected motion',animation.includes('data-motion="wave"')&&animation.includes('@keyframes hand-wave')&&!animation.includes('var(--skin'));
    app.selectCharacter('fluffy',false);app.setMotion('point');
    for(const animation of selectedSVG().getAnimations({subtree:true})){animation.pause();animation.currentTime=1800;}
    check('Fluffy points with a soft connected foreleg and paw',getComputedStyle(selectedSVG().querySelector('[data-arm=right]')).transform!=='none'&&getComputedStyle(selectedSVG().querySelector('[data-wrist=right]')).transform!=='none'&&getComputedStyle(selectedSVG().querySelector('.fluffy-point')).opacity==='1');
    check('Pointing preserves Fluffy\'s other hand',getComputedStyle(selectedSVG().querySelector('[data-arm=left] .fluffy-palm')).opacity==='1');
    app.setMotion('cheer');for(const animation of selectedSVG().getAnimations({subtree:true})){animation.pause();animation.currentTime=1200;}
    check('Fluffy celebrates with a different facial drawing',getComputedStyle(selectedSVG().querySelector('[data-expression=happy]')).opacity==='1'&&getComputedStyle(selectedSVG().querySelector('[data-expression=open]')).opacity==='0');
    app.setMotion('oops');for(const animation of selectedSVG().getAnimations({subtree:true})){animation.pause();animation.currentTime=1100;}
    check('Fluffy reacts to mistakes with a surprised mouth',getComputedStyle(selectedSVG().querySelector('[data-mouth-cel=oh]')).opacity==='1');
    document.getElementById('pause-motion').click();check('Pause control pauses the actor',selectedSVG().dataset.paused==='true'&&document.getElementById('pause-motion').textContent==='Play');
    document.getElementById('replay-motion').click();check('Replay resets the acting timeline',selectedSVG().getAnimations({subtree:true}).every(animation=>animation.currentTime<150)&&document.getElementById('pause-motion').textContent==='Pause');
    app.setMotion('still');check('Still has no running actor animations',selectedSVG().getAnimations({subtree:true}).length===0&&document.getElementById('pause-motion').disabled);
    document.getElementById('status').textContent='Functional checks passed.';
    const output=document.createElement('pre');output.id='test-results';output.hidden=true;output.textContent=JSON.stringify({pass:true,checks:results.length,results});document.body.append(output);
  }catch(error){const output=document.createElement('pre');output.id='test-results';output.textContent=JSON.stringify({pass:false,error:error.message,checks:results.length,results});document.body.append(output);}
})();
