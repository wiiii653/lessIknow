"""Four eye close-ups in the story portrait's 160 × 64 format."""
from functools import lru_cache
from build_sequence import Code

START = 43379 - 4000
END = START + 748
BANK_ENTRY = 0x7500
WIDTH, HEIGHT = 160, 64
FRAME_BYTES = WIDTH * HEIGHT // 4
FIRST_FRAME, FRAME_COUNT = 60, 4
BANK_INDEX = 18

@lru_cache(maxsize=8)
def pixels(phase, *, height=HEIGHT):
    """Rasterize the glance and blink contours at the portrait resolution."""
    if height == HEIGHT:
        return portrait(phase)
    out = bytearray(WIDTH * height)
    for row in range(height):
        # Sample the original contours at the centre of each new pixel.
        # Height 96 also reconstructs the art for archival bitmap exports.
        y = (row + 0.5) * 96 / height - 0.5
        for x in range(WIDTH):
            # A dark face framing the eyes, with two arched eyebrows.
            color = 1 if 15 < x < 145 and 17 < y < 78 else 0
            for cx in (47, 113):
                dx=x-cx
                brow=25 + .008 * dx * dx
                if abs(dx)<27 and abs(y-brow)<2.3: color=0
                # Almond-shaped eyelids, tapered at both corners.
                if abs(dx) <= 28:
                    u=abs(dx)/28
                    middle=50 + .035*dx*(1 if cx==47 else -1)
                    lid_height=0.7 if phase == 2 else (1-u*u)*10
                    if abs(y-middle)<=lid_height+2: color=0
                    if lid_height>2 and abs(y-middle)<lid_height-1: color=3
                    pupil_x=cx+(-5,0,0,5)[phase]
                    if lid_height>2 and ((x-pupil_x)/6)**2+((y-middle)/8)**2<1:
                        color=2
                        if ((x-pupil_x)/3)**2+((y-middle)/5)**2<1: color=0
                        if (x-pupil_x+2)**2+(y-middle+3)**2<3: color=3
                # Thick eyelashes at outer corners.
                for lash in range(3):
                    lx=cx + (-1 if cx==47 else 1)*(19+lash*3)
                    ly=44+lash
                    if abs(x-lx)<=1 and ly-4<=y<=ly+2: color=0
            out[row*WIDTH+x]=color
    return bytes(out)

def portrait(phase):
    """Ink the four close-ups on the native grid, sharing the face across cuts."""
    from PIL import Image, ImageDraw

    image = Image.new('L', (WIDTH, HEIGHT))
    pen = ImageDraw.Draw(image)
    pen.rectangle((16, 12, 144, 51), fill=1)

    # Hair enters the existing letterbox from the temples. Broken locks leave
    # the cheeks open and give the crop a direction even on the closed blink.
    pen.polygon([(16,12),(34,12),(26,16),(19,26),(24,22),(19,36),(16,40)], fill=0)
    pen.polygon([(123,12),(144,12),(144,51),(139,51),(141,37),(136,43),
                 (139,29),(131,18),(136,22)], fill=0)
    pen.polygon([(79,27),(78,37),(75,44),(72,47),(74,43)], fill=2)
    pen.line([(82,38),(82,42),(83,44)], fill=3)

    for center in (47, 113):
        inward = 1 if center == 47 else -1

        def contour(points, ink):
            pen.polygon([(center + inward*x, y) for x,y in points], fill=ink)

        # Coordinates run from the temple toward the nose on either eye.
        contour([(-27,23),(-21,18),(-12,15),(-2,15),(12,17),(22,20),
                 (24,23),(17,22),(4,19),(-7,18),(-16,19)], 0)
        contour([(-23,26),(-13,23),(0,22),(12,24),(4,24),(-8,24)], 2)
        contour([(-23,42),(-15,44),(-4,45),(5,44),(-2,46),(-12,46)], 2)

        if phase == 2:
            contour([(-28,31),(-20,34),(-9,36),(3,37),(15,35),(26,33),
                     (17,37),(5,39),(-8,39),(-19,37)], 0)
            contour([(-24,33),(-27,30),(-23,35),(-18,36)], 0)
            continue

        # Asymmetric lid weights keep the lower contour light. The iris is
        # clipped to the almond, so looking sideways never paints over a lid.
        outline = [(-28,31),(-22,30),(-15,27),(-6,25),(3,25),(13,27),
                   (21,30),(28,34),(21,35),(12,39),(2,41),(-8,41),
                   (-18,38),(-24,35)]
        contour(outline, 0)
        white = [(-22,32),(-14,30),(-6,28),(3,28),(13,29),(23,33),
                 (16,36),(6,39),(-5,39),(-15,37)]
        contour(white, 3)
        pupil = center + (-5, 0, 0, 5)[phase]
        for y in range(27, 41):
            for x in range(pupil-8, pupil+9):
                distance = ((x-pupil)/8)**2 + ((y-33)/8)**2
                if distance <= 1 and image.getpixel((x,y)) == 3:
                    image.putpixel((x,y), 0 if distance > .8 or distance < .25 else 2)
        pen.rectangle((pupil-3,29,pupil-2,30), fill=3)
        contour([(-25,32),(-30,27),(-26,32),(-20,34)], 0)
        contour([(-21,30),(-25,25),(-22,30),(-16,30)], 0)
    return image.tobytes()


def frame_at(tick, frame, scene=6):
    if scene == 6 and START <= tick < END:
        return 60 + ((tick >> 5) & 3)
    return frame-4 if 60 <= frame < 64 else frame

def helper():
    c=Code(BANK_ENTRY)
    def a(op,addr): c.emit(op,addr&255,addr>>8)
    a(0xad,0x83e0);c.emit(0xc9,6);c.branch(0xd0,'normal')
    a(0xad,0x83e3);c.emit(0xc9,START>>8);c.branch(0x90,'normal');c.branch(0xd0,'check_end')
    a(0xad,0x83e2);c.emit(0xc9,START&255);c.branch(0x90,'normal')
    c.label('check_end');a(0xad,0x83e3);c.emit(0xc9,END>>8);c.branch(0x90,'eyes');c.branch(0xd0,'normal')
    a(0xad,0x83e2);c.emit(0xc9,END&255);c.branch(0xb0,'normal')
    c.label('eyes');a(0xad,0x83e2);c.emit(0x4a,0x4a,0x4a,0x4a,0x4a,0x29,3,0x09,60);c.jump(0x4c,'save')
    c.label('normal');a(0xad,0x83ed);c.emit(0xc9,60);c.branch(0x90,'done');c.emit(0xc9,64);c.branch(0xb0,'done');c.emit(0x38,0xe9,4)
    c.label('save');a(0x8d,0x83ed)
    c.label('done');c.emit(0x60)
    data=bytes(c.finish());assert BANK_ENTRY+len(data)<=0x7600
    return data
