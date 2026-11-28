"""Native four-ink court and figure drawings for the 160 by 56 hero shot."""
from PIL import Image, ImageDraw

# Registers BK, PF0, PF1, PF2. PF1 doubles as the impact flash.
PALETTE = (0x00, 0x74, 0x9a, 0x2c)


def court(stage):
    canvas = Image.new('L', (160, 56))
    d = ImageDraw.Draw(canvas)
    # A bank of windows and canted steel ribs frame the open space above the action.
    for x in (-32, 4, 40, 76, 112, 148):
        d.polygon([(x, 0), (x+24, 0), (x+14, 4), (x-9, 4)], fill=1)
        d.line([(x+11, 0), (x+1, 4)], fill=0)
        d.line([(x-7, 0), (x+1, 8), (x+22, 0)], fill=1)
        d.line([(x+4, 7), (x+11, 4)], fill=2)
    # Rear balcony and aisles. Seats are grouped in bays to leave breathing room.
    for x in range(-5, 167, 14):
        for y, shift in ((25, 0), (28, -2), (32, -4)):
            d.line((x+shift, y, x+shift+7, y), fill=1)
            d.line((x+shift, y-1, x+shift+1, y-1), fill=1)
    d.line((0, 35, 159, 35), fill=1)
    d.line((0, 37, 159, 37), fill=1)
    for x in range(1, 160, 16):
        d.line((x, 36, x, 37), fill=1)
    # Courtside shot clock hung from the left truss. Large segments survive PAL scaling.
    d.line((9, 1, 9, 10), fill=1)
    d.line((27, 0, 27, 10), fill=1)
    d.rectangle((5, 10, 31, 22), fill=1)
    d.rectangle((7, 11, 29, 20), fill=0)
    for row, pixels in enumerate(('11110101', '00100101', '11110111', '10000001', '11110001')):
        for col, bit in enumerate(pixels):
            if bit == '1':
                d.point((13+col, 13+row), fill=2)
    d.line((8, 21, 13, 21), fill=2)
    d.line((24, 21, 28, 21), fill=2)
    # Lacquered floor. The lane and ellipse share the vanishing direction.
    d.rectangle((0, 40, 159, 55), fill=1)
    d.line((0, 39, 159, 39), fill=2)
    d.polygon([(111, 41), (159, 41), (159, 52), (84, 52)], fill=0)
    d.line([(159, 41), (111, 41), (84, 52), (159, 52)], fill=2)
    d.arc((69, 42, 110, 52), 89, 267, fill=2)
    d.arc((-83, 40, 53, 65), 274, 353, fill=2)
    for x, y, length in ((2,43,12),(32,42,5),(61,41,8),(68,46,8),(8,50,12),
                         (33,55,21),(3,54,7),(88,54,15),(133,54,20),(119,48,8),(147,44,8)):
        d.line((x, y, x+length, y), fill=0 if y != 48 else 1)
    # Glass backboard, support and the forward-projecting rim. The fracture
    # develops from the rim socket. All debris fits the original 48x24 patch.
    d.polygon([(143, 5), (159, 1), (159, 4), (145, 8)], fill=1)
    d.line((142, 12, 159, 6), fill=1)
    d.polygon([(123,4),(145,0),(145,12),(123,16)], fill=1, outline=2)
    d.line([(125,6),(142,3),(142,10)], fill=0)
    d.line([(129,12),(129,8),(135,7),(135,11)], fill=3)
    if stage:
        d.line([(128,11),(132,9),(134,9),(137,5),(139,5),(141,2)], fill=3)
        d.line([(132,9),(131,6),(129,5)], fill=0)
    if stage >= 2:
        d.polygon([(131,9),(134,8),(138,5),(135,11),(132,13)], fill=0)
        d.line([(134,9),(139,9),(142,7),(145,7)], fill=3)
        d.polygon([(136,14),(140,12),(138,16)], fill=2)
    if stage >= 3:
        d.polygon([(126,12),(131,9),(135,8),(132,15),(126,17)], fill=0)
        d.line([(135,11),(141,10),(140,13)], fill=0)
        d.polygon([(139,17),(143,15),(140,20)], fill=2)
        d.line((132,18,130,21), fill=3)
        d.line((145,13,147,15), fill=2)
    for x in (117, 120, 123, 126):
        d.line([(x, 12),(x+2,16),(x+3,17)], fill=2)
    d.line([(128,12),(124,17),(120,17),(117,12)], fill=2)
    d.line((119,14,126,14), fill=1)
    d.ellipse((115,9,130,12), outline=3)
    d.line((116,12,128,12), fill=3)
    return canvas


