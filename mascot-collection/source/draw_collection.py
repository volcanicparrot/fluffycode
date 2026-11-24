"""Original Fluffy Friends artwork. Every form, pose, and expression is authored here.

This is a 2.5D SVG illustration system, not a Blender render. Local Chrome rasterizes
our paths and shading; no image generation service, stock artwork, or downloads.
"""
from pathlib import Path
import argparse
import hashlib
import html
import json
import re
import subprocess
import tempfile
from xml.etree import ElementTree as ET
from PIL import Image, ImageDraw, ImageFont, PngImagePlugin

ROOT = Path(__file__).resolve().parent.parent
CHROME = Path(r'C:\Program Files\Google\Chrome\Application\chrome.exe')
HEAD = 'M327 189 C266 179 216 196 190 239 C164 281 167 339 192 376 C219 415 274 431 330 427 C388 424 438 406 457 370 C477 332 471 278 450 239 C427 196 382 181 327 189Z'
BODY = 'M275 398 C247 411 234 439 231 477 L231 516 C233 544 269 556 320 556 C372 556 408 543 410 516 L407 477 C405 440 391 413 365 398Z'
FAMILY = [
 {'id':'nubi','name':'Nubi','role':'The welcoming buddy','personality':'Warm, encouraging, and always first to say hello.','pose':'wave','eyes':'happy','tilt':-2,'tentacles':'classic','skin':'#A891E6','outfit':'#65BCA6','accent':'#F2AF83','signature':'A waving mitten and a little coding badge.'},
 {'id':'zip','name':'Zip','role':'The energetic builder','personality':'Fast-moving, fearless, and delighted to try again.','pose':'cheer','eyes':'excited','tilt':-7,'tentacles':'spring','skin':'#EEA07B','outfit':'#539CA9','accent':'#F4CF72','signature':'Raised arms, a springy stance, and a lightning patch.'},
 {'id':'mimi','name':'Mimi','role':'The shy thinker','personality':'Quietly observant, sensitive, and full of good ideas.','pose':'shy','eyes':'shy','tilt':7,'tentacles':'inward','skin':'#8FC9BF','outfit':'#ABA0DA','accent':'#E4AAC2','signature':'Hands held together and a snug little scarf.'},
 {'id':'pip','name':'Pip','role':'The curious explorer','personality':'Asks one more question and follows every interesting clue.','pose':'explore','eyes':'curious','tilt':5,'tentacles':'scout','skin':'#EBC46D','outfit':'#7798BD','accent':'#90CDB9','signature':'A magnifying glass, lifted brow, and a tilted head.'},
 {'id':'bop','name':'Bop','role':'The cheeky joker','personality':'Playful, a little mischievous, and never mean.','pose':'peace','eyes':'wink','tilt':-9,'tentacles':'wonky','skin':'#C59CD8','outfit':'#B5C875','accent':'#EAAF7A','signature':'A wink, tiny tongue, peace sign, and mismatched curls.'},
 {'id':'sage','name':'Sage','role':'The calm mentor','personality':'Patient, thoughtful, and happiest helping someone understand.','pose':'book','eyes':'calm','tilt':1,'tentacles':'calm','skin':'#A1BE96','outfit':'#C9AD89','accent':'#7AA7A3','signature':'Round spectacles, contented eyes, and an open book.'},
 {'id':'nova','name':'Nova','role':'The hopeful dreamer','personality':'Imagines possibilities and celebrates little discoveries.','pose':'star','eyes':'wonder','tilt':-5,'tentacles':'tall','skin':'#91B6DE','outfit':'#B2A1D5','accent':'#ECC977','signature':'Eyes looking up and a squishy star held close.'},
 {'id':'dot','name':'Dot','role':'The little organiser','personality':'Precise, reliable, and proud of a plan that makes sense.','pose':'clipboard','eyes':'focus','tilt':2,'tentacles':'tidy','skin':'#8ABFC4','outfit':'#E6AF80','accent':'#A395CE','signature':'A checklist, level brows, and neat matching curls.'},
 {'id':'lux','name':'Lux','role':'The creative artist','personality':'Expressive, inventive, and always mixing something new.','pose':'artist','eyes':'smile','tilt':-4,'tentacles':'sweep','skin':'#E4B0A5','outfit':'#C68CA9','accent':'#88BBA6','signature':'A soft beret, paint palette, and oversized brush.'},
 {'id':'mochi','name':'Mochi','role':'The sleepy companion','personality':'Gentle, unhurried, and a reminder that breaks are good.','pose':'cuddle','eyes':'sleep','tilt':10,'tentacles':'droop','skin':'#CCB8C4','outfit':'#A6ADD7','accent':'#E2AB92','signature':'Drooping tentacles, closed eyes, and a cuddled pillow.'},
]
TENTACLES = {
 'classic': ['M267 207 C250 174 218 166 212 136 C207 113 220 96 238 102 C255 108 255 130 241 137','M370 207 C390 177 421 164 429 137 C438 111 425 95 408 103 C394 110 394 127 408 133'],
 'spring': ['M263 205 C233 177 196 157 198 129 C201 96 232 96 239 116 C247 139 227 142 223 132','M373 205 C404 173 447 145 438 115 C431 91 405 96 404 114 C403 129 420 133 426 121'],
 'inward': ['M268 205 C252 171 234 148 246 126 C257 106 280 114 279 131 C277 148 260 148 256 138','M372 205 C389 170 407 151 395 128 C384 108 363 114 364 132 C365 147 382 149 385 139'],
 'scout': ['M268 207 C242 181 216 167 217 143 C218 124 237 122 245 137','M369 207 C378 164 401 136 394 104 C389 83 369 80 362 96 C355 113 370 123 379 114'],
 'wonky': ['M269 208 C244 178 203 170 203 141 C204 116 227 110 237 128 C245 143 238 153 225 153','M370 207 C382 177 389 154 386 136 C383 116 402 107 413 122'],
 'calm': ['M270 207 C241 183 215 175 209 151 C205 134 217 120 233 129','M370 207 C399 184 424 177 430 153 C434 136 420 123 405 132'],
 'tall': ['M268 208 C247 173 223 146 225 116 C227 87 251 78 263 94 C275 112 264 128 251 123','M371 207 C396 174 421 145 419 116 C417 88 393 80 381 96 C369 113 381 130 394 122'],
 'tidy': ['M269 207 C251 180 235 163 235 141 C235 122 252 115 262 127 C271 139 263 152 252 149','M371 207 C389 180 405 163 405 141 C405 122 388 115 378 127 C369 139 377 152 388 149'],
 'sweep': ['M266 207 C239 175 203 174 197 147 C190 123 207 110 224 120','M370 207 C397 177 424 158 433 131 C440 109 425 94 410 107'],
 'droop': ['M269 207 C238 183 208 182 190 158 C175 138 157 145 161 162 C165 176 178 175 180 166','M370 207 C401 186 432 188 451 166 C466 148 481 156 475 171 C469 182 457 180 456 171'],
}


