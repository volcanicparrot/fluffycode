"""Verify and package only the independent-body-plan mascot collection."""
from pathlib import Path
import hashlib
import json
import sys
import zipfile
from PIL import Image
import draw_species as drawing

ROOT=Path(__file__).resolve().parent.parent
characters=json.loads((ROOT/'characters.json').read_text(encoding='utf-8'))
for character in characters:
    identifier=character['id']
    vector=ROOT/'svg'/(identifier+'.svg')
    assert vector.read_text(encoding='utf-8')==drawing.mascot(character),identifier
    with Image.open(ROOT/'png'/(identifier+'.png')) as image:
        image.load()
        assert image.format=='PNG' and image.size==(1536,1536) and image.mode=='RGBA'
        assert image.getchannel('A').getextrema()==(0,255)
        assert image.info['Source SHA256']==hashlib.sha256(vector.read_bytes()).hexdigest()
assert (ROOT/'svg'/'nubi.svg').read_bytes()==(ROOT.parent/'mascot-collection'/'svg'/'nubi.svg').read_bytes()
html_hash=hashlib.sha256((ROOT/'customizer.html').read_bytes()).hexdigest()
for viewport in ('desktop','mobile'):
    report=json.loads((ROOT/'review'/(viewport+'-tests.json')).read_text(encoding='utf-8'))
    assert report['pass'] and report['checks']==56 and report['source_sha256']==html_hash
files=['README.md','characters.json','customizer.html','new-species-lineup.png','silhouette-comparison.png','asset-validation.json','browser-validation.json']
files += [kind+'/'+character['id']+'.'+kind for character in characters for kind in ('svg','png')]
files += ['source/draw_species.py','source/lighting.py','source/customizer-template.html','source/browser-tests.js','source/verify-browser.mjs','source/verify_customizer.py','source/package_species.py']
files += ['review/desktop.png','review/mobile.png','review/desktop-tests.json','review/mobile-tests.json']
manifest={'revision':'independent-body-plans','mascots':10,'nubi_preserved':True,'png_dimensions':[1536,1536],'browser_checks_per_viewport':56,'files':[{'path':name,'sha256':hashlib.sha256((ROOT/name).read_bytes()).hexdigest()} for name in files]}
(ROOT/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
files.append('manifest.json')
output=ROOT.parent/'new-species-mascot-kit.zip'
with zipfile.ZipFile(output,'x',compression=zipfile.ZIP_DEFLATED) as archive:
    for name in files:archive.write(ROOT/name,'mascot-species/'+name)
with zipfile.ZipFile(output) as archive:
    assert archive.testzip() is None and len(archive.infolist())==len(files)
    for name in files:assert hashlib.sha256(archive.read('mascot-species/'+name)).digest()==hashlib.sha256((ROOT/name).read_bytes()).digest()
print('Packaged '+str(len(files))+' verified files: '+str(output))
print('Archive size: '+format(output.stat().st_size,',')+' bytes')
print('Nine independent creature drawings match their SVGs. Nubi is unchanged. Colour and export tests pass.')
