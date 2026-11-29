"""Normalize storyboard panels before sampling the three training frames."""
from pathlib import Path

from PIL import Image

SOURCE = Path('assets/art/source/act1_practice_storyboard_v011.png')
SIZE = (160, 64)
# Equal 936 x 547 windows exclude the storyboard's frame and gutters.
# The last panel has two extra source rows: remove one at each edge.
BOXES = ((4, 5, 940, 552), (4, 559, 940, 1106), (4, 1114, 940, 1661))


def frames():
    with Image.open(SOURCE) as source:
        if source.size != (944, 1667):
            raise ValueError('practice storyboard dimensions changed; review panel crops')
        return tuple(source.convert('RGB').crop(box).resize(SIZE, Image.Resampling.NEAREST)
                     for box in BOXES)


if __name__ == '__main__':
    Path('build/practice-storyboard.rgb').write_bytes(b''.join(frame.tobytes() for frame in frames()))
