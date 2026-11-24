"""Ten mascots with independent body plans. Nubi is preserved; the other nine
are authored as different creatures. Shared code supplies lighting, not anatomy.
"""
from pathlib import Path
import argparse
import hashlib
import html
import json
import re
import shutil
from xml.etree import ElementTree as ET
from PIL import Image, ImageDraw, PngImagePlugin
from lighting import palette, path, ellipse, defs, puff, volume, curve, eye, grin, font, render

ROOT=Path(__file__).resolve().parent.parent
PRIOR=ROOT.parent/'mascot-collection'
FAMILY=[
 {'id':'nubi','name':'Nubi','role':'The welcoming buddy','personality':'Warm, encouraging, and always first to say hello.','species':'Classic big-headed alien','signature':'The original dimensional Nubi, kept intact.','skin':'#A891E6','outfit':'#65BCA6','accent':'#F2AF83'},
 {'id':'zip','name':'Zip','role':'The restless sprinter','personality':'Quick, daring, and impatient to try the next idea.','species':'Tall teardrop sprinter','signature':'Small tapered head, narrow torso, long running legs.','skin':'#EEA07B','outfit':'#539CA9','accent':'#F4CF72'},
 {'id':'mimi','name':'Mimi','role':'The gentle introvert','personality':'Quiet, thoughtful, and happiest taking things at her own pace.','species':'Single-bodied pear creature','signature':'A bottom-heavy pear body, tiny face, and floppy feelers.','skin':'#8FC9BF','outfit':'#ABA0DA','accent':'#E4AAC2'},
 {'id':'pip','name':'Pip','role':'The curious cyclops','personality':'Sees every little thing and asks wonderfully odd questions.','species':'One-eyed egg creature','signature':'One enormous eye, egg-shaped body, broad paddle feet.','skin':'#EBC46D','outfit':'#7798BD','accent':'#90CDB9'},
 {'id':'bop','name':'Bop','role':'The bouncy troublemaker','personality':'A happy handful, forever bouncing into harmless mischief.','species':'Wide four-legged loaf creature','signature':'A low, wide loaf body with four splayed little paws.','skin':'#C59CD8','outfit':'#B5C875','accent':'#EAAF7A'},
 {'id':'sage','name':'Sage','role':'The patient wanderer','personality':'Slow, wise, and very good at noticing what others miss.','species':'Shelled alien tortoise','signature':'A large domed shell and a small forward-facing head.','skin':'#A1BE96','outfit':'#C9AD89','accent':'#7AA7A3'},
 {'id':'nova','name':'Nova','role':'The floating dreamer','personality':'Drifts through ideas and finds possibility everywhere.','species':'Floating jelly creature','signature':'A bell-shaped body, scalloped skirt, and hanging limbs.','skin':'#91B6DE','outfit':'#B2A1D5','accent':'#ECC977'},
 {'id':'dot','name':'Dot','role':'The tidy little thinker','personality':'Methodical, reliable, and delighted by a well-made plan.','species':'Boxy alien automaton','signature':'Rounded-square head, compact block torso, chunky feet.','skin':'#8ABFC4','outfit':'#E6AF80','accent':'#A395CE'},
 {'id':'lux','name':'Lux','role':'The expressive spark','personality':'Inventive and exuberant, with a different idea every minute.','species':'Five-lobed star creature','signature':'The body itself is a soft five-pointed star.','skin':'#E4B0A5','outfit':'#C68CA9','accent':'#88BBA6'},
 {'id':'mochi','name':'Mochi','role':'The cosy sleepyhead','personality':'Gentle, affectionate, and a big believer in little breaks.','species':'Curled baby alien dragon','signature':'A long snout, curled tail, small wing, and sleeping pose.','skin':'#CCB8C4','outfit':'#A6ADD7','accent':'#E2AB92'},
]


def blush(x,y,scale=1): return ellipse(x,y,22*scale,14*scale,'url(#blush)')


