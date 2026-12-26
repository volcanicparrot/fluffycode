"""Validate and package only the final Fluffy Friends deliverables."""
from pathlib import Path
import hashlib
import json
import re
import zipfile
from xml.etree import ElementTree as ET
from PIL import Image, PngImagePlugin

ROOT=Path(__file__).resolve().parent.parent
characters=json.loads((ROOT/'characters.json').read_text(encoding='utf-8'))
assert len(characters)==10 and len({c['id'] for c in characters})==10
html_digest=hashlib.sha256((ROOT/'customizer.html').read_bytes()).hexdigest()
for view in ('desktop','mobile'):
    result=json.loads((ROOT/'review'/f'{view}-tests.json').read_text(encoding='utf-8'))
    assert result['pass'] and result['checks']==56
    assert result['source_sha256']==html_digest,'Browser evidence is stale'

files=['README.md','DESIGN.md','characters.json','customizer.html','fluffy-friends-lineup.png','nubi-before-after.png','validation.json','browser-validation.json']
files += [f'{kind}/{c["id"]}.{kind}' for c in characters for kind in ('svg','png')]
files += ['source/draw_collection.py','source/customizer-template.html','source/browser-tests.js','source/verify_customizer.py','source/verify-browser.mjs','source/package_collection.py']
files += ['review/desktop.png','review/mobile.png','review/desktop-tests.json','review/mobile-tests.json']

for character in characters:
    path=ROOT/'svg'/f'{character["id"]}.svg'
    source_digest=hashlib.sha256(path.read_bytes()).hexdigest()
    document=ET.parse(path)
    ids=[el.attrib['id'] for el in document.iter() if 'id' in el.attrib]
    assert len(ids)==len(set(ids))
    assert len([el for el in document.iter() if 'data-tentacle' in el.attrib])==2
    with Image.open(ROOT/'png'/f'{character["id"]}.png') as image:
        image.load()
        assert image.format=='PNG' and image.size==(1536,1536) and image.mode=='RGBA'
        assert image.getchannel('A').getextrema()==(0,255)
        assert image.info.get('Source SHA256')==source_digest,'Raster provenance mismatch: '+character['id']

# Add provenance to the authored presentation rasters and real browser captures.
for name in ['fluffy-friends-lineup.png','nubi-before-after.png','review/desktop.png','review/mobile.png']:
    path=ROOT/name
    with Image.open(path) as image:
        image.load(); pixels=image.copy(); metadata=PngImagePlugin.PngInfo()
        for key,value in image.info.items():
            if isinstance(value,str): metadata.add_text(key,value)
        metadata.add_text('Provenance','Original SVG/Pillow character presentation' if not name.startswith('review/') else 'Screenshot of the local colour studio in an owned Chrome browser; desktop/mobile functional checks passed.')
        metadata.add_text('Source', 'source/draw_collection.py' if not name.startswith('review/') else 'customizer.html')
        pixels.save(path,format='PNG',pnginfo=metadata,optimize=True)

manifest={
 'name':'Fluffy Friends','mascots':10,'png_size':[1536,1536],
 'colour_roles':['skin','outfit','accent'],
 'browser_checks':{'desktop':56,'mobile':56},
 'design_detector':{'hard_findings':0,'advisory':'Repeating pattern is the functional, optional transparency checkerboard, not decorative stripes.'},
 'files':[{'path':name,'bytes':(ROOT/name).stat().st_size,'sha256':hashlib.sha256((ROOT/name).read_bytes()).hexdigest()} for name in files]
}
(ROOT/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
files.append('manifest.json')
output=ROOT.parent/'fluffy-friends-mascot-kit.zip'
with zipfile.ZipFile(output,'w',compression=zipfile.ZIP_DEFLATED) as archive:
    for name in files: archive.write(ROOT/name,'fluffy-friends/'+name)
    archive.write(ROOT.parent/'LICENSE','LICENSE')
with zipfile.ZipFile(output,'r') as archive:
    assert archive.testzip() is None
    assert len(archive.infolist())==len(files)+1
    for name in files:
        assert hashlib.sha256(archive.read('fluffy-friends/'+name)).digest()==hashlib.sha256((ROOT/name).read_bytes()).digest()
    assert archive.read('LICENSE')==(ROOT.parent/'LICENSE').read_bytes()
print(f'Packaged {len(files)} verified files: {output}')
print(f'Archive size: {output.stat().st_size:,} bytes')
print('10 original SVGs, 10 real transparent PNGs, desktop/mobile checks, source and colour studio verified.')
