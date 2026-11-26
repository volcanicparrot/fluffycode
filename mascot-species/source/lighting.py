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
        for suffix,target,amount in [('hi','#FFFFFF',.26),('light','#FFFFFF',.15),('mid','#302544',.05),('dark','#302544',.16),('deep','#21192E',.28)]: values[role+'-'+suffix]=mix(item[role],target,amount)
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
        content+=f'<linearGradient id="{role}" x1="0" y1="0" x2=".22" y2="1"><stop stop-color="var(--{role}-light)"/><stop offset=".38" stop-color="var(--{role})"/><stop offset=".8" stop-color="var(--{role})"/><stop offset="1" stop-color="var(--{role}-dark)"/></linearGradient>'
        content+=f'<linearGradient id="{role}-tube" x1="0" y1="0" x2="1" y2=".6"><stop stop-color="var(--{role}-light)"/><stop offset=".5" stop-color="var(--{role})"/><stop offset="1" stop-color="var(--{role}-dark)"/></linearGradient>'
    content+='''<linearGradient id="eye-white" x1="0" y1="0" x2=".15" y2="1"><stop stop-color="#FFFFFF"/><stop offset=".8" stop-color="#FFFFFF"/><stop offset="1" stop-color="#F0EAF0"/></linearGradient>
    <radialGradient id="pupil"><stop stop-color="#34283E"/><stop offset="1" stop-color="#21182C"/></radialGradient>
    <radialGradient id="blush"><stop stop-color="#F8B5BF" stop-opacity=".80"/><stop offset=".6" stop-color="#EF98B0" stop-opacity=".4"/><stop offset="1" stop-color="#EB8DA5" stop-opacity="0"/></radialGradient>
    <radialGradient id="white-soft"><stop stop-color="#FFFFFF" stop-opacity=".38"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></radialGradient>
    <radialGradient id="ground"><stop stop-color="#38264C" stop-opacity=".16"/><stop offset=".55" stop-color="#38264C" stop-opacity=".06"/><stop offset="1" stop-color="#38264C" stop-opacity="0"/></radialGradient>
    <linearGradient id="mouth" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#31233D"/><stop offset="1" stop-color="#75445E"/></linearGradient>
    <linearGradient id="tongue" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#FFD1CE"/><stop offset="1" stop-color="#D9769D"/></linearGradient>
    <filter id="cast" x="-30%" y="-30%" width="160%" height="180%" color-interpolation-filters="sRGB"><feDropShadow dx="0" dy="2" stdDeviation="1.5" flood-color="#352342" flood-opacity=".10"/></filter>
    <filter id="small-shadow" x="-40%" y="-40%" width="180%" height="180%" color-interpolation-filters="sRGB"><feDropShadow dx="0" dy="1" stdDeviation=".8" flood-color="#37223F" flood-opacity=".12"/></filter>
    <filter id="soft" x="-50%" y="-60%" width="200%" height="220%"><feGaussianBlur stdDeviation="1.5"/></filter>
    <filter id="micro" x="-35%" y="-35%" width="170%" height="170%"><feGaussianBlur stdDeviation=".8"/></filter>'''
    return '<defs>'+content+'</defs>'


def puff(d,role='skin',extra=''):
    return path(d,f'var(--{role})',f'var(--{role}-dark)',2.4,extra)


def volume(d,box,role='skin',id='form'):
    x,y,w,h=box
    shadow=path(f'M{x-10} {y+h*.86} Q{x+w*.48} {y+h*1.08} {x+w+10} {y+h*.78} V{y+h+20} H{x-10}Z',f'var(--{role}-dark)',extra='opacity=".65"')
    return f'<clipPath id="{id}-clip">{path(d,"#fff")}</clipPath>'+puff(d,role)+f'<g clip-path="url(#{id}-clip)">{shadow}</g>'


