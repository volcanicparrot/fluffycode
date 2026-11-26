"""Compose review art from the shipped SVG render and actual browser poses."""
from pathlib import Path
from PIL import Image, ImageDraw
from lighting import font

ROOT = Path(__file__).resolve().parent.parent
PAPER = '#FFF9ED'
INK = '#213F40'
MUTED = '#4D6862'


def place_art(canvas, source, box, opaque_background=False):
    with Image.open(source) as original:
        art = original.convert('RGBA')
        if opaque_background:
            # Browser evidence uses a solid paper stage; retain it as evidence.
            art.thumbnail((box[2], box[3]), Image.Resampling.LANCZOS)
        else:
            mask = art.getchannel('A').point(lambda value: 255 if value > 230 else 0)
            art = art.crop(mask.getbbox())
            art.thumbnail((box[2], box[3]), Image.Resampling.LANCZOS)
        canvas.paste(art, (box[0]+(box[2]-art.width)//2, box[1]+(box[3]-art.height)//2), art)


def main():
    hero = Image.new('RGB', (1800, 1120), PAPER)
    draw = ImageDraw.Draw(hero)
    draw.text((90, 90), 'Fluffy.', font=font(126, True), fill=INK)
    draw.multiline_text((99, 272), 'Your small, fearless\nco-conspirator.', font=font(43, True), fill=INK, spacing=10)
    draw.multiline_text((101, 432), 'Enormous feelings.\nQuestionable plans.\nAlways on your side.', font=font(29), fill=MUTED, spacing=15)
    draw.multiline_text((102, 638), 'Cat ears. A curled tail. Whiskers.\nOne tiny, gloriously unhelpful fang.', font=font(23), fill=MUTED, spacing=10)
    for index, (colour, label) in enumerate((('#66C7AD','Mint'),('#FFB176','Apricot'),('#FFF1D2','Cream'))):
        x = 103+index*155
        draw.rounded_rectangle((x, 826, x+90, 851), radius=10, fill=colour)
        draw.text((x, 866), label, font=font(20), fill=MUTED)
    draw.text((102, 1028), 'FluffyCode · Original flagship mascot', font=font(21), fill=MUTED)
    place_art(hero, ROOT/'png'/'fluffy.png', (735, 74, 1020, 980))
    hero.save(ROOT/'review'/'meet-fluffy.png', optimize=True)

    sheet = Image.new('RGB', (1500, 1230), '#F6F5F0')
    draw = ImageDraw.Draw(sheet)
    draw.text((58, 35), 'The same Fluffy. Six different feelings.', font=font(40, True), fill=INK)
    notes = [('idle','Just hanging out.'),('wave','Oh! Hey, you!'),('point','Wait. Look at this.'),('cheer','WE DID THAT.'),('think','Okay, but what if…'),('oops','Whoops. We go again.')]
    for i, (action, caption) in enumerate(notes):
        x = (i%3)*500
        y = 125+(i//3)*540
        place_art(sheet, ROOT/'review'/f'fluffy-{action}-pose.png', (x+10,y,480,480), True)
        draw.text((x+45,y+465), caption, font=font(26,True), fill=INK)
        draw.text((x+46,y+503), action.capitalize(), font=font(19), fill=MUTED)
    sheet.save(ROOT/'review'/'fluffy-expressions.png', optimize=True)
    # Read the actual animated output over time, not just the six hero poses.
    beats = Image.new('RGB', (1800, 870), '#F6F5F0')
    draw = ImageDraw.Draw(beats)
    draw.text((45, 24), 'The acting between the poses.', font=font(37, True), fill=INK)
    for row, action in enumerate(('wave', 'cheer')):
        with Image.open(ROOT/'review'/f'fluffy-{action}-60fps.png') as animation:
            frames = []
            elapsed = 0
            for index in range(animation.n_frames):
                animation.seek(index)
                frames.append((elapsed, animation.copy().convert('RGBA')))
                elapsed += animation.info['duration']
            for column, fraction in enumerate((0, .18, .30, .45, .65, .9)):
                chosen = max((frame for frame in frames if frame[0] <= elapsed*fraction), key=lambda frame: frame[0])[1].copy()
                chosen.thumbnail((300,300), Image.Resampling.LANCZOS)
                x=column*300;y=104+row*385
                beats.paste(chosen, (x,y), chosen)
                draw.text((x+30,y+290), f'{action.capitalize()} · {fraction*elapsed/1000:.2f}s', font=font(21,True), fill=INK)
    beats.save(ROOT/'review'/'fluffy-motion-beats.png', optimize=True)
    print('Composed meet-fluffy.png and the six-act character sheet from shipped artwork.')


if __name__ == '__main__':
    main()
