"""One long rear-view hairstyle for all scales of the arena encounter."""
from collections import deque
from functools import lru_cache
from pathlib import Path

from PIL import Image

SOURCE = Path('assets/art/source/arena-hair-200/rear-study.png')


@lru_cache(maxsize=1)
def master():
    """Extract only the generated hair on the existing 96x128 sprite grid."""
    rgb = Image.open(SOURCE).convert('RGB').resize((96,128),Image.Resampling.NEAREST)
    gold = set()
    for y in range(38):
        for x in range(26,79):
            r,g,b = rgb.getpixel((x,y))
            if r > 150 and g > 105 and r-g > 18 and g-b > 30:
                gold.add((x,y))
    mask = set(gold)
    # Include the inked outline beside the blonde shapes, excluding the glow
    # and the generated jacket. Interior black strands remain opaque too.
    for x,y in gold:
        for yy in range(max(0,y-1),min(128,y+2)):
            for xx in range(max(0,x-1),min(96,x+2)):
                if max(rgb.getpixel((xx,yy))) < 90:
                    mask.add((xx,yy))
    outside = {(x,y) for y in range(128) for x in range(96)
               if (x in (0,95) or y in (0,127)) and (x,y) not in mask}
    queue = deque(outside)
    while queue:
        x,y = queue.popleft()
        for p in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
            if 0 <= p[0] < 96 and 0 <= p[1] < 128 and p not in mask and p not in outside:
                outside.add(p);queue.append(p)
    inks = Image.new('L',(96,128))
    alpha = Image.new('L',(96,128))
    for y in range(128):
        for x in range(96):
            if (x,y) not in outside:
                # Warm interior strands survive the distant reductions without
                # turning the back of her head into isolated black dots.
                edge = any(p in outside for p in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)))
                inks.putpixel((x,y),3 if (x,y) in gold else 0 if edge else 1)
                alpha.putpixel((x,y),255)
    return inks,alpha


def overlay(width,height):
    inks,alpha = master()
    return (inks.resize((width,height),Image.Resampling.NEAREST).tobytes(),
            alpha.resize((width,height),Image.Resampling.NEAREST).tobytes())


def apply(girl,mask,width,height):
    inks,alpha = overlay(width,height)
    girl,mask = bytearray(girl),bytearray(mask)
    for n,keep in enumerate(alpha):
        if keep:
            girl[n] = inks[n]
            mask[n] = 1
    return girl,bytes(mask)