def mix(value, target, ratio):
    a = [int(value[i:i+2],16) for i in (1,3,5)]
    b = [int(target[i:i+2],16) for i in (1,3,5)]
    return '#' + ''.join(f'{round(x+(y-x)*ratio):02X}' for x,y in zip(a,b))


def palette(item):
    values = {}
    for role in ('skin','outfit','accent'):
        value = item[role]
        values[role] = value
        for suffix, target, amount in [('hi','#FFFFFF',.70),('light','#FFFFFF',.32),('mid','#4E4266',.18),('dark','#302544',.45),('deep','#21192E',.67)]:
            values[f'{role}-{suffix}'] = mix(value,target,amount)
    values['ground-opacity'] = '1'
    return values


def tag(name, attrs='', content=None):
    return f'<{name} {attrs}/>' if content is None else f'<{name} {attrs}>{content}</{name}>'


def path(d, fill='none', stroke=None, width=2, extra=''):
    line = f' stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"' if stroke else ''
    return f'<path d="{d}" fill="{fill}"{line} {extra}/>'


def ellipse(x,y,rx,ry,fill,extra=''):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" {extra}/>'


def defs():
    parts=[]
    for role in ('skin','outfit','accent'):
        parts.append(f'''<radialGradient id="{role}" cx="28%" cy="18%" r="83%" fx="26%" fy="16%">
          <stop offset="0" stop-color="var(--{role}-hi)"/><stop offset=".23" stop-color="var(--{role}-light)"/>
          <stop offset=".48" stop-color="var(--{role})"/><stop offset=".72" stop-color="var(--{role}-mid)"/>
          <stop offset=".94" stop-color="var(--{role}-dark)"/><stop offset="1" stop-color="var(--{role}-deep)"/>
        </radialGradient>''')
        parts.append(f'''<linearGradient id="{role}-tube" x1="0" y1="0" x2="1" y2=".6">
          <stop stop-color="var(--{role}-light)"/><stop offset=".45" stop-color="var(--{role})"/><stop offset="1" stop-color="var(--{role}-dark)"/>
        </linearGradient>''')
    parts.append('''
      <radialGradient id="eye-white" cx="32%" cy="20%" r="85%"><stop stop-color="#FFFFFF"/><stop offset=".5" stop-color="#FFF9F2"/><stop offset=".82" stop-color="#DFD6DD"/><stop offset="1" stop-color="#A89AAE"/></radialGradient>
      <radialGradient id="pupil" cx="38%" cy="22%" r="85%"><stop stop-color="#7C6C8A"/><stop offset=".36" stop-color="#362A43"/><stop offset=".83" stop-color="#21182C"/><stop offset="1" stop-color="#514363"/></radialGradient>
      <radialGradient id="blush"><stop stop-color="#F8B5BF" stop-opacity=".86"/><stop offset=".55" stop-color="#EF98B0" stop-opacity=".56"/><stop offset="1" stop-color="#EB8DA5" stop-opacity="0"/></radialGradient>
      <radialGradient id="white-soft"><stop stop-color="#FFFFFF" stop-opacity=".78"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></radialGradient>
      <radialGradient id="ground"><stop stop-color="#38264C" stop-opacity=".34"/><stop offset=".55" stop-color="#38264C" stop-opacity=".12"/><stop offset="1" stop-color="#38264C" stop-opacity="0"/></radialGradient>
      <linearGradient id="paper" x1="0" x2=".8" y1="0" y2="1"><stop stop-color="#FFFDF7"/><stop offset=".65" stop-color="#F2EADF"/><stop offset="1" stop-color="#BDB4BA"/></linearGradient>
      <radialGradient id="lens" cx="30%" cy="24%" r="80%"><stop stop-color="#FFFFFF" stop-opacity=".70"/><stop offset=".65" stop-color="#DCFAFF" stop-opacity=".18"/><stop offset="1" stop-color="#7199B7" stop-opacity=".5"/></radialGradient>
      <linearGradient id="mouth" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#31233D"/><stop offset="1" stop-color="#75445E"/></linearGradient>
      <linearGradient id="tongue" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#FFD1CE"/><stop offset="1" stop-color="#D9769D"/></linearGradient>
      <filter id="cast" x="-30%" y="-30%" width="160%" height="180%" color-interpolation-filters="sRGB"><feDropShadow dx="5" dy="9" stdDeviation="5" flood-color="#352342" flood-opacity=".26"/></filter>
      <filter id="small-shadow" x="-40%" y="-40%" width="180%" height="180%" color-interpolation-filters="sRGB"><feDropShadow dx="2" dy="4" stdDeviation="2.4" flood-color="#37223F" flood-opacity=".32"/></filter>
      <filter id="soft" x="-50%" y="-60%" width="200%" height="220%"><feGaussianBlur stdDeviation="5"/></filter>
      <filter id="softer" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="9"/></filter>
      <filter id="micro" x="-35%" y="-35%" width="170%" height="170%"><feGaussianBlur stdDeviation="1.7"/></filter>
    ''')
    parts.append(f'<clipPath id="head-clip">{path(HEAD,"#fff")}</clipPath><clipPath id="body-clip">{path(BODY,"#fff")}</clipPath>')
    return '<defs>' + ''.join(parts) + '</defs>'


