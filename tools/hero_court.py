"""Native four-ink court and figure drawings for the 160 by 56 hero shot."""
from PIL import Image, ImageDraw

# Registers BK, PF0, PF1, PF2. PF1 doubles as the impact flash.
PALETTE = (0x00, 0x64, 0x9a, 0x2c)


def court(stage):
    canvas = Image.new('L', (160, 56))
    d = ImageDraw.Draw(canvas)
    # A bank of windows and canted steel ribs frame the open space above the action.
    for x in (-32, 4, 40, 76, 112, 148):
        d.polygon([(x, 0), (x+24, 0), (x+14, 4), (x-9, 4)], fill=1)
        d.line([(x+11, 0), (x+1, 4)], fill=0)
        d.line([(x-7, 0), (x+1, 8), (x+22, 0)], fill=1)
        d.line([(x+4, 7), (x+11, 4)], fill=2)
    # Suspended lamps sit inside the truss; two slits separate each pair.
    for x in (4, 84, 153):
        d.polygon([(x,5),(x+5,3),(x+8,4),(x+3,6)], fill=1)
        d.line((x+2,6,x+4,5), fill=2)
        d.line((x+6,5,x+7,5), fill=3)
    # Rear balcony and aisles. Seats are grouped in bays to leave breathing room.
    for x in range(-5, 167, 14):
        for y, shift in ((25, 0), (28, -2), (32, -4)):
            d.line((x+shift, y, x+shift+7, y), fill=1)
            d.line((x+shift, y-1, x+shift+1, y-1), fill=1)
    # Small backlit groups interrupt the seating rhythm. Stagger head heights
    # and leave the central bay quiet enough for the ball to read at its apex.
    for x, y, lit in ((1,24,1),(5,23,0),(10,25,0),(19,26,1),(23,25,0),
                      (32,24,0),(38,22,1),(42,24,0),(98,25,0),(102,24,0),
                      (109,24,1),(115,23,0),(120,24,0),(135,24,1),
                      (140,22,0),(146,23,1),(153,21,0),(157,22,1)):
        d.line((x,y,x+1,y), fill=1)
        d.line((x,y+1,x,y+2), fill=1)
        d.line((x-2,y+3,x+2,y+3), fill=1)
        if lit:
            d.point((x-1,y), fill=2)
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
        # An open bite in the lower pane makes the missing glass legible
        # after the white flash, once the ball drops clear of the rim.
        d.polygon([(123,14),(129,11),(132,8),(134,9),(140,5),(139,10),
                   (146,6),(146,14),(125,18)], fill=0)
        d.line([(133,8),(134,9),(139,6)], fill=3)
        d.polygon([(136,15),(141,12),(139,17)], fill=2)
        d.line((137,15,140,13), fill=3)
        d.polygon([(145,17),(148,15),(147,20)], fill=2)
        d.polygon([(130,18),(133,17),(131,22)], fill=3)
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
    '     11211    ',
    '  1121100111  ',
    ' 120001100011 ',
    '110011003330  ',
    '100103303330  ',
    '1000033310030 ',
    ' 100313333030 ',
    ' 1031033333330',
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
    d.point((62,36), fill=3)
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
    d.line([(49,14),(53,12),(55,12)], fill=1)
    d.line([(50,23),(54,24),(59,23)], fill=1)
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
    d.point((px-2,py), fill=1)
    profile(d, 57, 5)


def shoe(d, x, y, direction):
    def points(coords):
        return [(x+direction*dx,y+dy) for dx,dy in coords]
    d.polygon(points([(2,0),(7,0),(8,2),(10,3),(14,3),(15,4),(15,5),(13,6),(0,6),(0,4)]),
              fill=2, outline=0)
    d.line(points([(2,1),(6,1)]), fill=3)
    d.line(points([(6,3),(8,3)]), fill=3)
    d.line(points([(1,4),(4,4),(6,3)]), fill=1)
    d.line(points([(2,5),(8,5)]), fill=3)
    d.line(points([(11,4),(13,4)]), fill=3)


def crouch(canvas):
    d = ImageDraw.Draw(canvas)
    def shape(points, ink):
        d.polygon(points, fill=ink, outline=0)

    d.ellipse((42,51,78,54), fill=0)
    # The knees lead the feet. Both soles meet the same court row as the dribble.
    shape([(57,34),(65,33),(73,37),(74,41),(67,47),(65,50),(59,50),
           (62,45),(67,40),(58,39)], 3)
    d.line([(70,40),(66,44),(63,46)], fill=1)
    shape([(51,34),(58,34),(64,38),(67,40),(65,43),(59,46),(52,51),
           (47,51),(50,47),(55,44),(59,41),(50,40)], 3)
    d.polygon([(52,38),(59,38),(64,40),(62,41),(59,40)], fill=1)
    shoe(d, 46, 47, 1)
    shoe(d, 61, 47, 1)
    shape([(50,31),(61,29),(70,31),(71,36),(66,39),(60,37),(55,41),
           (47,42),(45,40),(47,35)], 2)
    d.polygon([(47,36),(55,33),(62,33),(58,35),(51,37),(47,40)], fill=1)
    d.line([(47,41),(52,40),(56,38)], fill=3)
    shape([(62,20),(69,19),(73,22),(70,28),(62,28),(59,25)], 3)
    shape([(58,22),(62,21),(64,25),(68,26),(72,23),(74,25),(72,30),
           (64,35),(57,35),(48,33),(49,30),(53,26)], 2)
    d.polygon([(51,30),(56,26),(54,31),(59,32),(54,33),(50,32)], fill=1)
    d.line([(62,23),(64,26),(68,27),(71,25)], fill=3)
    d.line([(63,29),(67,29),(64,32)], fill=3)
    # Far forearm cups the ball. Near arm crosses below it.
    shape([(72,25),(75,25),(77,28),(76,30),(80,27),(82,26),(83,27),
           (81,30),(76,33),(73,32),(71,29)], 3)
    shape([(59,24),(64,25),(65,28),(64,31),(69,32),(76,32),(81,31),
           (84,32),(84,34),(80,35),(70,35),(61,35),(58,33),(56,28)], 3)
    d.line([(59,29),(61,33),(68,34)], fill=1)
    profile(d, 62, 13)


