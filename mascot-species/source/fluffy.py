"""Fluffy: an original, soft-bodied cat mascot, authored as editable vector art.

The rig uses a head, two ears, upper arms, forearms, wrists, scarf and tail.
Face drawings are separate acting cels; the body is never a raster sprite.
"""
from lighting import path, ellipse


INK = '#213F40'
CREAM = '#FFF5DC'

CHARACTER = {
    'id': 'fluffy', 'name': 'Fluffy', 'role': 'Your small, fearless co-conspirator',
    'personality': 'Enormous feelings. Questionable plans. Always on your side. Fluffy gets things wrong, laughs, and tries again with you.',
    'species': 'Fluffy mint cat · Main mascot',
    'signature': 'Soft triangular cat ears, whiskery cheeks, one tiny fang, round paws, a curled tail, and an apricot bandana.',
    'skin': '#66C7AD', 'outfit': '#FFB176', 'accent': '#FFF1D2',
    'flagship': True, 'motion_character': 'Curious double-take, overenthusiastic hello, tiny victory hop; the tail always gives the game away.'
}


def group(content, attr, origin):
    return f'<g {attr} style="transform-origin:{origin[0]}px {origin[1]}px">{content}</g>'


def shape(d, fill='var(--skin)', stroke=None, width=2.5, extra=''):
    return path(d, fill, stroke, width, extra)


def fluffy_eye(x, y, side):
    contour = f'M{x-33} {y+8} C{x-36} {y-21} {x-21} {y-43} {x+1} {y-42} C{x+26} {y-42} {x+35} {y-19} {x+32} {y+10} C{x+30} {y+35} {x+12} {y+44} {x-8} {y+40} C{x-27} {y+37} {x-33} {y+26} {x-33} {y+8}Z'
    pupil = ellipse(x+6, y+4, 21, 29, INK)
    pupil += ellipse(x+10, y+17, 12, 12, '#3A6960')
    pupil += ellipse(x-1, y-8, 7.8, 10, '#FFFFFF')
    pupil += ellipse(x+15, y+12, 3.5, 4, '#FFFFFF')
    return group(shape(contour, CREAM) + group(pupil, 'data-pupil="true"', (x, y)), f'data-eye="{side}"', (x, y))


def palm(point=False):
    if point:
        # The paw reaches in one direction; no separate human index finger.
        return shape('M-20 -13 Q-10 -23 2 -16 L20 -12 Q34 -9 30 1 Q27 8 17 5 L12 4 Q23 10 17 17 Q9 24 -4 17 L-16 12 Q-26 4 -20 -13Z')
    out = shape('M-18 -12 C-28 -5 -29 12 -23 20 Q-18 29 -9 25 Q-2 34 7 26 Q21 31 26 17 C33 0 22 -17 8 -18 Q-6 -22 -18 -12Z')
    out += path('M-8 17 Q-4 20 0 17 M5 17 Q9 20 13 16', 'none', 'var(--skin-dark)', 1.7, 'opacity=".7"')
    return out


def limb(side):
    # Overlapping, unoutlined filled contours make a single soft limb.
    # The animation pivots are invisible; no cuff, socket or elbow seam is drawn.
    sign = 1 if side == 'right' else -1
    shoulder = (399, 423) if sign == 1 else (241, 423)
    sx, sy = shoulder
    hand = (sx+sign*52, sy+80)
    hx, hy = hand
    # One uninterrupted foreleg path, tucked beneath the torso at its root.
    silhouette = f'M{sx-sign*10} {sy-6} C{sx+sign*10} {sy-20} {sx+sign*34} {sy-6} {sx+sign*42} {sy+11} C{sx+sign*56} {sy+36} {sx+sign*41} {sy+45} {sx+sign*46} {sy+62} L{hx-sign*10} {hy+9} Q{hx-sign*19} {hy+19} {hx-sign*23} {hy+7} C{sx+sign*19} {sy+59} {sx+sign*32} {sy+50} {sx+sign*28} {sy+31} C{sx+sign*25} {sy+13} {sx+sign*7} {sy+8} {sx-sign*10} {sy+12}Z'
    upper = shape(silhouette)
    wrist = ''
    hand_art = '<g class="fluffy-palm">'+palm()+'</g>'
    if sign == 1:
        # Export-compatible semantic hooks; the pointed hand is a genuine cel.
        hand_art += '<g class="point-finger fluffy-point" opacity="0">'+palm(True)+'</g>'
    wrist = group(f'<g transform="translate({hx} {hy})">{hand_art}</g>', f'data-wrist="{side}"'+(' data-wave-hand="true"' if sign == 1 else ''), hand)
    upper += wrist
    return group(upper, f'data-arm="{side}"', shoulder)