def puff(d, role='skin', shadow=False, extra=''):
    return path(d, f'url(#{role})', f'var(--{role}-dark)', .9, ('filter="url(#cast)" ' if shadow else '')+extra)


def tube(d, width=34, role='skin', id='tube'):
    # A stroke mask confines the side shadow and highlight to the curved tube.
    return f'''<mask id="{id}-mask" maskUnits="userSpaceOnUse" x="90" y="40" width="460" height="240">{path(d,'none','#FFFFFF',width)}</mask>
       <g mask="url(#{id}-mask)">
       {path(d,'none',f'url(#{role}-tube)',width)}
       {path(d,'none',f'var(--{role}-deep)',width*.38,'transform="translate(8 6)" filter="url(#soft)" opacity=".64"')}
       {path(d,'none','#FFFFFF',width*.25,'transform="translate(-7 -6)" filter="url(#soft)" opacity=".69"')}
       {path(d,'none','#FFFFFF',width*.065,'transform="translate(-5 -6)" opacity=".48"')}
       </g>'''


def eye(x,y,rx=37,ry=46,look=(3,7),mode='open'):
    if mode in ('sleep','calm','wink'):
        direction = -1 if mode=='calm' else 1
        shape=f'M{x-rx+4} {y+4} Q{x} {y+4+direction*28} {x+rx-4} {y+4}'
        return path(shape,'none','var(--skin-deep)',6,'filter="url(#small-shadow)"') + path(f'M{x-rx+9} {y-1} Q{x} {y+direction*21} {x+rx-8} {y-1}','none','var(--skin-light)',2,'opacity=".75"')
    pupilx=x+look[0]; pupily=y+look[1]
    result=ellipse(x+3,y+4,rx+4,ry+3,'var(--skin-deep)','opacity=".28" filter="url(#soft)"')
    result+=ellipse(x,y,rx,ry,'url(#eye-white)','filter="url(#small-shadow)"')
    result+=ellipse(pupilx,pupily,rx*.67,ry*.73,'url(#pupil)')
    result+=ellipse(pupilx-8,pupily-13,8,10,'#FFFFFF','opacity=".98"')+ellipse(pupilx+11,pupily+8,3.8,4,'#FFFFFF','opacity=".90"')
    result+=path(f'M{pupilx-11} {pupily+22} Q{pupilx} {pupily+28} {pupilx+12} {pupily+19}','none','#C6B2D4',3,'opacity=".48" filter="url(#micro)"')
    # Focus is conveyed by level brows, not a hard rectangular eyelid overlay.
    return result