def paw(x,y,rx=23,ry=20,role='skin'):
    return ellipse(x,y,rx,ry,f'url(#{role})','filter="url(#cast)"')+ellipse(x-rx*.25,y-ry*.35,rx*.52,ry*.32,'url(#white-soft)','opacity=".5"')


def tentacles(paths,widths=(25,23)):
    return ''.join(curve(d,widths[i],id=f'tentacle-{i+1}',tentacle=i+1) for i,d in enumerate(paths))


def zip_creature():
    out=curve('M296 432 C278 491 240 495 228 543',17,'outfit','leg-left')
    out+=curve('M335 432 C356 480 390 505 407 526',17,'outfit','leg-right')
    out+=volume('M220 535 C201 535 182 550 190 560 C209 575 257 571 264 557 C271 547 243 534 220 535Z',(184,530,87,45),'accent','shoe-left')
    out+=volume('M407 514 C419 514 459 533 454 546 C450 557 411 551 392 540 C380 532 393 516 407 514Z',(382,509,76,48),'accent','shoe-right')
    out+=curve('M286 367 Q230 390 227 340',18,'skin','arm-left')+paw(225,334,15,19)
    out+=curve('M337 365 Q391 377 421 331',18,'skin','arm-right')+paw(424,324,15,19)
    body='M296 319 C269 339 262 376 276 416 L287 448 Q316 467 349 448 L359 400 C367 358 342 330 325 318Z'
    out+=volume(body,(263,315,104,145),'outfit','torso')
    out+=path('M293 334 Q313 349 338 334','none','var(--accent)',10)
    out+=ellipse(311,323,17,22,'url(#skin)')
    out+=tentacles(['M284 200 C267 176 253 161 263 144 C273 131 288 143 278 154','M335 199 C350 173 373 148 361 130 C351 117 338 126 342 140'],(20,18))
    head='M277 190 C253 207 253 253 268 286 C282 313 310 326 337 312 C366 296 379 264 366 234 C355 207 332 187 307 182 C294 179 282 182 277 190Z'
    out+=volume(head,(251,180,126,146),'skin','head-form')
    out+=eye(291,246,20,29,(4,3))+eye(337,246,18,27,(2,3))
    out+=path('M278 213 Q291 203 306 211 M326 212 Q337 204 350 213','none','var(--skin-deep)',3)
    out+=blush(275,280,.65)+blush(354,275,.6)+grin(317,282,30,22)
    return out


def mimi_creature():
    out=paw(282,551,31,15)+paw(355,552,29,15)
    out+=tentacles(['M293 254 C267 230 238 224 224 205 C209 185 188 190 193 207 C197 220 211 217 211 209','M346 249 C375 218 402 210 418 189 C430 172 449 180 443 196 C438 207 427 202 429 196'],(30,27))
    body='M304 233 C275 232 271 265 263 309 C256 346 223 360 209 407 C187 478 219 536 282 548 C338 559 408 541 428 497 C448 453 433 404 404 373 C375 343 365 313 361 274 C358 244 337 230 304 233Z'
    out+=volume(body,(201,232,238,322),'skin','pear-body')
    belly='M249 424 C275 402 366 403 390 432 C411 458 390 513 342 526 C303 536 251 522 241 487 C237 465 237 438 249 424Z'
    out+=volume(belly,(238,410,164,120),'outfit','belly')
    out+=eye(293,353,24,32,(3,8))+eye(350,353,22,30,(1,8))
    out+=path('M275 316 Q291 320 308 313 M334 314 Q349 320 366 318','none','var(--skin-deep)',3)
    out+=blush(268,390,.85)+blush(373,389,.8)+path('M309 395 Q322 407 336 395','none','var(--skin-deep)',3.5)
    out+=puff('M227 416 C207 420 200 461 217 477 C229 485 246 464 246 443Z')
    out+=puff('M408 413 C431 418 438 459 421 476 C408 486 391 463 391 444Z')
    out+=ellipse(325,473,15,18,'url(#accent)','filter="url(#small-shadow)"')
    return out


