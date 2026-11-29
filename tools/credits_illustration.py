"""Registered resting portrait and the ten-row shoe update for the credits."""
from functools import lru_cache, partial
from pathlib import Path

from PIL import Image, ImageChops

from hero_illustration import indexed as quantize_inks

# These source inks belong to the approved credits artwork. Do not inherit
# a later basketball scene's palette when reducing this portrait.
indexed = partial(quantize_inks, inks=((0, 0, 0), (106, 26, 53),
                                     (0, 190, 211), (250, 173, 118)))

SOURCE = Path('assets/art/source/credits-192')
SHOE = (112, 33, 136, 43)


def shoe_finish(image, lifted):
    """Trace the user's shoe corrections on the native 160 x 64 grid."""
    # Fixed cuff, shared by the resting and raised shoe.
    cyan = [(117,32),(110,33),(111,33),(118,33)]
    # Alternate lace pairs follow the toe's upward tilt in the tap pose.
    lace_rows = ((35,(122,123,126,127)),(36,(120,121,124,125))) if lifted else (
        (36,(120,121,124,125)),(37,(122,123,126,127)))
    cyan += [(x,y) for y,xs in lace_rows for x in xs]
    # Extended shoe: connect the lace strip and give the side panel a
    # continuous edge. The magenta sole remains the original silhouette.
    cyan += [(139,49),(140,49),(133,50),(134,50),(135,50),(138,50),
             (136,51),(134,52),(135,52),(136,52),
             (130,53),(131,53),(132,53),(134,53),
             (128,54),(129,54),(130,54),(131,54),(132,54)]
    for point in cyan:
        image.putpixel(point,2)
    for point in ((125,49),(131,49),(132,49),(122,53)):
        image.putpixel(point,0)
    return image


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
            # Original neon grid, before the staggered wooden-court pass
            # (241faf4). Preserve its cyan diagonals and magenta courses.
            ink = 0
            if y == 60 or (x + y//3) % 24 == 0:
                ink = 2
            elif y % 12 == 0:
                ink = 1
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
    return shoe_finish(image,lifted)


def lifted_rows():
    patch = portrait(True).crop(SHOE)
    pixels = patch.tobytes()
    return tuple(''.join(str(ink) for ink in pixels[row*24:(row+1)*24])
                 for row in range(10))