def face(item):
    style=item['eyes']; result=''
    result+=puff(HEAD,'skin',True)
    result+='<g clip-path="url(#head-clip)">'
    result+=ellipse(250,230,108,62,'url(#white-soft)','transform="rotate(-20 250 230)" opacity=".66"')
    result+=path('M201 332 C213 388 275 413 339 408','none','var(--skin-hi)',11,'filter="url(#soft)" opacity=".25"')
    result+=path('M438 266 C472 336 435 397 380 411','none','var(--skin-deep)',22,'filter="url(#softer)" opacity=".25"')
    result+=path('M221 224 C245 203 277 198 300 202','none','#FFFFFF',11,'filter="url(#soft)" opacity=".39"')
    result+=path('M224 224 Q257 207 284 207','none','#FFFFFF',3,'opacity=".50"')
    result+='</g>'
    look=(3,8)
    if style=='shy': look=(5,15)
    if style=='curious': look=(9,-1)
    if style=='wonder': look=(-4,-9)
    if style=='smile': look=(-1,7)
    if style=='excited': look=(2,5)
    leftmode=style if style in ('calm','sleep','focus') else 'open'
    rightmode='wink' if style=='wink' else leftmode
    result+=eye(263,304,36,47,look,leftmode)+eye(382,303,31,44,(look[0]-2,look[1]),rightmode)
    brows={
      'happy':['M239 253 Q259 240 277 250','M368 251 Q383 244 398 253'],
      'excited':['M238 244 Q259 228 278 243','M366 244 Q383 231 400 245'],
      'shy':['M242 252 Q263 253 278 245','M367 245 Q382 253 399 253'],
      'curious':['M239 244 Q259 229 279 241','M365 260 Q383 247 401 260'],
      'wink':['M240 249 Q260 240 278 250','M366 270 Q383 261 402 264'],
      'calm':['M239 266 Q258 255 278 263','M366 264 Q383 257 402 265'],
      'wonder':['M239 249 Q258 234 278 247','M366 249 Q384 235 402 248'],
      'focus':['M239 255 L280 258','M364 258 L402 253'],
      'smile':['M239 252 Q258 239 278 249','M366 251 Q383 246 400 255'],
      'sleep':['M242 268 Q261 259 279 264','M367 267 Q384 265 400 272']}
    for brow in brows[style]: result+=path(brow,'none','var(--skin-deep)',4.2,'opacity=".68" filter="url(#micro)"')
    result+=ellipse(219,353,31,19,'url(#blush)')+ellipse(424,350,26,17,'url(#blush)')
    # Raised nose, rather than the original flat line.
    result+=ellipse(327,342,11,8,'var(--skin-dark)','opacity=".38" filter="url(#soft)"')
    result+=ellipse(324,336,10,7,'url(#skin)')+ellipse(322,334,4,2,'#FFFFFF','opacity=".42" filter="url(#micro)"')
    if style in ('sleep','calm','shy','focus','smile'):
        if style=='sleep': result+=ellipse(333,370,8,10,'url(#mouth)','filter="url(#small-shadow)"')
        elif style=='shy': result+=path('M314 369 Q328 380 341 369','none','var(--skin-deep)',4)
        elif style=='focus': result+=path('M313 370 Q327 380 340 370','none','var(--skin-deep)',4)
        else: result+=path('M305 367 Q328 386 348 362','none','var(--skin-deep)',4.4)
    else:
        md='M302 362 Q328 378 351 358 C348 387 336 397 325 394 C313 392 305 379 302 362Z'
        result+=f'<clipPath id="mouth-clip">{path(md,"#fff")}</clipPath>'
        result+=path(md,'url(#mouth)','var(--skin-dark)',1,'filter="url(#small-shadow)"')
        result+=f'<g clip-path="url(#mouth-clip)">{ellipse(330,395,21,12,"url(#tongue)")}</g>'
        if style=='wink': result+=puff('M321 388 Q338 382 346 391 C353 411 329 416 326 402Z','accent')+path('M337 391 L338 402','none','var(--accent-dark)',2)
    # Three tiny moon-freckles are the family's repeatable mark.
    for x,y,r in [(202,331,2.5),(209,325,2),(214,331,1.5)]: result+=ellipse(x,y,r,r,'var(--skin-light)','opacity=".85"')
    return result


def hand(x,y,angle=0,kind='mitten'):
    if kind=='wave':
        d='M-18 14 C-30 5 -27 -10 -19 -13 C-14 -15 -10 -8 -7 -5 L-8 -24 C-8 -34 3 -36 7 -26 L11 -10 L16 -23 C21 -33 31 -27 28 -17 L23 -3 C33 -8 38 1 31 10 C20 30 -4 34 -18 14Z'
        local=puff(d,'skin')+path('M-4 5 Q5 0 14 6','none','var(--skin-dark)',2.3)
    elif kind=='peace':
        d='M-20 12 C-25 1 -17 -8 -8 -5 L-17 -29 C-20 -38 -8 -40 -4 -30 L5 -8 L11 -33 C13 -43 26 -39 23 -29 L17 -4 C31 -8 34 9 26 21 C13 35 -11 30 -20 12Z'
        local=puff(d,'skin')+path('M-9 9 Q4 1 14 10','none','var(--skin-dark)',2)
    else:
        local=ellipse(0,0,20,23,'url(#skin)','filter="url(#small-shadow)"')+ellipse(-5,-8,11,8,'url(#white-soft)','opacity=".60"')+path('M-9 6 Q0 12 8 6','none','var(--skin-dark)',2.3,'opacity=".5"')
    return f'<g transform="translate({x} {y}) rotate({angle})">{local}</g>'


