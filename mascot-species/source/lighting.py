"""Shared lighting and raster tools only: no shared character anatomy."""
from pathlib import Path
import hashlib
import subprocess
import tempfile
from PIL import Image, ImageFont, PngImagePlugin


def mix(value,target,ratio):
    return '#'+''.join(f'{round(int(value[i:i+2],16)+(int(target[i:i+2],16)-int(value[i:i+2],16))*ratio):02X}' for i in (1,3,5))


def palette(item):
    values={}
    for role in ('skin','outfit','accent'):
        values[role]=item[role]
        for suffix,target,amount in [('hi','#FFFFFF',.70),('light','#FFFFFF',.32),('mid','#4E4266',.18),('dark','#302544',.45),('deep','#21192E',.67)]: values[role+'-'+suffix]=mix(item[role],target,amount)
    values['ground-opacity']='1'
    return values


def path(d,fill='none',stroke=None,width=2,extra=''):
    line=f' stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"' if stroke else ''
    return f'<path d="{d}" fill="{fill}"{line} {extra}/>'


def ellipse(x,y,rx,ry,fill,extra=''):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" {extra}/>'


def defs():
    content=''
    for role in ('skin','outfit','accent'):
        content+=f'<radialGradient id="{role}" cx="28%" cy="18%" r="83%" fx="26%" fy="16%"><stop stop-color="var(--{role}-hi)"/><stop offset=".23" stop-color="var(--{role}-light)"/><stop offset=".48" stop-color="var(--{role})"/><stop offset=".72" stop-color="var(--{role}-mid)"/><stop offset=".94" stop-color="var(--{role}-dark)"/><stop offset="1" stop-color="var(--{role}-deep)"/></radialGradient>'
        content+=f'<linearGradient id="{role}-tube" x1="0" y1="0" x2="1" y2=".6"><stop stop-color="var(--{role}-light)"/><stop offset=".45" stop-color="var(--{role})"/><stop offset="1" stop-color="var(--{role}-dark)"/></linearGradient>'
    content+='''<radialGradient id="eye-white" cx="32%" cy="20%" r="85%"><stop stop-color="#FFFFFF"/><stop offset=".5" stop-color="#FFF9F2"/><stop offset=".82" stop-color="#DFD6DD"/><stop offset="1" stop-color="#A89AAE"/></radialGradient>
    <radialGradient id="pupil" cx="38%" cy="22%" r="85%"><stop stop-color="#7C6C8A"/><stop offset=".36" stop-color="#362A43"/><stop offset=".83" stop-color="#21182C"/><stop offset="1" stop-color="#514363"/></radialGradient>
    <radialGradient id="blush"><stop stop-color="#F8B5BF" stop-opacity=".80"/><stop offset=".6" stop-color="#EF98B0" stop-opacity=".4"/><stop offset="1" stop-color="#EB8DA5" stop-opacity="0"/></radialGradient>
    <radialGradient id="white-soft"><stop stop-color="#FFFFFF" stop-opacity=".78"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></radialGradient>
    <radialGradient id="ground"><stop stop-color="#38264C" stop-opacity=".3"/><stop offset=".55" stop-color="#38264C" stop-opacity=".10"/><stop offset="1" stop-color="#38264C" stop-opacity="0"/></radialGradient>
    <linearGradient id="mouth" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#31233D"/><stop offset="1" stop-color="#75445E"/></linearGradient>
    <linearGradient id="tongue" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#FFD1CE"/><stop offset="1" stop-color="#D9769D"/></linearGradient>
    <filter id="cast" x="-30%" y="-30%" width="160%" height="180%" color-interpolation-filters="sRGB"><feDropShadow dx="4" dy="7" stdDeviation="4" flood-color="#352342" flood-opacity=".23"/></filter>
    <filter id="small-shadow" x="-40%" y="-40%" width="180%" height="180%" color-interpolation-filters="sRGB"><feDropShadow dx="2" dy="3" stdDeviation="2" flood-color="#37223F" flood-opacity=".27"/></filter>
    <filter id="soft" x="-50%" y="-60%" width="200%" height="220%"><feGaussianBlur stdDeviation="4"/></filter>
    <filter id="micro" x="-35%" y="-35%" width="170%" height="170%"><feGaussianBlur stdDeviation="1.5"/></filter>'''
    return '<defs>'+content+'</defs>'


def puff(d,role='skin',extra=''):
    return path(d,f'url(#{role})',f'var(--{role}-dark)',.8,'filter="url(#cast)" '+extra)


