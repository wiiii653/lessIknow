"""Four eye close-ups in the story portrait's 160 × 64 format."""
from functools import lru_cache
from build_sequence import Code

START = 43379 - 4000
END = START + 748
BANK_ENTRY = 0x7500
WIDTH, HEIGHT = 160, 64
FRAME_BYTES = WIDTH * HEIGHT // 4
FIRST_FRAME, FRAME_COUNT = 60, 4
# Warm skin shared with the arena and ribbon portraits, auburn shadow, pale gold.
PORTRAIT_INKS = (0x2c, 0x36, 0x1e)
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

    image = Image.new('L', (WIDTH, HEIGHT), 1)
    draw = ImageDraw.Draw(image)

    def screen(x, y):
        # Reproject the former inset to the entire picture before inking.
        return round((x-16)*(WIDTH-1)/128), round((y-12)*(HEIGHT-1)/39)

    class Contours:
        def polygon(self, points, fill):
            draw.polygon([screen(x, y) for x, y in points], fill=fill)

        def line(self, points, fill):
            draw.line([screen(x, y) for x, y in points], fill=fill)

        def point(self, point, fill):
            draw.point(screen(*point), fill=fill)

    pen = Contours()

    # Broad native-pixel planes model the temples without changing the crop.
    # Keep the bridge clear for the existing moving PMG ornament.
    pen.polygon([(16,24),(21,30),(24,39),(30,44),(23,43),(19,39),(16,36)], fill=2)
    pen.polygon([(144,25),(139,32),(138,38),(131,44),(139,42),(144,37)], fill=2)
    pen.line([(28,41),(33,43),(38,43)], fill=2)
    pen.line([(122,43),(127,42),(130,40)], fill=2)
    pen.line([(35,41),(40,42),(45,42)], fill=3)
    pen.line([(115,42),(120,41),(123,40)], fill=3)

    # Trace the swept forelock and tapered upper lid from the lead dancer
    # (act2_ribbon_dancer_v136, top-left pose). Keep the framing and eye centres
    # fixed as the irises travel and the lids close.
    pen.polygon([(16,12),(34,12),(27,16),(21,25),(23,23),(19,34),(16,39)], fill=3)
    pen.line([(33,12),(26,16),(21,24),(19,30)], fill=2)
    pen.polygon([(125,12),(144,12),(144,42),(141,34),(135,24),(137,32),
                 (132,23),(133,20)], fill=3)
    pen.line([(127,12),(134,17),(139,25)], fill=2)
    pen.line([(29,13),(24,18),(21,24)], fill=1)
    pen.line([(133,13),(138,19),(141,26)], fill=1)
    pen.line([(78,36),(77,41),(74,45)], fill=2)
    pen.line([(81,38),(81,42),(80,44)], fill=3)

    for center in (47, 113):
        inward = 1 if center == 47 else -1
        # One brow rises a little on the three-quarter reference.
        brow_lift = int(center == 113)

        def contour(points, ink):
            pen.polygon([(center + inward*x, y) for x, y in points], fill=ink)

        contour([(x, y-brow_lift) for x, y in
                 [(-23,23),(-16,19),(-8,17),(0,17),(12,19),(19,21),
                  (15,22),(2,20),(-7,19),(-15,20)]], 2)
        contour([(-20,25),(-10,23),(-2,23),(-9,24)], 2)

        if phase == 2:
            contour([(-18,29),(-9,31),(2,32),(14,31),(19,30),
                     (13,33),(2,34),(-9,33)], 2)
            contour([(-24,30),(-17,33),(-7,35),(2,35),(14,34),(22,32),
                     (15,35),(4,37),(-7,37),(-17,35)], 0)
            contour([(-21,34),(-25,33),(-23,36),(-19,36)], 0)
            continue

        # The dark line sits mainly above the iris. The lighter lower lid
        # meets the cheek, as it does in the arena profile.
        contour([(-25,30),(-19,30),(-11,27),(-2,26),(8,27),(16,29),
                 (23,33),(16,35),(6,38),(-4,39),(-14,37),(-20,34)], 2)
        contour([(-20,32),(-11,29),(-2,28),(8,29),(20,33),
                 (12,35),(4,37),(-5,37),(-13,36)], 3)
        pupil = center + (-5, 0, 0, 5)[phase]
        left, top = screen(pupil-8, 25)
        right, bottom = screen(pupil+8, 39)
        for py in range(top, bottom+1):
            y = 12 + py*39/(HEIGHT-1)
            for px in range(left, right+1):
                x = 16 + px*128/(WIDTH-1)
                distance = ((x-pupil)/7)**2 + ((y-32)/7)**2
                if distance <= 1 and image.getpixel((px, py)) == 3:
                    # A smaller pupil leaves an auburn iris visible; the
                    # lower iris catches reflected warm light from the cheek.
                    ink = 0 if distance < .30 else 2
                    if .40 < distance < .84 and y >= 35:
                        ink = 1
                    image.putpixel((px, py), ink)
        contour([(-26,29),(-20,30),(-11,27),(-2,26),(8,27),(16,29),
                 (22,32),(13,30),(5,29),(-3,28),(-12,29),(-20,33)], 0)
        pen.line([(pupil-2,31),(pupil-1,31)], fill=3)
        pen.point((pupil+2,35), fill=1)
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