def sleeve(d):
    return path(d,'none','var(--outfit-dark)',39)+path(d,'none','url(#outfit-tube)',37)+path(d,'none','var(--outfit-hi)',7,'transform="translate(-4 -4)" filter="url(#soft)" opacity=".6"')


def feet(item):
    pose=item['pose']; left='M261 537 C242 546 237 570 250 578 C264 587 294 584 300 574 C305 562 290 545 284 539Z'
    right='M355 540 C343 553 341 573 355 581 C368 589 398 582 403 570 C408 554 388 543 377 537Z'
    transform=''
    if pose in ('cheer','peace'): transform='transform="rotate(-17 270 556) translate(-4 -12)"'
    result=puff(left,'skin',True,transform)+puff(right,'skin',True)
    result+=ellipse(267,559,17,7,'url(#white-soft)',transform+' opacity=".6"')+ellipse(372,559,15,7,'url(#white-soft)','opacity=".48"')
    if pose=='cheer':
        result+=path('M249 575 Q271 584 293 573','none','var(--accent)',5,transform)+path('M352 576 Q377 583 397 570','none','var(--accent)',5)
    return result


def rear_arms(item):
    pose=item['pose']
    arms={
      'wave':['M260 435 Q217 445 214 493','M386 437 Q417 475 456 432'],
      'cheer':['M258 437 Q165 432 162 367','M384 438 Q476 438 487 365'],
      'shy':['M257 442 Q218 473 258 499','M386 440 Q418 473 379 499'],
      'explore':['M256 438 Q215 449 206 483','M386 439 Q429 463 449 414'],
      'peace':['M258 439 Q216 464 220 491','M386 439 Q426 453 445 409'],
      'book':['M256 441 Q230 466 249 494','M387 440 Q413 465 392 494'],
      'star':['M256 441 Q229 465 262 500','M387 441 Q414 467 379 500'],
      'clipboard':['M256 441 Q219 451 220 491','M387 441 Q414 468 379 500'],
      'artist':['M256 441 Q216 456 212 493','M387 441 Q427 463 450 439'],
      'cuddle':['M256 440 Q223 478 270 509','M387 440 Q421 478 374 509'],
    }
    result=''.join(sleeve(d) for d in arms[pose])
    if pose=='wave': result+=hand(211,499,-10)+hand(459,419,10,'wave')
    if pose=='cheer': result+=hand(155,350,-22,'wave')+hand(494,348,22,'wave')
    if pose=='explore': result+=hand(205,490,-12)
    if pose=='peace': result+=hand(220,497,-8)+hand(450,399,8,'peace')
    if pose=='clipboard': result+=hand(216,498,-8)
    if pose=='artist': result+=hand(210,500,-12)
    return result


def torso(item):
    result=puff(BODY,'outfit')
    result+='<g clip-path="url(#body-clip)">'
    result+=ellipse(313,414,113,31,'var(--skin-deep)','opacity=".4" filter="url(#softer)"')
    result+=path('M244 480 C243 437 263 420 283 414','none','#FFFFFF',17,'filter="url(#soft)" opacity=".24"')
    result+=path('M392 459 L396 521 Q382 548 343 550','none','var(--outfit-deep)',19,'filter="url(#soft)" opacity=".25"')
    result+=path('M242 534 Q321 554 397 531','none','var(--outfit-light)',6,'opacity=".45" filter="url(#micro)"')
    result+='</g>'
    result+=puff('M275 397 Q320 443 367 398 Q352 440 320 441 Q288 439 275 397Z','outfit')
    if item['pose'] in ('wave','cheer','peace','explore'):
        result+=puff('M284 502 Q320 510 357 501 L365 526 Q320 539 277 527Z','outfit',False,'filter="url(#small-shadow)"')
        result+=path('M286 510 Q320 518 355 508','none','var(--outfit-light)',3)
    if item['pose']=='wave':
        result+=ellipse(323,471,27,23,'url(#paper)','filter="url(#small-shadow)"')
        result+=path('M315 463 L307 470 L315 477 M333 463 L341 470 L333 477','none','var(--skin-dark)',4)+path('M326 460 L321 480','none','var(--outfit)',3)
    if item['pose']=='cheer': result+=puff('M326 448 L309 471 L322 471 L315 489 L339 465 L326 465Z','accent',False,'filter="url(#small-shadow)"')
    if item['pose']=='peace':
        result+=ellipse(321,473,25,23,'url(#accent)','filter="url(#small-shadow)"')
        result+=path('M311 469 Q321 481 332 467','none','var(--accent-deep)',3)+ellipse(312,461,2,3,'var(--accent-deep)')+ellipse(329,460,2,3,'var(--accent-deep)')
    if item['pose']=='explore': result+=path('M275 422 L362 551','none','var(--accent-dark)',12)+path('M273 420 L360 549','none','url(#accent-tube)',9)
    return result