def face():
    out = '<g data-face="true">'
    # Broad butterfly-shaped cheek patch stays readable at app-icon size.
    out += shape('M216 296 C215 264 246 250 273 267 C298 282 316 292 337 277 C362 257 395 261 412 285 C435 321 420 368 384 385 C345 407 270 403 236 376 C216 360 207 325 216 296Z', 'var(--accent)')
    out += '<g data-expression="open">'+fluffy_eye(268, 309, 'left')+fluffy_eye(369, 305, 'right')+'</g>'
    happy = path('M238 310 Q264 278 291 309 M343 307 Q367 276 393 304', 'none', INK, 9)
    out += '<g data-expression="happy" opacity="0">'+happy+'</g>'
    worried = path('M242 303 Q267 318 291 299 M345 297 Q370 315 392 300', 'none', INK, 8)
    out += '<g data-expression="worried" opacity="0">'+worried+'</g>'
    out += group(path('M241 257 Q258 241 284 246', 'none', INK, 8), 'data-brow="left"', (265, 252))
    out += group(path('M345 245 Q366 228 389 241', 'none', INK, 8), 'data-brow="right"', (367, 241))
    out += ellipse(229, 348, 19, 11, '#F39785', 'transform="rotate(12 229 348)"')
    out += ellipse(408, 340, 17, 10, '#F39785', 'transform="rotate(-12 408 340)"')
    out += shape('M307 337 Q319 331 331 337 Q332 346 320 351 Q309 347 307 337Z', INK)
    out += path('M320 349 L320 358 M304 355 Q311 364 320 358 Q330 364 338 353', 'none', INK, 3)
    smile = shape('M290 358 Q324 378 357 349 C355 384 336 398 315 390 Q300 384 290 358Z', INK)
    smile += shape('M337 361 L348 357 L342 374Z', '#FFFFFF')
    smile += shape('M310 383 Q325 374 340 385 Q325 398 310 383Z', '#F29289')
    out += group('<g data-mouth-cel="smile">'+smile+'</g><g data-mouth-cel="oh" opacity="0">'+ellipse(324, 373, 12, 17, INK)+'</g><g data-mouth-cel="think" opacity="0">'+path('M311 374 Q326 366 340 371', 'none', INK, 5)+'</g>', 'data-mouth="true"', (324, 370))
    out += ellipse(215, 329, 2.3, 2.3, INK)+ellipse(220, 319, 2.3, 2.3, INK)
    out += '<g data-whiskers="true">'+path('M232 356 Q207 349 187 352 M230 367 Q207 365 191 371 M397 351 Q420 342 439 346 M398 362 Q424 357 441 362', 'none', INK, 2.8, 'opacity=".65"')+'</g>'
    return out+'</g>'