def curve(d,width,role='skin',id='curve',tentacle=None):
    marker=f' data-tentacle="{tentacle}"' if tentacle else ''
    return f'<g id="{id}"{marker}>'+path(d,'none',f'var(--{role}-dark)',width+3)+path(d,'none',f'var(--{role})',width)+'</g>'


def eye(x,y,rx,ry,look=(0,4),closed=False,wink=False):
    if closed or wink:
        return f'<g data-closed-eye="true" style="transform-origin:{x}px {y}px">'+path(f'M{x-rx+3} {y} Q{x} {y+ry*.65} {x+rx-3} {y}','none','var(--skin-deep)',4)+'</g>'
    px=x+look[0]; py=y+look[1]
    return f'<g data-eye="true" style="transform-origin:{x}px {y}px">'+ellipse(x,y,rx,ry,'url(#eye-white)','stroke="var(--skin-deep)" stroke-width="2"')+'<g data-pupil="true">'+ellipse(px,py,rx*.65,ry*.7,'url(#pupil)')+ellipse(px-rx*.22,py-ry*.25,rx*.22,ry*.20,'#FFFFFF')+ellipse(px+rx*.29,py+ry*.20,rx*.09,rx*.09,'#FFFFFF','opacity=".85"')+'</g></g>'


def grin(x,y,w=36,h=25,id='smile'):
    d=f'M{x-w/2} {y} Q{x} {y+h*.4} {x+w/2} {y-2} Q{x+w*.35} {y+h} {x} {y+h} Q{x-w*.35} {y+h} {x-w/2} {y}Z'
    return f'<g data-mouth="true" style="transform-origin:{x}px {y}px"><clipPath id="{id}-clip">{path(d,"#fff")}</clipPath>'+path(d,'url(#mouth)','var(--skin-dark)',1)+f'<g clip-path="url(#{id}-clip)">'+ellipse(x+2,y+h,w*.36,h*.35,'url(#tongue)')+'</g></g>'


def font(size,bold=False):
    return ImageFont.truetype('C:/Windows/Fonts/72-Bold.ttf' if bold else 'C:/Windows/Fonts/72-Regular.ttf',size)


def render(source,destination,size=1536):
    chrome=Path(r'C:\Program Files\Google\Chrome\Application\chrome.exe')
    if not chrome.is_file(): raise RuntimeError('Local Chrome unavailable; no automatic installation.')
    # Windows may retain a Crashpad metrics handle briefly after Chrome exits.
    # Do not discard a valid render because that temporary profile is locked.
    with tempfile.TemporaryDirectory(prefix='fluffy-species-render-',ignore_cleanup_errors=True) as tmp:
        tmp=Path(tmp).resolve(); document=tmp/'render.html'
        document.write_text(f'<!doctype html><meta charset="utf-8"><style>html,body{{margin:0;background:transparent;overflow:hidden}}svg{{display:block;width:{size}px;height:{size}px}}</style>'+source.read_text(encoding='utf-8'),encoding='utf-8')
        command=[str(chrome),'--headless=new','--disable-gpu','--disable-crash-reporter','--disable-crashpad','--hide-scrollbars','--force-device-scale-factor=1','--default-background-color=00000000','--disable-background-networking','--disable-extensions','--disable-sync','--no-first-run','--no-default-browser-check',f'--user-data-dir={tmp/"profile"}',f'--window-size={size},{size}',f'--screenshot={destination}',document.as_uri()]
        with (tmp/'log.txt').open('wb') as log: result=subprocess.run(command,stdout=log,stderr=log,timeout=75)
        if result.returncode: raise RuntimeError((tmp/'log.txt').read_text(errors='replace'))
    with Image.open(destination) as image:
        image=image.convert('RGBA'); image.load(); metadata=PngImagePlugin.PngInfo()
        metadata.add_text('Artwork','Original hand-authored species anatomy, flat colour with gentle cel-shading, and local Chrome rasterization.')
        metadata.add_text('Source SHA256',hashlib.sha256(source.read_bytes()).hexdigest())
        image.save(destination,format='PNG',pnginfo=metadata,optimize=True)