def accessories(item):
    pose=item['pose']; result=''
    if pose=='shy':
        result+=puff('M241 410 Q320 442 400 410 L389 446 Q317 469 253 446Z','accent',False,'filter="url(#small-shadow)"')
        result+=puff('M348 441 L381 438 Q397 481 383 499 L357 492Z','accent')
        result+=path('M354 448 Q371 455 385 448','none','var(--accent-hi)',3)
        result+=hand(300,493,-25)+hand(336,494,25)
    if pose=='explore':
        result+=path('M448 412 L424 470','none','var(--accent-deep)',17)+path('M446 410 L422 468','none','url(#accent-tube)',13)
        result+=ellipse(455,389,34,37,'none','stroke="url(#accent)" stroke-width="9" filter="url(#small-shadow)"')
        result+=ellipse(455,389,29,32,'url(#lens)')
        result+=path('M440 374 Q447 365 459 367','none','#FFFFFF',5,'opacity=".7"')
        result+=hand(431,447,22)
    if pose=='book':
        result+=puff('M247 466 Q285 454 320 475 Q351 453 394 465 L390 529 Q349 517 321 541 Q289 521 251 530Z','accent',False,'filter="url(#cast)"')
        result+=path('M255 457 Q289 448 320 468 L320 527 Q289 510 256 518Z','url(#paper)')
        result+=path('M322 469 Q356 451 385 459 L384 519 Q352 510 322 528Z','url(#paper)')
        result+=path('M320 470 L321 532','none','#A395A5',2)
        for n in range(3):
            y=478+n*11
            result+=path(f'M266 {y} Q288 {y-3} 307 {y+8} M335 {y+8} Q355 {y-3} 373 {y}','none','#AAA0AE',2,'opacity=".65"')
        result+=hand(246,499,-18)+hand(393,499,18)
    if pose=='star':
        d='M323 451 C328 446 335 463 342 466 C352 468 365 465 367 473 C369 480 352 487 351 494 C351 503 360 515 352 520 C345 525 334 511 325 511 C316 512 304 525 298 519 C292 512 303 501 300 493 C297 485 280 480 284 473 C287 466 301 469 309 465 C316 461 317 446 323 451Z'
        result+=puff(d,'accent',False,'filter="url(#cast)"')+ellipse(317,474,26,16,'url(#white-soft)','opacity=".45"')
        result+=ellipse(314,488,2.4,3,'var(--accent-deep)')+ellipse(336,488,2.4,3,'var(--accent-deep)')+path('M319 496 Q325 502 332 496','none','var(--accent-dark)',2)
        result+=hand(279,503,-25)+hand(370,503,25)
    if pose=='clipboard':
        result+=puff('M280 453 L365 459 L362 537 L275 529Z','accent',False,'filter="url(#cast)"')
        result+=path('M287 460 L358 466 L354 526 L283 519Z','url(#paper)')
        result+=puff('M307 447 Q324 440 343 451 L341 465 L305 462Z','outfit',False,'filter="url(#small-shadow)"')
        for i in range(3):
            y=479+14*i
            result+=path(f'M292 {y} L296 {y+5} L303 {y-2}','none','var(--outfit-dark)',2.7)+path(f'M314 {y+2} L343 {y+4}','none','#AA9EAA',2)
        result+=hand(371,508,20)
    if pose=='artist':
        result+=puff('M235 472 C214 453 184 467 179 490 C172 518 205 541 231 522 C245 512 251 487 235 472Z','accent',False,'filter="url(#cast)"')
        result+=ellipse(228,485,8,10,'var(--accent-deep)')
        for x,y,role in [(194,485,'skin'),(192,507,'outfit'),(217,517,'skin')]: result+=ellipse(x,y,7,7,f'url(#{role})','filter="url(#small-shadow)"')
        result+=path('M438 457 L460 391','none','var(--accent-dark)',13)+path('M436 455 L458 389','none','url(#accent-tube)',9)
        result+=puff('M450 401 L456 378 L472 385 L462 406Z','outfit')
        result+=puff('M457 379 C459 362 474 360 479 345 C486 366 487 382 470 387Z','accent',False,'filter="url(#small-shadow)"')
        result+=hand(438,447,15)
    if pose=='cuddle':
        result+=puff('M269 467 Q322 449 376 469 Q390 497 371 532 Q322 551 272 532 Q251 498 269 467Z','accent',False,'filter="url(#cast)"')
        result+=path('M279 480 Q320 466 364 480','none','var(--accent-hi)',6,'filter="url(#soft)" opacity=".6"')
        result+=path('M290 500 Q299 511 309 500 M336 500 Q345 511 355 500','none','var(--accent-dark)',3)
        result+=hand(265,505,-30)+hand(380,508,32)
    return result


