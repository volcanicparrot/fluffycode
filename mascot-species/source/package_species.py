"""Verify and package only the independent-body-plan mascot collection."""
from pathlib import Path
import hashlib
import json
import tempfile
import sys
import zipfile
from xml.etree import ElementTree as ET
from PIL import Image
import draw_species as drawing
from build_animations import animated_vector, ACTIONS

ROOT=Path(__file__).resolve().parent.parent
characters=json.loads((ROOT/'characters.json').read_text(encoding='utf-8'))
assert characters==drawing.FAMILY and characters[0]['id']=='fluffy'
for character in characters:
    identifier=character['id']
    vector=ROOT/'svg'/(identifier+'.svg')
    assert vector.read_text(encoding='utf-8')==drawing.mascot(character),identifier
    with Image.open(ROOT/'png'/(identifier+'.png')) as image:
        image.load()
        assert image.format=='PNG' and image.size==(1536,1536) and image.mode=='RGBA'
        assert image.getchannel('A').getextrema()==(0,255)
        assert image.info['Source SHA256']==hashlib.sha256(vector.read_bytes()).hexdigest()
    svg=ET.parse(vector).getroot()
    head_hook='data-ear' if identifier=='fluffy' else 'data-tentacle'
    assert sum(element.attrib.get(head_hook) is not None for element in svg.iter())==2,identifier
    assert sum(element.attrib.get('data-arm')=='right' for element in svg.iter())==1,identifier
    assert sum('point-finger' in element.attrib.get('class','') for element in svg.iter())==1,identifier
html_hash=hashlib.sha256((ROOT/'customizer.html').read_bytes()).hexdigest()
motion_css=(ROOT/'source'/'motion.css').read_text(encoding='utf-8')
for character in characters:
    source=(ROOT/'svg'/f'{character["id"]}.svg').read_text(encoding='utf-8')
    for action in ACTIONS:
        exported=ROOT/'animations'/f'{character["id"]}-{action}.svg'
        assert exported.read_text(encoding='utf-8')==animated_vector(source,motion_css,action),exported
        ET.parse(exported)
motion=json.loads((ROOT/'review'/'motion-validation.json').read_text(encoding='utf-8'))
assert motion['source_sha256']==html_hash
assert motion['motion_css_sha256']==hashlib.sha256((ROOT/'source'/'motion.css').read_bytes()).hexdigest()
assert {clip['name'] for clip in motion['clips']}=={'fluffy-'+action for action in ACTIONS}|{'mimi-wave','zip-cheer','dot-cheer'}
for clip in motion['clips']:
    assert clip['fps']==60 and clip['frames']==round(clip['duration_ms']*60/1000)
    assert clip['sha256']==hashlib.sha256((ROOT/'review'/(clip['name']+'-60fps.png')).read_bytes()).hexdigest()
for viewport in ('desktop','mobile'):
    report=json.loads((ROOT/'review'/(viewport+'-tests.json')).read_text(encoding='utf-8'))
    assert report['pass'] and report['checks']==len(report['results']) and report['checks']>=280 and all(check['pass'] for check in report['results']) and report['source_sha256']==html_hash and report['reduced_motion_pass'] and not report['uncaught_errors']
startup=json.loads((ROOT/'review'/'startup-tests.json').read_text(encoding='utf-8'))
assert startup['pass'] and all(scenario['pass'] for scenario in startup['scenarios'])
assert startup['source_sha256']==html_hash and startup['template_sha256']==hashlib.sha256((ROOT/'source'/'customizer-template.html').read_bytes()).hexdigest()
files=['README.md','DESIGN.md','characters.json','customizer.html','new-species-lineup.png','silhouette-comparison.png','asset-validation.json','browser-validation.json']
files += [kind+'/'+character['id']+'.'+kind for character in characters for kind in ('svg','png')]
files += ['source/draw_species.py','source/fluffy.py','source/lighting.py','source/customizer-template.html','source/browser-tests.js','source/verify-browser.mjs','source/verify_customizer.py','source/package_species.py','source/compose_fluffy_review.py']
files += ['review/desktop.png','review/mobile.png','review/desktop-tests.json','review/mobile-tests.json']
files += ['review/nubi-wave.png','review/nubi-point.png']
files += ['source/motion.css','source/build_animations.py','source/assemble_motion.py']
files += ['animations/actions.json']+['animations/'+character['id']+'-'+action+'.svg' for character in characters for action in ACTIONS]
files += ['review/action-poses.png','review/motion-validation.json','review/startup-tests.json','review/meet-fluffy.png','review/fluffy-expressions.png','review/fluffy-motion-beats.png']
files += ['review/'+clip['name']+'-60fps.png' for clip in motion['clips']]
files += ['review/fluffy-'+action+'-pose.png' for action in ACTIONS]
assert len(files)==len(set(files))
manifest={'revision':'fluffy-flagship-and-character-acting','flagship':'fluffy','mascots':len(characters),'animated_variants':len(characters)*len(ACTIONS),'review_sample_rate_fps':60,'png_dimensions':[1536,1536],'browser_checks_per_viewport':report['checks'],'startup_scenarios':len(startup['scenarios']),'files':[{'path':name,'sha256':hashlib.sha256((ROOT/name).read_bytes()).hexdigest()} for name in files]}
(ROOT/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
files.append('manifest.json')
output=ROOT.parent/'new-species-mascot-kit.zip'
with tempfile.NamedTemporaryFile(prefix='new-species-mascot-kit-',suffix='.zip',dir=ROOT.parent,delete=False) as temporary:
    temporary_path=Path(temporary.name)
try:
    with zipfile.ZipFile(temporary_path,'w',compression=zipfile.ZIP_DEFLATED) as archive:
        for name in files:archive.write(ROOT/name,'mascot-species/'+name)
    with zipfile.ZipFile(temporary_path) as archive:
        assert archive.testzip() is None and len(archive.infolist())==len(files)
        for name in files:assert hashlib.sha256(archive.read('mascot-species/'+name)).digest()==hashlib.sha256((ROOT/name).read_bytes()).digest()
    temporary_path.replace(output)
finally:
    if temporary_path.exists():temporary_path.unlink()
print('Packaged '+str(len(files))+' verified files: '+str(output))
print('Archive size: '+format(output.stat().st_size,',')+' bytes')
print('Fluffy and ten friends match their generated art. Character acting, colour, and export checks pass.')
