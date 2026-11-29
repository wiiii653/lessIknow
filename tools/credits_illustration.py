"""Registered resting portrait and the ten-row shoe update for the credits."""
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageChops

from hero_illustration import indexed

SOURCE = Path('assets/art/source/credits-192')
SHOE = (112, 33, 136, 43)


@lru_cache(maxsize=2)
def actor(lifted=False):
    name = 'lifted.png' if lifted else 'rest.png'
    image = Image.open(SOURCE / name).convert('RGBA')
    # Reduce ink coverage, rather than averaged RGB. Mixing black with skin
    # creates false wine pixels and loses the eyes at the native resolution.
    source = indexed(image)
    alpha = image.getchannel('A')
    coverage = []
    for ink in range(4):
        mask = source.point([255 if value == ink else 0 for value in range(256)], 'L')
        mask = ImageChops.multiply(mask, alpha).resize((144, 56), Image.Resampling.BOX)
        coverage.append(mask.tobytes())
    reduced = source.resize((144, 56), Image.Resampling.NEAREST)
    pixels = bytearray(144*56)
    for n in range(len(pixels)):
        values = [mask[n] for mask in coverage]
        total = sum(values)
        x, y = n % 144, n // 144
        threshold = .20 if 15 <= x < 36 and 12 <= y < 27 else .32
        pixels[n] = 0 if total and values[0] >= total*threshold else values.index(max(values))
    reduced.frombytes(bytes(pixels))
    result = reduced.convert('RGBA')
    alpha = alpha.resize((144, 56), Image.Resampling.BOX)
    result.putalpha(alpha.point(lambda value: 255 if value >= 112 else 0))
    return result


@lru_cache(maxsize=1)
def floor():
    image = Image.new('P', (160, 64))
    image.putpalette(indexed(Image.new('RGB', (1, 1))).getpalette())
    for y in range(9, 64):
        for x in range(160):
            board = (x + y//3 + (24 if y//12 % 2 else 0)) % 48
            # Continuous courses and staggered end joints restore the wood
            # surface. Short pink glints sit beside the cyan seams.
            ink = 0
            if y == 60:
                ink = 2
            elif y % 12 == 0:
                ink = 1 if board < 12 else 2
            elif board == 0:
                ink = 2
            elif y % 12 == 2 and 4 <= board < 16:
                ink = 2
            image.putpixel((x, y), ink)
    return image


@lru_cache(maxsize=2)
def portrait(lifted=False):
    image = floor().copy()
    figure = actor(lifted)
    alpha = figure.getchannel('A')
    # The contact shadow follows the opaque silhouette and keeps floor seams
    # away from the contour. Source black stays opaque inside the hair.
    image.paste(0, (11, 8), alpha)
    image.paste(indexed(figure), (8, 6), alpha)
    return image


def lifted_rows():
    patch = portrait(True).crop(SHOE)
    pixels = patch.tobytes()
    return tuple(''.join(str(ink) for ink in pixels[row*24:(row+1)*24])
                 for row in range(10))