def pip_creature():
    out=paw(260,552,45,20,'outfit')+paw(374,552,43,20,'outfit')
    out+=tentacles(['M263 239 C244 211 232 187 247 172 C260 159 276 173 267 186','M369 236 C381 204 405 178 397 160 C390 145 373 153 375 168'],(24,24))
    body='M309 211 C260 211 228 249 216 309 C197 397 210 460 241 501 C274 543 359 545 395 503 C431 461 439 390 421 318 C406 250 367 210 309 211Z'
    out+=volume(body,(205,207,226,335),'skin','egg-body')
    out+=puff('M233 473 Q316 513 404 474 L394 506 Q319 543 245 510Z','outfit')
    out+=eye(316,330,70,86,(5,-4))
    out+=path('M267 234 Q313 209 360 236','none','var(--skin-deep)',5)
    out+=blush(238,422,.85)+blush(395,418,.85)+grin(321,438,47,34)
    out+=ellipse(316,499,13,11,'url(#accent)','filter="url(#small-shadow)"')
    out+=path('M314 491 L314 502 M321 491 L321 502','none','var(--accent-deep)',2)
    return out


def bop_creature():
    out=paw(186,536,33,30,'outfit')+paw(259,550,31,23,'outfit')+paw(385,550,31,23,'outfit')+paw(466,535,34,30,'outfit')
    out+=tentacles(['M248 334 C226 317 205 290 217 272 C228 257 244 270 239 284','M409 330 C426 304 453 289 451 272 C449 257 432 258 430 271'],(24,23))
    body='M303 307 C245 300 181 314 151 351 C121 386 115 442 143 480 C170 520 236 530 306 531 C386 532 463 519 492 484 C521 450 514 395 487 355 C459 313 379 301 303 307Z'
    out+=volume(body,(127,301,388,232),'skin','loaf-body')
    out+=volume('M239 454 C273 431 375 430 411 456 C435 476 412 516 376 525 Q307 543 256 518 C227 503 221 474 239 454Z',(223,435,212,95),'accent','tummy')
    out+=eye(270,376,29,33,(0,5))+eye(363,367,27,31,wink=True)
    out+=path('M249 336 Q270 324 291 339 M346 331 Q363 328 383 337','none','var(--skin-deep)',4)
    out+=blush(219,414)+blush(410,408)+grin(320,419,48,35)
    out+=puff('M320 447 Q337 442 347 451 C348 470 325 475 322 462Z','accent')
    for x,y in [(184,388),(176,411),(455,385)]: out+=ellipse(x,y,8,9,'var(--skin-light)','opacity=".65"')
    return out


def sage_creature():
    out=paw(207,533,35,24)+paw(296,548,33,22)+paw(365,547,31,21)+paw(448,535,35,23)
    base='M206 420 C246 390 344 388 412 419 C470 445 484 487 452 517 C422 545 278 553 213 525 C174 509 167 452 206 420Z'
    out+=volume(base,(178,389,293,159),'skin','low-body')
    shell='M174 427 C163 369 179 288 213 244 C246 200 305 183 355 203 C420 229 441 301 438 371 C436 427 419 463 374 480 C315 500 197 482 174 427Z'
    out+=volume(shell,(169,193,274,301),'outfit','shell')
    out+=puff('M239 275 C270 248 334 240 366 266 L393 330 L357 388 L283 397 L225 349Z','accent')
    out+=path('M238 277 L212 247 M367 268 L393 244 M393 330 L434 323 M357 389 L382 458 M283 396 L271 480 M226 349 L174 367','none','var(--outfit-dark)',5,'opacity=".65"')
    out+=tentacles(['M424 393 C409 362 398 336 410 321 C420 307 435 318 427 331','M484 391 C495 365 521 347 519 329 C517 313 501 315 499 329'],(19,18))
    head='M426 362 C392 365 374 404 383 444 C391 481 416 507 455 508 C494 509 528 487 529 453 C531 422 512 375 480 365 C461 359 443 359 426 362Z'
    out+=volume(head,(379,358,153,153),'skin','small-forward-head')
    out+=eye(426,427,24,28,closed=True)+eye(489,424,22,26,closed=True)
    out+=blush(401,461,.75)+blush(509,457,.7)+path('M444 470 Q461 485 480 468','none','var(--skin-deep)',3.5)
    out+=ellipse(463,449,9,6,'url(#skin)','filter="url(#small-shadow)"')
    return out


