"""Sample the generated entrance studies into the existing four-ink actors.

Background, silhouettes, door grips and body contours come from the approved
frames. Only interior fur planes and the two registered face windows change.
"""
from functools import lru_cache
from pathlib import Path

from PIL import Image

from trevor_awakens import COLORS

SOURCE = Path('assets/art/source/trevor-215')
FACE_WINDOWS = ((74, 34, 86, 41), (65, 18, 96, 31))


def indexed(image):
    return bytes(min(range(4), key=lambda c: sum(
        (rgb[k] - COLORS[c][k]) ** 2 for k in range(3)))
        for rgb in image.convert('RGB').getdata())


@lru_cache(maxsize=1)
def studies():
    with Image.open(SOURCE / 'entrance-study.png') as source:
        assert source.size == (2048, 768)
        panels = tuple(indexed(source.crop((i*1024, 0, (i+1)*1024, 768))
                               .resize((160, 64), Image.Resampling.NEAREST))
                       for i in range(2))
    with Image.open(SOURCE / 'face-study.png') as source:
        assert source.size == (1448, 1086)
        # Register brow, eye, nose, smile and chin rows independently of the
        # large study's hair/ears. This crop keeps the smile on a sampled row.
        far_face = indexed(source.crop((270, 300, 1160, 940))
                           .resize((12, 7), Image.Resampling.NEAREST))
    return panels, far_face


def refine(pixels, pose):
    panels, far_face = studies()
    result = bytearray(pixels)
    body = (64, 39, 96, 51) if pose == 0 else (28, 31, 132, 64)
    for y in range(body[1], body[3]):
        for x in range(body[0], body[2]):
            if pose == 0 and y >= 44 and not (72 <= x < 89 and y < 50):
                continue  # Keep door edges and the first floor row untouched.
            pos = y*160+x
            # Re-ink only existing fur/chest pixels; preserve every black
            # contour and the pale muzzle, belly and fingers.
            if pixels[pos] in (1, 2) and panels[pose][pos] in (1, 2):
                result[pos] = panels[pose][pos]
    x0, y0, x1, y1 = FACE_WINDOWS[pose]
    for y in range(y0, y1):
        for x in range(x0, x1):
            result[y*160+x] = (far_face[(y-y0)*(x1-x0)+x-x0] if pose == 0
                              else panels[pose][y*160+x])
    return result