def volume(d,box,role='skin',id='form'):
    x,y,w,h=box
    return f'<clipPath id="{id}-clip">{path(d,"#fff")}</clipPath>'+puff(d,role)+f'<g clip-path="url(#{id}-clip)">'+ellipse(x+w*.3,y+h*.17,w*.32,h*.20,'url(#white-soft)','opacity=".58"')+path(d,'none',f'var(--{role}-deep)',w*.07,'transform="translate(8 10)" opacity=".13" filter="url(#soft)"')+'</g>'


def curve(d,width,role='skin',id='curve',tentacle=None):
    marker=f' data-tentacle="{tentacle}"' if tentacle else ''
    return f'<g id="{id}"{marker}><mask id="{id}-mask" maskUnits="userSpaceOnUse" x="0" y="0" width="640" height="640">{path(d,"none","#fff",width)}</mask><g mask="url(#{id}-mask)">'+path(d,'none',f'url(#{role}-tube)',width)+path(d,'none',f'var(--{role}-deep)',width*.35,'transform="translate(5 4)" opacity=".55" filter="url(#soft)"')+path(d,'none','#fff',width*.2,'transform="translate(-4 -4)" opacity=".6" filter="url(#soft)"')+'</g></g>'


def eye(x,y,rx,ry,look=(0,4),closed=False,wink=False):
    if closed or wink:
        return path(f'M{x-rx+3} {y} Q{x} {y+ry*.65} {x+rx-3} {y}','none','var(--skin-deep)',4,'filter="url(#small-shadow)"')
    px=x+look[0]; py=y+look[1]
    return ellipse(x+2,y+3,rx+3,ry+3,'var(--skin-deep)','opacity=".2" filter="url(#soft)"')+ellipse(x,y,rx,ry,'url(#eye-white)','filter="url(#small-shadow)"')+ellipse(px,py,rx*.65,ry*.7,'url(#pupil)')+ellipse(px-rx*.22,py-ry*.25,rx*.22,ry*.20,'#FFFFFF')+ellipse(px+rx*.29,py+ry*.20,rx*.09,rx*.09,'#FFFFFF','opacity=".85"')


def grin(x,y,w=36,h=25,id='smile'):
    d=f'M{x-w/2} {y} Q{x} {y+h*.4} {x+w/2} {y-2} Q{x+w*.35} {y+h} {x} {y+h} Q{x-w*.35} {y+h} {x-w/2} {y}Z'
    return f'<clipPath id="{id}-clip">{path(d,"#fff")}</clipPath>'+path(d,'url(#mouth)','var(--skin-dark)',1)+f'<g clip-path="url(#{id}-clip)">'+ellipse(x+2,y+h,w*.36,h*.35,'url(#tongue)')+'</g>'


def font(size,bold=False):
    return ImageFont.truetype('C:/Windows/Fonts/72-Bold.ttf' if bold else 'C:/Windows/Fonts/72-Regular.ttf',size)


def render(source,destination,size=1536):
    chrome=Path(r'C:\Program Files\Google\Chrome\Application\chrome.exe')
    if not chrome.is_file(): raise RuntimeError('Local Chrome unavailable; no automatic installation.')
    with tempfile.TemporaryDirectory(prefix='fluffy-species-render-') as tmp:
        tmp=Path(tmp).resolve(); document=tmp/'render.html'
        document.write_text(f'<!doctype html><meta charset="utf-8"><style>html,body{{margin:0;background:transparent;overflow:hidden}}svg{{display:block;width:{size}px;height:{size}px}}</style>'+source.read_text(encoding='utf-8'),encoding='utf-8')
        command=[str(chrome),'--headless=new','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--default-background-color=00000000','--disable-background-networking','--disable-extensions','--disable-sync','--no-first-run','--no-default-browser-check',f'--user-data-dir={tmp/"profile"}',f'--window-size={size},{size}',f'--screenshot={destination}',document.as_uri()]
        with (tmp/'log.txt').open('wb') as log: result=subprocess.run(command,stdout=log,stderr=log,timeout=75)
        if result.returncode: raise RuntimeError((tmp/'log.txt').read_text(errors='replace'))
    with Image.open(destination) as image:
        image=image.convert('RGBA'); image.load(); metadata=PngImagePlugin.PngInfo()
        metadata.add_text('Artwork','Original hand-authored species anatomy, dimensional lighting, and local Chrome rasterization.')
        metadata.add_text('Source SHA256',hashlib.sha256(source.read_bytes()).hexdigest())
        image.save(destination,format='PNG',pnginfo=metadata,optimize=True)