def nova_creature():
    out=curve('M224 402 C228 451 210 460 215 498 C218 522 236 514 232 502',24,'accent','hanging-left')
    out+=curve('M286 414 C282 453 291 480 280 510 C275 526 260 518 266 507',25,'accent','hanging-middle-left')
    out+=curve('M350 418 C349 455 334 479 345 514 C351 531 369 521 363 508',24,'accent','hanging-middle-right')
    out+=curve('M412 402 C405 445 425 466 421 496 C418 519 400 513 404 501',22,'accent','hanging-right')
    out+=tentacles(['M280 233 C261 205 245 181 259 164 C269 151 287 164 281 178','M369 232 C385 202 402 176 391 159 C382 145 367 155 371 169'],(23,22))
    bell='M168 368 C161 294 215 234 306 222 C394 212 464 277 474 362 C480 402 461 425 442 414 C428 436 403 415 385 429 C365 441 344 420 325 434 C306 450 284 423 266 434 C244 444 225 420 207 429 C188 433 167 405 168 368Z'
    out+=volume(bell,(161,214,320,234),'skin','bell-body')
    skirt='M173 384 C221 412 282 394 324 411 C369 389 428 405 469 379 C479 409 463 428 443 416 C428 438 403 419 385 431 C365 445 343 424 325 436 C306 451 283 427 266 437 C243 447 223 421 207 431 C187 434 173 415 173 384Z'
    out+=puff(skirt,'outfit')
    out+=eye(269,337,31,35,(-2,-4))+eye(364,333,28,33,(-4,-5))
    out+=blush(225,369,.8)+blush(407,364,.8)+grin(318,370,36,26)
    for x,y,r in [(235,281,5),(262,266,4),(402,284,4)]: out+=ellipse(x,y,r,r,'var(--skin-hi)','opacity=".65"')
    return out


def dot_creature():
    out=volume('M251 522 H299 Q313 525 311 548 L309 562 Q271 577 246 559Z',(246,522,66,52),'accent','block-foot-left')
    out+=volume('M349 524 H398 L403 559 Q376 577 343 563 L340 544Z',(339,524,66,51),'accent','block-foot-right')
    out+=curve('M265 415 Q220 428 210 470',27,'outfit','arm-left')+paw(207,476,23,25)
    out+=curve('M383 414 Q433 416 443 460',27,'outfit','arm-right')+paw(446,466,23,25)
    torso='M279 380 H369 Q389 384 391 407 L393 508 Q389 537 363 540 H283 Q255 536 254 508 L257 409 Q258 389 279 380Z'
    out+=volume(torso,(254,380,140,161),'outfit','block-torso')
    out+=tentacles(['M267 199 L261 171 C257 151 273 143 281 154 C290 168 280 175 272 170','M374 199 L381 170 C386 151 370 143 362 154 C353 168 363 175 371 170'],(21,21))
    head='M252 185 L384 185 Q421 187 427 220 L432 330 Q429 374 390 381 L252 384 Q215 379 212 342 L211 225 Q214 190 252 185Z'
    out+=volume(head,(210,184,223,202),'skin','square-head')
    out+=path('M409 219 L416 332 Q411 359 390 369','none','var(--skin-dark)',6,'opacity=".5"')
    out+=eye(274,282,28,28,(2,3))+eye(366,279,25,25,(0,3))
    out+=path('M249 236 L298 236 M345 236 L389 236','none','var(--skin-deep)',4)
    out+=blush(237,329,.7)+blush(403,326,.7)+path('M298 335 Q320 351 345 333','none','var(--skin-deep)',4)
    out+=volume('M286 430 H364 L366 488 H285Z',(283,428,84,62),'accent','panel')
    for x in (305,329,352): out+=ellipse(x,458,5,5,'var(--accent-deep)','opacity=".7"')
    return out