def fluffy_creature():
    tail = shape('M391 491 C420 510 458 512 481 489 C505 465 490 438 474 416 C454 389 458 355 480 340 C501 325 527 336 536 356 C546 377 534 395 516 397 C499 399 488 388 493 375 C496 367 504 364 511 368 C515 371 513 377 509 379 C521 382 531 371 526 359 C520 343 500 339 485 351 C464 368 469 390 487 416 C510 450 515 481 493 508 C468 538 421 537 390 510Z', 'var(--skin-dark)')
    tail += shape('M480 340 C501 325 527 336 536 356 C546 377 534 395 516 397 C499 399 488 388 493 375 C496 367 504 364 511 368 Q518 372 509 379 C521 382 531 371 526 359 C520 343 500 339 485 351Z', 'var(--accent)')
    out = group(tail, 'data-tail="true"', (412, 488))
    # Limbs are tucked behind the body, so the shoulder disappears into fur.
    out += limb('left')+limb('right')
    out += group(ellipse(265, 541, 35, 21, 'var(--skin-deep)')+shape('M233 540 Q247 523 276 529 Q299 533 298 548 Q268 562 236 551Z'), 'data-foot="left"', (267, 532))
    out += group(ellipse(365, 541, 35, 21, 'var(--skin-deep)')+shape('M333 538 Q350 523 375 529 Q402 533 400 548 Q368 562 336 551Z'), 'data-foot="right"', (366, 532))
    body = 'M256 384 C227 397 219 450 227 493 C233 526 270 540 318 541 C371 543 405 528 409 497 C420 454 398 405 371 385Z'
    # The shoulder contour must not cut across the behind-the-body forelegs.
    out += shape(body, 'var(--skin)')
    out += shape('M240 516 Q318 546 401 513 C384 539 350 544 318 541 Q265 542 240 516Z', 'var(--skin-dark)')
    out += shape('M286 416 C314 401 346 415 360 442 C379 472 363 508 331 515 C302 526 268 507 266 476 C262 448 270 426 286 416Z', 'var(--accent)')
    scarf_tail = shape('M369 414 Q399 416 418 435 Q401 442 388 427 Q394 442 384 451 Q373 438 367 423Z', 'var(--outfit)')
    out += group(scarf_tail, 'data-scarf="true"', (378, 420))
    # The fabric belongs to the torso and hangs under the chin. It is not a
    # rigid ring attached to the rotating head.
    out += '<g data-bandana="true">'+shape('M275 405 Q319 418 361 408 Q356 423 339 438 Q329 447 324 449 Q318 446 310 438 Q292 421 275 413Z', 'var(--outfit)')
    out += shape('M359 414 Q347 432 327 446 Q323 448 320 446 Q339 429 345 416Z', 'var(--outfit-dark)')
    out += path('M288 421 Q303 430 317 428', 'none', 'var(--outfit-dark)', 1.7, 'opacity=".4"')+'</g>'
    # Ears move with the head, then lag independently around their roots.
    head = group(shape('M202 262 C190 234 182 198 190 167 Q192 156 203 164 C233 181 254 203 271 226Z')+shape('M205 230 Q197 209 199 187 Q225 200 243 223Z', 'var(--outfit)'), 'data-ear="left"', (231, 238))
    head += group(shape('M371 224 Q404 181 434 164 Q444 157 447 169 C457 199 450 237 436 265Z')+shape('M399 224 Q418 200 437 188 Q439 209 430 235Z', 'var(--outfit)'), 'data-ear="right"', (405, 238))
    outline = 'M203 254 C216 227 243 213 276 208 Q271 197 281 190 Q294 187 304 207 Q314 197 323 198 Q335 194 347 207 C390 204 422 224 439 255 Q457 290 450 330 C443 390 392 422 319 423 C248 423 202 396 189 351 C178 310 183 278 203 254Z'
    head += shape(outline, 'var(--skin)', 'var(--skin-dark)', 2)
    head += shape('M199 366 Q242 405 281 404 Q354 428 421 392 L440 368 L449 379 L429 383 C406 413 365 424 319 424 C270 424 229 411 209 384 L189 378Z', 'var(--skin-dark)')
    head += shape('M235 247 Q254 228 281 225 Q266 237 260 250Z', 'var(--skin-light)')
    head += face()
    out += group(head, 'data-head="true"', (320, 412))
    # Small graphic bursts belong to the acting, only visible during a victory.
    for i, (x, y, angle) in enumerate(((177, 193, -20), (479, 231, 20), (431, 121, 18))):
        spark = shape('M0 -13 Q3 -3 12 0 Q3 3 0 14 Q-3 3 -12 0 Q-3 -3 0 -13Z', 'var(--outfit)')
        out += group(f'<g transform="translate({x} {y}) rotate({angle})">{spark}</g>', f'data-spark="{i}" opacity="0"', (x, y))
    return out