def head_accessory(item):
    if item['pose']=='book':
        result=ellipse(263,307,45,51,'none','stroke="var(--accent-deep)" stroke-width="5" filter="url(#small-shadow)"')
        result+=ellipse(382,306,38,47,'none','stroke="var(--accent-deep)" stroke-width="5" filter="url(#small-shadow)"')
        return result+path('M309 306 Q327 295 343 305 M217 301 L192 291 M421 302 L449 292','none','var(--accent-deep)',4)
    if item['pose']=='artist':
        result=puff('M230 215 C246 178 314 166 366 189 C389 199 389 221 369 231 C329 218 275 218 230 215Z','outfit',False,'filter="url(#cast)"')
        result+=puff('M236 211 Q302 201 371 226 L366 239 Q303 219 239 224Z','outfit')
        result+=ellipse(286,190,38,11,'url(#white-soft)','opacity=".35"')
        return result
    return ''


def mascot(item):
    values=palette(item)
    style=';'.join(f'--{key}:{value}' for key,value in values.items())
    parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1536" height="1536" viewBox="0 0 640 640" role="img" aria-labelledby="title desc" style="{style}">',
      f'<title id="title">{item["name"]}, {html.escape(item["role"])}</title>',
      f'<desc id="desc">Original dimensional alien mascot with exactly two curled head tentacles. {html.escape(item["signature"])} Lit softly from the upper left.</desc>',defs()]
    parts.append(f'<g id="ground-shadow" data-ground-shadow="true" style="opacity:var(--ground-opacity)">{ellipse(325,586,126,23,"url(#ground)")}</g>')
    parts.append(feet(item)); parts.append(rear_arms(item)); parts.append(torso(item))
    parts.append(f'<g id="head" transform="rotate({item["tilt"]} 323 316)">')
    for index,d in enumerate(TENTACLES[item['tentacles']]):
        parts.append(f'<g id="tentacle-{index+1}" data-tentacle="{index+1}">{tube(d,35 if index==0 else 32,id=f"tentacle-{index+1}")}</g>')
    parts.append(face(item)); parts.append(head_accessory(item)); parts.append('</g>'); parts.append(accessories(item)); parts.append('</svg>')
    artwork='\n'.join(parts)
    # Namespace every SVG definition per character, including ARIA references.
    # This also prevents a gradient called 'skin' from shadowing the skin input.
    prefix=item['id']+'-'
    artwork=re.sub(r' id="([^"]+)"',lambda match:' id="'+prefix+match.group(1)+'"',artwork)
    artwork=re.sub(r'url\(#([^)]+)\)',lambda match:'url(#'+prefix+match.group(1)+')',artwork)
    artwork=artwork.replace('aria-labelledby="title desc"',f'aria-labelledby="{prefix}title {prefix}desc"')
    return artwork


def render(source, dest, size=1536):
    if not CHROME.is_file(): raise RuntimeError('Local Chrome unavailable; no renderer is installed automatically.')
    with tempfile.TemporaryDirectory(prefix='fluffy-friends-') as directory:
        directory=Path(directory).resolve()
        document=directory/'render.html'
        document.write_text(f'<!doctype html><meta charset="utf-8"><style>html,body{{margin:0;background:transparent;overflow:hidden}}svg{{display:block;width:{size}px;height:{size}px}}</style>'+source.read_text(encoding='utf-8'),encoding='utf-8')
        command=[str(CHROME),'--headless=new','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--default-background-color=00000000','--disable-background-networking','--disable-component-update','--disable-extensions','--disable-sync','--no-first-run','--no-default-browser-check',f'--user-data-dir={directory/"profile"}',f'--window-size={size},{size}',f'--screenshot={dest}',document.as_uri()]
        with (directory/'render.log').open('wb') as log:
            process=subprocess.run(command,stdout=log,stderr=log,timeout=75)
        if process.returncode: raise RuntimeError((directory/'render.log').read_text(errors='replace'))
    with Image.open(dest) as image:
        image=image.convert('RGBA'); image.load()
        assert image.size==(size,size), image.size
        assert image.getchannel('A').getextrema()==(0,255), 'Transparency missing'
        provenance=PngImagePlugin.PngInfo()
        provenance.add_text('Artwork','Original hand-authored SVG forms, dimensional gradients and local browser rasterization. No stock images or external generation service.')
        provenance.add_text('Source',source.name)
        provenance.add_text('Source SHA256',hashlib.sha256(source.read_bytes()).hexdigest())
        image.save(dest,pnginfo=provenance,optimize=True)


def font(size,bold=False):
    return ImageFont.truetype('C:/Windows/Fonts/72-Bold.ttf' if bold else 'C:/Windows/Fonts/72-Regular.ttf',size)


