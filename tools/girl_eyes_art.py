"""Registered four-ink eye animation from the kiss-style portrait studies."""
from functools import lru_cache
from pathlib import Path

from PIL import Image

SOURCE = Path('assets/art/source/eyes-218')
SIZE = (160, 64)
PALETTE = ((0, 0, 0), (222, 152, 138), (132, 65, 80), (247, 209, 134))
EYE_WINDOWS = ((8, 22, 64, 40), (96, 22, 152, 40))
IRIS_CENTRES = (39.5, 121.0)
GLANCE_OFFSETS = (-6, 0, 0, 6)


def sample(name):
    with Image.open(SOURCE / name) as source:
        image = source.convert('RGB').resize(SIZE, Image.Resampling.NEAREST)
        return bytes(min(range(4), key=lambda i: sum(
            (rgb[k]-PALETTE[i][k])**2 for k in range(3)))
            for rgb in image.getdata())


@lru_cache(maxsize=1)
def eye_layers():
    """Separate sclera/iris from stationary lashes, lower lids and face."""
    master = sample('open-study.png')
    layers = []
    for cx, (x0, y0, x1, y1) in zip(IRIS_CENTRES, EYE_WINDOWS):
        aperture = set()
        iris = {}
        for y in range(y0, y1):
            for x in range(x0, x1):
                n = y*160+x
                ink = master[n]
                # The pupil is the only black component inside the aperture;
                # the black upper lash remains anchored when the iris moves.
                pupil = ((x-cx)/4.8)**2 + ((y-31.5)/3.5)**2 <= 1
                circle = ((x-cx)/10.8)**2 + ((y-32)/7.0)**2 <= 1.08
                if 27 <= y <= 38 and circle and (ink != 0 or pupil):
                    iris[n] = ink
                    aperture.add(n)
                if ink == 3:
                    aperture.add(n)
        layers.append((frozenset(aperture), iris))
    return master, tuple(layers)


@lru_cache(maxsize=1)
def frames():
    master, layers = eye_layers()
    closed = sample('blink-study.png')
    result = []
    for phase, offset in enumerate(GLANCE_OFFSETS):
        image = bytearray(master)
        if phase == 2:
            # Import only the lids; the hair, brows, cheeks and bridge are
            # byte-identical to the open master, avoiding generated-frame drift.
            for x0, y0, x1, y1 in EYE_WINDOWS:
                for y in range(y0, y1):
                    image[y*160+x0:y*160+x1] = closed[y*160+x0:y*160+x1]
        elif offset:
            for aperture, iris in layers:
                for n in iris:
                    image[n] = 3
                for n, ink in iris.items():
                    destination = n+offset
                    if destination in aperture:
                        image[destination] = ink
        result.append(bytes(image))
    return tuple(result)