# Right-facing profile shared by the dribble and every jump. Isolated ink
# pixels describe his brow and nose; the three dark locks sweep over his ear.
PROFILE = (
    '    11111     ',
    '  112110011   ',
    ' 11000100001  ',
    '100001033330  ',
    '100010333330  ',
    '1000033310030 ',
    ' 000303333030 ',
    ' 0031033333330',
    '  03303333330 ',
    '   1133331030 ',
    '    11333330  ',
    '    1133300   ',
)


def profile(d, x, y):
    for dy, row in enumerate(PROFILE):
        for dx, ink in enumerate(row):
            if ink != ' ':
                d.point((x+dx,y+dy), fill=int(ink))


def dribble(canvas, pose):
    d = ImageDraw.Draw(canvas)
    def shape(points, ink):
        d.polygon(points, fill=ink, outline=0)

    d.ellipse((25,51,75,54), fill=0)
    # Thighs, bent knees and calves before the shorts cover their upper edges.
    shape([(45,27),(55,29),(52,34),(47,39),(41,44),(38,49),(33,49),
           (36,44),(40,38),(40,32)], 3)
    d.polygon([(41,35),(46,34),(44,38),(39,44),(36,46),(40,39)], fill=1)
    shape([(58,28),(65,28),(69,33),(69,37),(66,40),(62,48),(57,49),
           (59,44),(60,39),(62,36),(57,34)], 3)
    d.line([(67,37),(63,40),(61,45)], fill=1)
    # High tops, velcro collars, split soles and the catchlight on the toe.
    shoe(d, 29, 47, 1)
    shoe(d, 55, 47, 1)
    shape([(46,23),(61,23),(67,29),(66,32),(59,35),(55,31),
           (50,33),(41,31),(42,28)], 2)
    d.polygon([(43,28),(53,27),(58,25),(55,29),(52,30),(48,30),(44,29)], fill=1)
    d.line([(44,31),(49,32),(52,31)], fill=3)
    d.line([(58,32),(60,33),(65,31)], fill=3)
    # Neck and singlet. The neckline sits beneath the chin at all four phases.
    shape([(58,11),(65,11),(67,14),(65,19),(59,19),(55,15)], 3)
    shape([(45,12),(54,11),(58,12),(59,15),(63,17),(67,14),(69,16),
           (66,21),(61,26),(55,28),(44,26),(40,23)], 2)
    d.polygon([(43,19),(47,18),(45,23),(52,24),(48,26),(43,25),(41,23)], fill=1)
    d.line([(56,12),(58,16),(62,18),(65,17)], fill=3)
    d.line([(46,25),(54,26),(60,25)], fill=0)
    d.line([(54,19),(59,19),(56,23)], fill=3)
    # Rear arm rests against the bent leg.
    shape([(45,12),(49,13),(50,15),(47,18),(44,21),(43,26),
           (43,32),(42,35),(39,37),(37,36),(38,33),(38,25),(38,21),(41,16)], 3)
    d.polygon([(40,19),(43,16),(46,15),(45,17),(41,21),(40,28)], fill=1)
    d.line((40,33,39,35), fill=1)
    # The four wrist and palm endpoints follow the original held animation.
    elbow, wrist, palm = {0: ((73,28),(82,27),(89,26)), 1: ((74,27),(84,30),(91,33)),
                          6: ((73,29),(82,34),(90,37)), 7: ((73,30),(83,31),(90,28))}[pose]
    ex, ey = elbow
    wx, wy = wrist
    px, py = palm
    shape([(66,17),(69,18),(71,22),(ex+1,ey-1),(wx,wy-1),(px-3,py-1),
           (px,py),(px+1,py+1),(px-2,py+2),(px-5,py+2),(wx,wy+2),
           (ex-2,ey+2),(ex-4,ey),(65,23),(64,20)], 3)
    d.line([(67,20),(69,24),(ex-1,ey)], fill=1)
    d.line([(wx,wy+1),(px-3,py+1)], fill=1)
    profile(d, 57, 5)


def shoe(d, x, y, direction):
    def points(coords):
        return [(x+direction*dx,y+dy) for dx,dy in coords]
    d.polygon(points([(2,0),(7,0),(8,2),(12,3),(15,4),(15,6),(0,6),(0,4)]),
              fill=2, outline=0)
    d.line(points([(2,1),(6,1)]), fill=3)
    d.line(points([(6,3),(8,3)]), fill=3)
    d.line(points([(2,5),(13,5)]), fill=3)