def airborne(canvas, pose):
    d = ImageDraw.Draw(canvas)
    # Body travels with the approved takeoff, extended reach and follow-through.
    ox, oy = {3: (0,0), 4: (12,1), 5: (29,6)}[pose]

    def points(coords):
        return [(x+ox,y+oy) for x,y in coords]

    def shape(coords, ink):
        d.polygon(points(coords), fill=ink, outline=0)

    def line(coords, ink):
        d.line(points(coords), fill=ink)

    d.ellipse((50+ox,51,85+ox,53), fill=0)
    if pose == 5:
        # Both legs extend below the hoop, with a sliver of floor under the heels.
        shape([(73,28),(81,29),(84,34),(88,39),(89,43),(85,44),(83,40),
               (79,37),(74,35)], 3)
        shape([(65,29),(73,29),(77,34),(77,40),(79,44),(74,45),(71,39),
               (70,35),(65,33)], 3)
        line([(75,34),(74,38),(76,42)], 1)
        shoe(d, 73+ox, 42+oy, 1)
        shoe(d, 85+ox, 42+oy, 1)
    else:
        shape([(72,28),(80,30),(82,36),(78,40),(71,41),(62,39),(58,37),
               (59,34),(66,36),(74,37),(74,34)], 3)
        shape([(65,28),(73,29),(77,35),(77,39),(73,41),(67,41),(58,38),
               (55,37),(57,34),(64,36),(70,37),(66,34)], 3)
        line([(57,36),(64,38),(71,39),(75,38)], 1)
        # Tilt the toes down as the heels tuck toward the shorts.
        shape([(58,32),(61,33),(60,36),(58,38),(55,39),(53,42),(50,42),
               (51,38),(54,35)], 2)
        line([(52,41),(53,38),(56,35)], 3)
        line([(56,35),(59,35)], 3)
    shape([(66,23),(79,23),(82,28),(83,33),(79,35),(74,34),(71,32),
           (69,35),(61,34),(60,31),(63,27)], 2)
    d.polygon(points([(64,27),(74,26),(71,28),(68,30),(63,31)]), fill=1)
    line([(62,33),(68,34),(70,32)], 3)
    line([(76,33),(80,34),(82,32)], 3)
    shape([(72,12),(79,12),(82,16),(77,20),(69,18)], 3)

    # Extended shooting arm. Each fingertip lands at the original ball contact.
    wrist, palm = {3: ((95,9),(99,7)), 4: ((98,4),(103,3)),
                   5: ((88,5),(94,3))}[pose]
    wx, wy = wrist
    px, py = palm
    shape([(77,14),(82,12),(86,11),(wx-2,wy-1),(px-1,py-1),(px+1,py),
           (px,py+2),(wx,wy+2),(88,15),(85,17),(81,19),(78,18)], 3)
    line([(82,17),(85,16),(88,14)], 1)
    shape([(69,14),(73,13),(75,16),(79,17),(81,15),(83,16),(81,21),
           (80,26),(72,28),(62,26),(61,24),(65,18)], 2)
    line([(73,14),(75,17),(79,18),(81,17)], 3)
    d.polygon(points([(63,23),(67,19),(66,24),(72,25),(67,26),(63,25)]), fill=1)
    line([(72,20),(77,20),(74,24)], 3)
    line([(67,25),(73,26),(78,25)], 1)
    # Off arm counterbalances the shooting arm and trails farther in follow-through.
    hx, hy = {3:(50,26), 4:(47,26), 5:(40,32)}[pose]
    mx, my = ((hx+63)//2, (hy+20)//2)
    shape([(66,15),(70,15),(72,17),(70,19),(65,22),(62,23),(mx,my+2),
           (hx+4,hy+1),(hx+1,hy+2),(hx-2,hy+2),(hx-1,hy),(hx+3,hy-2),
           (mx-1,my-1),(59,19),(62,17)], 3)
    line([(62,21),(60,22),(mx,my+1)], 1)
    profile(d, 68+ox-(3 if pose==5 else 0), 4+oy)


def picture(pose, stage=0):
    canvas = court(stage)
    if pose in (0, 1, 6, 7):
        dribble(canvas, pose)
    elif pose == 2:
        crouch(canvas)
    else:
        airborne(canvas, pose)
    return canvas
