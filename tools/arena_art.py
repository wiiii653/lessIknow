"""ATARI ARENA palette conversion and production plate assets."""
from pathlib import Path
from functools import lru_cache
from collections import deque
from school_story import color

FUJI=("0000101010000","0000101010000","0000101010000",
      "0000101010000","0001101011000","0001001001000",
      "0011001001100","0110001000110","1100001000011")
FUJI_ORIGIN=(17,15)
FORECOURT_TOP = 54


@lru_cache(maxsize=1)
def forecourt():
    """Sample one paving surface below the existing curved entrance curb."""
    from PIL import Image
    with Image.open('assets/art/source/arena-217/forecourt-study.png') as source:
        assert source.size == (2172, 724)
        image = source.convert('RGB').resize((200, 64), Image.Resampling.NEAREST)
        pixels = bytes(color(rgb) for rgb in
                       image.crop((0, FORECOURT_TOP, 200, 64)).getdata())
    assert len(pixels) == 200*(64-FORECOURT_TOP)
    assert set(pixels) == {0, 1}, 'Forecourt must contain paving and joints only'
    return pixels


def logo(pixels,width,left,top,ink=3,small=False,alpha=None):
    rows=("0010100","0010100","0010100","0110110","1101011") if small else (
        "0000101010000","0000101010000","0000101010000","0000101010000",
        "0001101011000","0001001001000","0011001001100","0110001000110",
        "1100001000011")
    for y,row in enumerate(rows):
        for x,bit in enumerate(row):
            n=(top+y)*width+left+x
            if bit=='1' and (alpha is None or alpha[n]):pixels[n]=ink


@lru_cache(maxsize=4)
def background(interior=False, *, polished=True):
    name='arena-interior-v151.rgb' if interior else 'arena-exterior-v151.rgb'
    rgb=Path('build',name).read_bytes()
    assert len(rgb)==(160*56 if interior else 200*64)*3
    p=bytearray(color(rgb[i:i+3]) for i in range(0,len(rgb),3))
    if interior:
        # Reduce distant stands to sparse lights so player silhouettes read.
        for y in range(27,48):
            for x in range(160):
                n=y*160+x;ink=p[n]
                if ink==2:p[n]=2 if y%4==1 and x%8<3 else 0
                elif ink==3:p[n]=3 if x%24<2 else 0
                elif ink==1:p[n]=1 if 32<=y<=33 else 0
        for y in range(50,56):
            for x in range(160):p[y*160+x]=3
    elif polished:
        p = exterior_finish(p)
    return bytes(p)