def lux_creature():
    out=tentacles(['M296 219 C282 191 259 169 270 153 C279 140 294 148 292 160','M338 216 C356 185 374 163 363 147 C354 134 340 145 344 159'],(24,23))
    star='M301 209 C310 180 324 165 337 183 C352 204 365 263 391 277 C419 292 479 278 503 298 C532 322 472 367 459 397 C447 426 480 494 455 518 C433 538 374 490 344 487 C310 484 257 546 231 530 C201 511 230 441 216 411 C204 384 129 366 128 335 C127 305 197 301 229 285 C264 267 289 237 301 209Z'
    out+=volume(star,(127,174,387,368),'skin','star-body')
    belly='M279 283 C316 262 384 279 402 322 C421 366 399 412 354 433 C318 449 269 420 254 383 C235 339 247 305 279 283Z'
    out+=volume(belly,(244,271,170,170),'outfit','star-belly')
    out+=eye(293,331,28,33,(1,3))+eye(365,331,25,31,(-1,2))
    out+=blush(257,371,.8)+blush(403,370,.75)+grin(332,378,39,28)
    for x,y,r in [(178,333,13),(447,325,11),(430,478,12)]: out+=ellipse(x,y,r,r,'url(#accent)','filter="url(#small-shadow)"')
    out+=ellipse(322,452,9,7,'url(#accent)')
    return out


def mochi_creature():
    tail='M270 470 C285 405 325 353 379 352 C428 350 461 388 487 379 C515 370 514 336 491 326 C476 319 464 332 470 343 C474 352 486 350 486 344 C500 352 485 365 471 356 C437 332 408 315 371 327 C308 346 276 408 251 443Z'
    out=volume(tail,(249,318,270,163),'skin','curled-tail')
    body='M235 451 C273 410 329 400 389 422 C440 440 464 477 446 508 C426 544 328 559 272 544 C231 533 212 484 235 451Z'
    out+=volume(body,(221,406,235,146),'skin','curled-dragon-body')
    wing='M313 446 C309 421 325 388 340 399 C351 409 354 428 371 421 C384 414 390 432 378 451 C362 477 328 475 313 446Z'
    out+=volume(wing,(310,390,78,89),'outfit','little-wing')
    out+=path('M329 412 L340 451 M353 427 L355 458','none','var(--outfit-dark)',3,'opacity=".55"')
    out+=paw(245,541,42,17,'accent')+paw(393,535,34,19,'accent')
    out+=tentacles(['M192 387 C168 362 146 335 131 341 C116 349 127 364 140 356','M249 381 C250 354 237 328 220 332 C205 336 212 350 223 346'],(21,20))
    head='M218 364 C185 363 163 387 154 419 C144 441 109 450 116 474 C121 497 165 513 206 511 C250 511 282 496 286 464 C291 430 265 369 238 365 C231 364 225 363 218 364Z'
    out+=volume(head,(110,362,182,153),'skin','long-snouted-head')
    out+=eye(205,432,25,25,closed=True)+eye(260,426,18,22,closed=True)
    out+=blush(184,473,.8)+path('M180 486 Q205 497 229 483','none','var(--skin-deep)',3.5)
    out+=ellipse(137,464,3.5,4,'var(--skin-dark)')+ellipse(151,466,3.5,4,'var(--skin-dark)')
    out+=path('M211 513 Q227 528 245 516','none','var(--skin-light)',4,'opacity=".6"')
    return out


DRAWERS={'zip':zip_creature,'mimi':mimi_creature,'pip':pip_creature,'bop':bop_creature,'sage':sage_creature,'nova':nova_creature,'dot':dot_creature,'lux':lux_creature,'mochi':mochi_creature}


