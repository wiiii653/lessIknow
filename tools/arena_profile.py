"""Registered generated profile for the eighteen-frame arena arrival."""
from functools import lru_cache
from pathlib import Path
from PIL import Image

SOURCE = Path('assets/art/source/arena-profile-201/profile-study.png')
LEFT, TOP, WIDTH, HEIGHT = 47, 6, 11, 17
CROP = (300,235,950,1340)


@lru_cache(maxsize=1)
def patch():
    image = Image.open(SOURCE).convert('RGBA').crop(CROP).resize(
        (WIDTH,HEIGHT),Image.Resampling.NEAREST)
    inks,mask = bytearray(WIDTH*HEIGHT),bytearray(WIDTH*HEIGHT)
    for y in range(HEIGHT):
        for x in range(WIDTH):
            r,g,b,a = image.getpixel((x,y));n=y*WIDTH+x
            mask[n] = a >= 112
            inks[n] = (0 if max(r,g,b)<90 else
                       1 if (r<210 and r>g*1.2) or (r>g*1.6 and b>g) else 3)
    # At eleven columns, direct sampling splits the illustrated eye into dots.
    # Resolve its brow, upper lid and pupil explicitly on the native grid.
    for y in range(10,14):
        for x in range(52,56):
            n=(y-TOP)*WIDTH+x-LEFT
            if mask[n]:inks[n]=3
    for x,y,ink in ((50,11,1),(53,10,1),(54,10,1),(53,12,0),(54,12,0),(54,13,0)):
        n=(y-TOP)*WIDTH+x-LEFT
        if mask[n]:inks[n]=ink
    return bytes(inks),bytes(mask)


def apply(frame,offset,camera):
    from arena_art import background
    plate=background();inks,mask=patch();out=bytearray(frame)
    for y in range(HEIGHT):
        for x in range(WIDTH):
            sx,sy=LEFT+x,TOP+y
            target=sy*160+sx+offset;n=y*WIDTH+x
            if mask[n]:
                out[target]=inks[n]
            elif sx>=52 and sy<=20:
                # Remove the old protruding face contour using this frame's
                # actual background coordinate, not the character displacement.
                out[target]=plate[sy*200+sx+offset+camera]
    return bytes(out)
