"""Convert the approved illustrated hero to the existing ANTIC E frame layout."""
from collections import deque
from functools import lru_cache
from pathlib import Path

from PIL import Image

SOURCE = Path('assets/art/source/hero-210')
INKS = ((0, 0, 0), (32, 103, 116), (128, 80, 176), (187, 125, 104))
# Restore the pre-rework hero palette while retaining the approved new art.
PALETTE = (0x00, 0x46, 0x9a, 0x2a)
# Full actor extents in the existing 160 by 56 stage. The three dribble
# variants share the initial pose outside the fixed 44 by 28 arm update.
PLACEMENTS = ((29, 5, 96, 55), (29, 5, 96, 55), (45, 14, 86, 54),
              (49, 5, 104, 43), (57, 0, 121, 46), (68, 10, 125, 55),
              (29, 5, 96, 55), (29, 5, 96, 55))
ARM = (64, 16, 108, 44)


def indexed(image, inks=INKS):
    palette = Image.new('P', (1, 1))
    palette.putpalette([channel for ink in inks for channel in ink] + [0] * 756)
    return image.convert('RGB').quantize(palette=palette, dither=Image.Dither.NONE)


@lru_cache(maxsize=1)
def actors():
    atlas = Image.open(SOURCE / 'poses.png').convert('RGBA')
    width, height = atlas.width // 4, atlas.height // 2
    result = []
    for pose, (left, top, right, bottom) in enumerate(PLACEMENTS):
        col, row = pose % 4, pose // 4
        cell = atlas.crop((col*width, row*height, (col+1)*width, (row+1)*height))
        # Ignore isolated low-alpha edge pixels when finding the sprite extents.
        mask = cell.getchannel('A').point(lambda value: 255 if value >= 160 else 0)
        bounds = mask.getbbox()
        if bounds is None:
            raise ValueError(f'Empty hero sprite {pose}')
        cell = cell.crop(bounds)
        # Classify the original ink before sampling. Averaging black lines
        # against skin turns them teal and erases the eyes, fingers and folds.
        color = indexed(cell).resize((right-left, bottom-top), Image.Resampling.NEAREST)
        cell = cell.resize((right-left, bottom-top), Image.Resampling.BOX)
        alpha = cell.getchannel('A').point(lambda value: 255 if value >= 112 else 0)
        canvas = Image.new('RGBA', (160, 56))
        color = color.convert('RGB')
        color.putalpha(alpha)
        canvas.paste(color, (left, top))
        result.append(canvas)
    return result


@lru_cache(maxsize=1)
def court():
    source = Image.open(SOURCE / 'court.png')
    result = indexed(source.resize((160, 56), Image.Resampling.BOX))
    # Preserve the fine floor joints without thickening the small net mesh.
    ink = indexed(source).point(lambda value: 255 if value == 0 else 0, mode='L')
    ink = ink.resize((160, 56), Image.Resampling.BOX)
    floor_ink = Image.new('L', result.size)
    floor_ink.paste(ink.crop((0, 47, 160, 56)).point(
        lambda value: 255 if value >= 64 else 0), (0, 47))
    result.paste(0, (0, 0), floor_ink)
    # Import only the taller board's top strip. The approved court, rim,
    # target, net and floor retain their existing native pixels elsewhere.
    taller = indexed(Image.open('assets/art/source/hero-212/court.png').resize(
        (160, 56), Image.Resampling.BOX))
    top = (108, 0, 158, 7)
    result.paste(taller.crop(top), top[:2])
    return result


@lru_cache(maxsize=4)
def dribble_arm(pose):
    """Keep only the connected moving arm, registered at the fixed shoulder."""
    actor = actors()[pose]
    if pose == 6:
        # The low-palm drawing's shoulder is three clocks right of the base
        # shoulder after silhouette fitting. Align the shared shoulder joint.
        registered = Image.new('RGBA', actor.size)
        registered.paste(actor, (-3, 0))
        actor = registered
    alpha = actor.getchannel('A')
    # The diagonal follows the gap between the arm and the fixed jersey/knee.
    # Rows above 23 stay in the base portrait, including the shoulder joint.
    candidates = {(x, y) for y in range(23, ARM[3])
                  for x in range(max(min(77, 67+y-23),
                                     76 if y >= 32 else 75 if y >= 30 else 67), ARM[2])
                  if alpha.getpixel((x, y))}
    root = min(candidates, key=lambda p: (p[0]-70)**2 + (p[1]-23)**2)
    connected = {root}
    queue = deque([root])
    while queue:
        x, y = queue.popleft()
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                point = (x+dx, y+dy)
                if point in candidates and point not in connected:
                    connected.add(point)
                    queue.append(point)
    # Disconnected fragments at the knee belong to the fixed body.
    mask = Image.new('L', actor.size)
    for point in connected:
        mask.putpixel(point, 255)
    return indexed(actor), mask


@lru_cache(maxsize=8)
def frame(pose):
    if pose in (1, 6, 7):
        stable = frame(0).copy()
        _, old_arm = dribble_arm(0)
        arm, mask = dribble_arm(pose)
        stable.paste(court(), (0, 0), old_arm)
        stable.paste(arm, (0, 0), mask)
        return stable
    composite = court().copy()
    actor = actors()[pose]
    composite.paste(indexed(actor), (0, 0), actor.getchannel('A'))
    return composite


@lru_cache(maxsize=3)
def shattered(stage):
    if stage not in (1, 2, 3):
        raise ValueError('Invalid glass stage')
    atlas = Image.open('assets/art/source/hero-213/fracture-masks.png').convert('RGB')
    width = atlas.width / 3
    # Exclude the mask sheet's black separators. White retains glass, black
    # removes it, and cyan supplies a small number of sharp reflective edges.
    pane = atlas.crop((round((stage-1)*width)+6, 6,
                       round(stage*width)-6, atlas.height-6))
    cracks = Image.new('L', pane.size)
    glints = Image.new('L', pane.size)
    cracks.putdata([255 if max(pixel) < 90 else 0 for pixel in pane.getdata()])
    glints.putdata([255 if g > 150 and b > 150 and r < 100 else 0
                   for r, g, b in pane.getdata()])
    cracks = cracks.resize((44, 22), Image.Resampling.BOX)
    glints = glints.resize((44, 22), Image.Resampling.BOX)
    background = court().copy()
    for y in range(22):
        for x in range(43):
            # Preserve the outer frame and the complete rim/net assembly.
            # The target rectangle is on the glass and breaks with the pane.
            if y >= 20 - x*5/44 or (3 <= x <= 20 and y >= 8):
                continue
            if glints.getpixel((x, y)) >= 36:
                background.putpixel((112+x, y), 2)
            elif cracks.getpixel((x, y)) >= 56:
                background.putpixel((112+x, y), 0)
    actor = actors()[5]
    background.paste(indexed(actor), (0, 0), actor.getchannel('A'))
    return background