def mascot(item):
    if item['id']=='nubi':
        previous=PRIOR/'svg'/'nubi.svg'
        return (previous if previous.is_file() else ROOT/'svg'/'nubi.svg').read_text(encoding='utf-8')
    style=';'.join(f'--{key}:{value}' for key,value in palette(item).items())
    art=f'<svg xmlns="http://www.w3.org/2000/svg" width="1536" height="1536" viewBox="0 0 640 640" style="{style}" role="img" aria-labelledby="title desc"><title id="title">{item["name"]}, {html.escape(item["role"])}</title><desc id="desc">{html.escape(item["species"])}. {html.escape(item["signature"])} Soft dimensional light from the upper left.</desc>'+defs()
    ground_y=557 if item['id']!='nova' else 553
    art+=f'<g id="ground-shadow" data-ground-shadow="true" style="opacity:var(--ground-opacity)">{ellipse(320,ground_y,173 if item["id"] in ("bop","sage","mochi") else 126,20,"url(#ground)")}</g>'
    art+='<g id="anatomy" data-body-plan="'+item['id']+'">'+DRAWERS[item['id']]()+'</g></svg>'
    prefix=item['id']+'-'
    art=re.sub(r' id="([^"]+)"',lambda m:' id="'+prefix+m.group(1)+'"',art)
    art=re.sub(r'url\(#([^)]+)\)',lambda m:'url(#'+prefix+m.group(1)+')',art)
    return art.replace('aria-labelledby="title desc"',f'aria-labelledby="{prefix}title {prefix}desc"')