def exterior_finish(original):
    """Model the existing facade on its 200x64 grid, retaining sign and curb."""
    out = bytearray(original)
    for y in range(64):
        for x in range(200):
            n = y*200+x
            ink = original[n]
            # Reflected sky breaks across the glazing, behind existing mullions.
            glass = (24 <= y <= 27 and (x < 48 or x > 151)) or 39 <= y <= 49
            if ink == 2 and glass:
                band = (x + y//2) % 26
                inset = all(original[n+d] == 2 for d in (-201,-200,-199,-1,1,199,200,201))
                if band >= 17 and inset:
                    out[n] = 0
                elif band in (4, 5) and inset and y in (25, 26, 40, 41, 46, 47):
                    out[n] = 3
            # A dark lower lip makes the canopy project over the entrance.
            if ink == 1 and y == 31 and 49 <= x <= 150:
                out[n] = 0
            # Shade the sides of the entrance piers, preserving their light faces.
            if ink == 3 and 38 <= y <= 50 and x in (68, 69, 99, 100, 128, 129):
                out[n] = 1
    # Replace the sports markings and the former partial paving overlay
    # together. All shots sample this same world-space forecourt plate.
    out[FORECOURT_TOP*200:] = forecourt()
    return out


@lru_cache(maxsize=1)
def pan_forecourt_actor():
    """Recover the moving actor over the ground from all registered party views.

    The court moves relative to her between views. A pixel that differs from
    that view's plate belongs to the actor; matching ground in the underarm
    gaps remains outside the mask. Unioning all views protects actor colors
    which coincidentally match a court stripe in one particular frame.
    """
    from school_parallax import party_frames, FACE_OFFSETS, CAMERA_OFFSETS
    plate = background(polished=False)
    return frozenset((x-offset, y)
                     for frame, offset, camera in zip(party_frames(), FACE_OFFSETS, CAMERA_OFFSETS)
                     for y in range(FORECOURT_TOP, 64) for x in range(160)
                     if frame[y*160+x] != plate[y*200+x+camera])


def restore_pan_background(frame, camera, actor_offset=0):
    """Replace border-connected plate pixels, protecting enclosed actor ink."""
    old = background(polished=False)
    new = background()
    available = {y*160+x for y in range(64) for x in range(160)
                 if frame[y*160+x] == old[y*200+x+camera]}
    # Matching blue can also occur inside the jacket. Protect each occupied
    # actor row through its outermost non-plate pixels before flood filling.
    for y in range(64):
        occupied = [x for x in range(160) if y*160+x not in available]
        if occupied:
            available.difference_update(range(y*160+min(occupied), y*160+max(occupied)+1))
    border = list(range(160)) + list(range(63*160,64*160))
    border += [y*160+x for y in range(64) for x in (0,159)]
    outside = set(border) & available
    queue = deque(outside)
    while queue:
        n = queue.popleft(); x,y = n%160,n//160
        for xx,yy in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
            j = yy*160+xx
            if 0 <= xx < 160 and 0 <= yy < 64 and j in available and j not in outside:
                outside.add(j);queue.append(j)
    out = bytearray(frame)
    for n in outside:
        y,x = divmod(n,160)
        out[n] = new[y*200+x+camera]
    # The broad row protection above is intentionally conservative around the
    # jacket/face. On the forecourt use the registered actor mask, so the old
    # court does not remain trapped between her arm and body.
    actor = pan_forecourt_actor()
    for y in range(FORECOURT_TOP, 64):
        for x in range(160):
            n = y*160+x
            out[n] = frame[n] if (x-actor_offset, y) in actor else new[y*200+x+camera]
    return out


def inside(x,y,polygon):
    odd=False
    for (ax,ay),(bx,by) in zip(polygon,polygon[1:]+polygon[:1]):
        if (ay>y)!=(by>y) and x<(bx-ax)*(y-ay)/(by-ay)+ax:odd=not odd
    return odd


def actor_mask(image,polygons,height):
    """Use colored connected artwork and its keyline inside a loose guide."""
    guides={y*160+x for y in range(height) for x in range(160)
            if any(inside(x+.5,y+.5,p) for p in polygons)}
    expanded=set(guides)
    for n in guides:
        x,y=n%160,n//160
        for yy in range(max(0,y-1),min(height,y+2)):
            for xx in range(max(0,x-1),min(160,x+2)):expanded.add(yy*160+xx)
    visited=set();selected=set()
    for start in guides:
        if start in visited or not image[start]:continue
        todo=[start];visited.add(start);component=set()
        while todo:
            n=todo.pop();component.add(n);x,y=n%160,n//160
            for xx,yy in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                j=yy*160+xx
                if 0<=xx<160 and 0<=yy<height and j not in visited and image[j]==image[start]:
                    visited.add(j);todo.append(j)
        if len(component&expanded)*10>=len(component)*9:selected|=component
    mask=set(selected)
    # The boy artwork uses literal black for hair, eye line, and the jacket's
    # inner contour.  Those pixels are indistinguishable from the black key
    # at this resolution, so preserve black pixels inside the hand-drawn
    # silhouette guide as opaque actor pixels.  This also closes tiny gaps
    # introduced when the source is reduced to 160x64.
    mask.update(n for n in guides if image[n]==0 or n//160>=48)
    for n in selected:
        x,y=n%160,n//160
        for yy in range(max(0,y-1),min(height,y+2)):
            for xx in range(max(0,x-1),min(160,x+2)):
                j=yy*160+xx
                if image[j]==0:mask.add(j)
    outside=set();queue=deque()
    for n in (list(range(160))+list(range((height-1)*160,height*160))+
              [y*160 for y in range(height)]+[y*160+159 for y in range(height)]):
        if n not in mask and n not in outside:outside.add(n);queue.append(n)
    while queue:
        n=queue.popleft();x,y=n%160,n//160
        for xx,yy in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
            j=yy*160+xx
            if 0<=xx<160 and 0<=yy<height and j not in outside and j not in mask:
                outside.add(j);queue.append(j)
    return set(range(160*height))-outside


PORTRAIT_OUTLINES={
    'neutral': ((125,2),(136,1),(143,3),(151,6),(157,11),(160,16),
                (160,20),(158,23),(154,24),(157,27),(156,31),(153,33),
                (150,36),(149,40),(152,44),(155,47),(156,49),(160,50),
                (160,64),(81,64),(85,59),(94,54),(106,49),(115,44),
                (117,40),(112,35),(110,31),(111,25),(108,23),(107,17),
                (110,12),(115,8),(120,5)),
    'turned': ((124,2),(140,2),(147,4),(154,7),(158,11),(160,14),
               (160,17),(159,21),(157,25),(157,32),(160,34),
               (158,37),(154,39),(152,41),(149,43),(152,46),(155,49),(160,50),(160,64),
               (81,64),(85,59),(94,54),(106,49),(115,44),(116,40),
               (112,37),(110,32),(110,26),(107,24),(105,20),(106,16),
               (110,11),(116,8),(119,5)),
    'whistle': ((125,2),(135,1),(143,3),(151,6),(157,12),(159,16),
                (160,19),(159,23),(157,26),(154,29),(153,32),(150,34),
                (150,38),(147,41),(150,44),(153,47),(155,49),(160,51),
                (160,64),(81,64),(85,59),(94,54),(106,49),(115,44),
                (117,40),(113,37),(111,33),(111,28),(108,26),(106,21),
                (107,16),(110,12),(115,8),(120,5)),
}


def portrait(image,pose='turned', *, lift=0):
    # The black hair and jacket are opaque inside the traced silhouette.
    # Everything outside comes from the clean arena plate.
    guide=PORTRAIT_OUTLINES[pose]
    bg=background()
    mask=bytearray(inside(x+.5,y+.5,guide) for y in range(64) for x in range(160))
    out=bytearray(image[y*160+x] if mask[y*160+x] else bg[y*200+x]
                  for y in range(64) for x in range(160))
    # Blue inside the head guide belongs to the old school background.
    for y in range(17,40):
        for x in range(105,159):
            pixel=y*160+x
            if mask[pixel] and image[pixel]==2:
                out[pixel]=bg[y*200+x]
                mask[pixel]=0
    # Separate the skin from the blue arena with the portrait's black keyline.
    before=bytes(out)
    for y in range(18,40):
        for x in range(105,159):
            if (inside(x+.5,y+.5,guide) and before[y*160+x]==2 and
                any(before[(y+dy)*160+x+dx]==3 for dx,dy in ((0,1),(0,-1),(1,0),(-1,0)))):
                out[y*160+x]=0
                mask[y*160+x]=1
    # The source is cropped at the right border. Continue the jacket fabric
    # behind its dark seam so the cutout reaches the edge of the picture.
    for y in range(51,64):
        for x in (158,159):
            out[y*160+x]=1
            mask[y*160+x]=1
    if not lift:
        return out

    # Continue the jacket and its seams from the last source row.
    lifted=bytearray()
    for y in range(64):
        source=min(y+lift,63)*160
        lifted.extend(out[source+x] if mask[source+x] else bg[y*200+x] for x in range(160))
    return lifted
