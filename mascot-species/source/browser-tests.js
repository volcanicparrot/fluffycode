/* Browser-level functional checks for the offline colour editor.
   Injected only by the local verification script, never shipped in customizer.html. */
(async function(){
  const results=[];
  const app=window.mascotStudio;
  const check=(name,condition)=>{results.push({name,pass:Boolean(condition)});if(!condition)throw new Error(name);};
  const fire=(id,event)=>document.getElementById(id).dispatchEvent(new Event(event,{bubbles:true}));
  const selectedSVG=()=>document.getElementById('stage').querySelector('svg');
  try{
    check('Ten characters are available',app.characters.length===10);
    check('Ten labelled selection buttons',document.querySelectorAll('[data-character]').length===10);
    check('Generated studio starts without a template or startup error',document.documentElement.dataset.studioTemplate==='false'&&document.getElementById('startup-notice').hidden);
    await Promise.all([...document.querySelectorAll('#characters img')].map(image=>image.decode()));
    check('All ten character thumbnails are visible images',[...document.querySelectorAll('#characters img')].every(image=>image.naturalWidth>0&&image.naturalHeight>0));
    const geometry=[];
    for(const character of app.characters){
      document.querySelector('[data-character="'+character.id+'"]').click();
      check(character.name+' selection renders correct title',document.getElementById('character-name').textContent===character.name&&selectedSVG().querySelector('title').textContent.startsWith(character.name+','));
      check(character.name+' has exactly two tentacle groups',selectedSVG().querySelectorAll('g[data-tentacle]').length===2);
      check(character.name+' has an articulated right arm',selectedSVG().querySelector('[data-arm="right"]')!==null&&selectedSVG().querySelector('.point-finger')!==null);
      for(const action of ['wave','point','cheer']){
        document.querySelector('button[data-motion="'+action+'"]').click();
        check(character.name+' supports '+action+' action',selectedSVG().dataset.motion===action&&getComputedStyle(selectedSVG().querySelector(action==='point'?'.point-arm':'.wave-arm')).opacity==='1');
      }
      app.setMotion('still');
      geometry.push([...selectedSVG().querySelectorAll('path')].map(path=>path.getAttribute('d')).join('|'));
    }
    check('Ten distinct geometry/pose combinations',new Set(geometry).size===10);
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
    app.setMotion('cheer');check('Cheer action animates the character body',getComputedStyle(selectedSVG().querySelector('[data-character-body], [data-body-plan], [id$="-head"]')).animationName==='cheer-bounce');
    app.setMotion('still');check('Still action stops the character animations',getComputedStyle(selectedSVG().querySelector('[data-arm="right"]')).animationName==='none');
    const animation=app.animatedSVG('nubi','wave');check('Animated export is standalone with the selected motion',animation.includes('data-motion="wave"')&&animation.includes('@keyframes hand-wave')&&!animation.includes('var(--skin'));
    document.getElementById('status').textContent='Functional checks passed.';
    const output=document.createElement('pre');output.id='test-results';output.hidden=true;output.textContent=JSON.stringify({pass:true,checks:results.length,results});document.body.append(output);
  }catch(error){const output=document.createElement('pre');output.id='test-results';output.textContent=JSON.stringify({pass:false,error:error.message,checks:results.length,results});document.body.append(output);}
})();