def sheet(silhouette=False):
    image=Image.new('RGB',(2200,1430),'#F2F4F3'); draw=ImageDraw.Draw(image)
    title='Different creatures. Not different outfits.' if not silhouette else 'The silhouette test.'
    subtitle='Nubi stays. Nine new anatomies join the app.' if not silhouette else 'Colour and facial detail removed. Compare the actual body shapes.'
    draw.text((72,43),title,font=font(52,True),fill='#263F37'); draw.text((76,117),subtitle,font=font(24),fill='#57675F')
    masks=[]
    for i,item in enumerate(FAMILY):
        x=45+(i%5)*433;y=184+(i//5)*612
        draw.rounded_rectangle((x,y,x+407,y+580),radius=25,fill='#E8EDEA' if not silhouette else '#FFFFFF')
        with Image.open(ROOT/'png'/f'{item["id"]}.png') as art:
            art=art.convert('RGBA'); mask=art.getchannel('A').point(lambda a:255 if a>=240 else 0); bbox=mask.getbbox()
            masks.append(mask.resize((64,64)))
            if silhouette:
                art=Image.new('RGBA',art.size,'#263F37'); art.putalpha(mask)
            # Fit the body rather than the square transparent export padding.
            bbox=(max(0,bbox[0]-20),max(0,bbox[1]-20),min(1536,bbox[2]+20),min(1536,bbox[3]+20))
            art=art.crop(bbox);art.thumbnail((357,350),Image.Resampling.LANCZOS)
            px=x+(407-art.width)//2;py=y+18+(350-art.height)//2
            image.paste(art,(px,py),art)
        draw.text((x+23,y+389),item['name'],font=font(34,True),fill='#263F37')
        words=item['species'].split(); lines=['']
        for word in words:
            proposal=(lines[-1]+' '+word).strip()
            if draw.textlength(proposal,font=font(20))>354:lines.append(word)
            else:lines[-1]=proposal
        for n,line in enumerate(lines):draw.text((x+25,y+439+n*27),line,font=font(20),fill='#57675F')
        if not silhouette:
            for j,role in enumerate(('skin','outfit','accent')):draw.ellipse((x+25+j*28,y+541,x+43+j*28,y+559),fill=item[role])
    metadata=PngImagePlugin.PngInfo();metadata.add_text('Artwork','Original independent body-plan illustrations; silhouette panels use the opaque alpha mask with colour and facial detail removed.')
    image.save(ROOT/('silhouette-comparison.png' if silhouette else 'new-species-lineup.png'),format='PNG',pnginfo=metadata,optimize=True)


def validate():
    results=[]
    for item in FAMILY:
        file=ROOT/'svg'/f'{item["id"]}.svg'; root=ET.parse(file).getroot(); ids=[e.attrib['id'] for e in root.iter() if 'id'in e.attrib]
        assert len(ids)==len(set(ids)); assert sum('data-tentacle'in e.attrib for e in root.iter())==2
        for element in root.iter():
            assert element.tag.rsplit('}',1)[-1] not in ('script','foreignObject','image')
            for value in element.attrib.values():
                for ref in re.findall(r'url\(#([^)]+)\)',value):assert ref in ids,ref
        with Image.open(ROOT/'png'/f'{item["id"]}.png') as image:
            assert image.format=='PNG' and image.size==(1536,1536) and image.mode=='RGBA'
            alpha=image.getchannel('A');bbox=alpha.getbbox();assert alpha.getextrema()==(0,255)
            assert bbox[0]>0 and bbox[1]>0 and bbox[2]<1536 and bbox[3]<1536,(item['id'],bbox)
            assert image.info.get('Source SHA256')==hashlib.sha256(file.read_bytes()).hexdigest()
            results.append({'id':item['id'],'body_plan':item['species'],'size':list(image.size),'bounds':list(bbox)})
    (ROOT/'asset-validation.json').write_text(json.dumps({'mascots':10,'independent_body_plans':10,'preserved_nubi':((ROOT/'svg'/'nubi.svg').read_bytes()==(PRIOR/'svg'/'nubi.svg').read_bytes()) if (PRIOR/'svg'/'nubi.svg').is_file() else None,'two_head_tentacles_each':True,'results':results},indent=2)+'\n',encoding='utf-8')
    print('Ten species, SVG references, transparency, and PNG provenance verified.')


def build_studio():
    included=ROOT/'source'/'customizer-template.html'
    source=included if included.is_file() else PRIOR/'source'/'customizer-template.html'
    template=source.read_text(encoding='utf-8').replace('Fluffy Friends • Mascot colour studio','Fluffy Friends • Different creatures colour studio').replace('Different expressions, poses, and little quirks. Not just ten recolours.','Ten body plans. One shared lighting style.').replace('fluffy-friends-palettes-v1','fluffy-species-palettes-v1').replace('<label for="outfit">Clothing</label>','<label for="outfit">Body detail / clothing</label>').replace('Choose clothing colour','Choose body detail or clothing colour').replace('Clothing hex colour','Body detail or clothing hex colour')
    (ROOT/'source'/'customizer-template.html').write_text(template,encoding='utf-8')
    data=[dict(item,svg=(ROOT/'svg'/f'{item["id"]}.svg').read_text(encoding='utf-8'),variables=palette(item)) for item in FAMILY]
    (ROOT/'customizer.html').write_text(template.replace('__MASCOT_DATA__',json.dumps(data).replace('<','\\u003c')),encoding='utf-8')
    (ROOT/'characters.json').write_text(json.dumps(FAMILY,indent=2)+'\n',encoding='utf-8')
    for name in ('browser-tests.js','verify-browser.mjs','verify_customizer.py'):
        destination=ROOT/'source'/name
        if not destination.is_file():shutil.copyfile(PRIOR/'source'/name,destination)


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--only',default='');parser.add_argument('--no-render',action='store_true');parser.add_argument('--sheet-only',action='store_true');args=parser.parse_args()
    for name in ('svg','png'):(ROOT/name).mkdir(parents=True,exist_ok=True)
    if not args.sheet_only:
        for item in FAMILY:
            if args.only and args.only!=item['id']:continue
            source=ROOT/'svg'/f'{item["id"]}.svg';source.write_text(mascot(item),encoding='utf-8')
            if not args.no_render:
                print('Drawing '+item['name']+' / '+item['species'],flush=True)
                render(source,ROOT/'png'/f'{item["id"]}.png')
    if all((ROOT/'svg'/f'{c["id"]}.svg').is_file() for c in FAMILY):build_studio()
    if not args.only and not args.no_render:sheet();sheet(True);validate()


if __name__=='__main__':main()