def contact_sheet():
    image=Image.new('RGB',(2200,1560),'#F2F4F3'); draw=ImageDraw.Draw(image)
    draw.text((80,48),'Fluffy friends.',font=font(62,True),fill='#263F37')
    draw.text((82,128),'Ten little aliens. Ten different ways to be yourself.',font=font(25),fill='#57675F')
    for i,item in enumerate(FAMILY):
        col=i%5; row=i//5; x=54+col*430; y=204+row*655
        draw.rounded_rectangle((x,y,x+405,y+619),radius=32,fill='#E8EDEA')
        with Image.open(ROOT/'png'/f'{item["id"]}.png') as art:
            art=art.convert('RGBA').resize((405,405),Image.Resampling.LANCZOS)
            image.paste(art,(x,y+8),art)
        draw.text((x+26,y+436),item['name'],font=font(37,True),fill='#263F37')
        draw.text((x+27,y+487),item['role'],font=font(20),fill='#57675F')
        # Two short lines describe visible, personality-bearing differences.
        words=item['signature'].split(); lines=['']
        for word in words:
            proposal=(lines[-1]+' '+word).strip()
            if draw.textlength(proposal,font=font(17))>348: lines.append(word)
            else: lines[-1]=proposal
        for line_index,line in enumerate(lines): draw.text((x+27,y+528+25*line_index),line,font=font(17),fill='#57675F')
        for j,role in enumerate(('skin','outfit','accent')):
            draw.ellipse((x+27+j*28,y+585,x+45+j*28,y+603),fill=item[role])
    image.save(ROOT/'fluffy-friends-lineup.png',optimize=True)


def comparison():
    image=Image.new('RGB',(1600,1040),'#F2F4F3'); draw=ImageDraw.Draw(image)
    draw.text((70,42),'Same buddy. More dimension.',font=font(53,True),fill='#263F37')
    draw.text((75,119),'Nubi now has soft volume, side shading, glossy eyes, and contact shadows.',font=font(24),fill='#57675F')
    for x,label,file in [(45,'Original 2D',ROOT.parent/'mascot'/'nubi-mascot.png'),(830,'New 2.5D',ROOT/'png'/'nubi.png')]:
        with Image.open(file) as art:
            art=art.convert('RGBA').resize((725,725),Image.Resampling.LANCZOS); image.paste(art,(x,187),art)
        draw.text((x+60,948),label,font=font(27,True),fill='#263F37')
    image.save(ROOT/'nubi-before-after.png',optimize=True)


def validate():
    observations=[]
    for item in FAMILY:
        source=ROOT/'svg'/f'{item["id"]}.svg'; document=ET.parse(source)
        identifiers=[element.attrib['id'] for element in document.iter() if 'id' in element.attrib]
        assert len(identifiers)==len(set(identifiers)), f'Duplicate identifiers: {item["id"]}'
        assert [id for id in identifiers if re.fullmatch(re.escape(item['id'])+r'-tentacle-\d',id)]==[item['id']+'-tentacle-1',item['id']+'-tentacle-2']
        for element in document.iter():
            assert element.tag.rsplit('}',1)[-1] not in ('script','foreignObject','image')
            for value in element.attrib.values():
                for ref in re.findall(r'url\(#([^)]+)\)',value): assert ref in identifiers,ref
        with Image.open(ROOT/'png'/f'{item["id"]}.png') as image:
            alpha=image.getchannel('A'); bbox=alpha.getbbox()
            assert image.size==(1536,1536) and alpha.getextrema()==(0,255)
            assert bbox[0]>0 and bbox[1]>0 and bbox[2]<1536 and bbox[3]<1536,(item['id'],bbox)
            observations.append({'id':item['id'],'dimensions':list(image.size),'alpha_range':list(alpha.getextrema()),'bounds':list(bbox),'svg_sha256':hashlib.sha256(source.read_bytes()).hexdigest()})
    receipt={'mascots':len(FAMILY),'exactly_two_tentacles_each':True,'original_svg_paths':True,'raster_checks':observations}
    (ROOT/'validation.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(receipt,indent=2))


def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--only',default=''); parser.add_argument('--no-render',action='store_true'); parser.add_argument('--sheet-only',action='store_true'); args=parser.parse_args()
    for directory in ('svg','png'): (ROOT/directory).mkdir(parents=True,exist_ok=True)
    selected=[item for item in FAMILY if not args.only or item['id']==args.only]
    if not args.sheet_only:
        for item in selected:
            source=ROOT/'svg'/f'{item["id"]}.svg'; source.write_text(mascot(item),encoding='utf-8')
            if not args.no_render:
                print('Rendering '+item['name'],flush=True); render(source,ROOT/'png'/f'{item["id"]}.png')
        (ROOT/'characters.json').write_text(json.dumps(FAMILY,indent=2)+'\n',encoding='utf-8')
        data=[dict(item,svg=(ROOT/'svg'/f'{item["id"]}.svg').read_text(encoding='utf-8'),variables=palette(item)) for item in FAMILY if (ROOT/'svg'/f'{item["id"]}.svg').is_file()]
        template=ROOT/'source'/'customizer-template.html'
        if template.is_file() and len(data)==10:
            serialized=json.dumps(data).replace('<','\\u003c')
            (ROOT/'customizer.html').write_text(template.read_text(encoding='utf-8').replace('__MASCOT_DATA__',serialized),encoding='utf-8')
    if not args.only and not args.no_render:
        contact_sheet(); comparison(); validate()


if __name__=='__main__': main()
