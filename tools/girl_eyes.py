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
    """Use one registered face for the glance and blink keyframes."""
    from girl_eyes_art import frames
    return frames()[phase]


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
