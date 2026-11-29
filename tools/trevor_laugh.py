"""Beat-staggered PMG laughter in the verified gap of loader slot 49."""
from build_sequence import Code
from engine_effects import PMBASE_SHADOW, COPY_PAGES, cached_display_list
from scene_palette_io import emit
from music_timing import tick_at_beat
from trevor_awakens import START, MIDPOINT, FLIGHT_START

SLOT = 49
ENTRY, LIMIT = 0x4f20, 0x5400
# Paired calls with space between phrases, ending in a final triplet.
STARTS = tuple(START + tick_at_beat(beat) for beat in (1,2,9,10,17,18,23,24,28,29,30))
DURATION = 80
PHASES = DURATION // 4
SIDE = (0,1,1,0,0,1,1,0,0,1,0)
H = (0xcc,0xcc,0xcc,0xfc,0xcc,0xcc,0xcc)


def helper():
    from trevor_polished import bang_art

    impact_burst, glyphs = bang_art()
    # The impact's flash and growth frames lead into a lettered burst with
    # six solid center columns. The outer columns open into short points.
    shoulders = (0x20,0x24,0x24,0x3c,0x3c,0xbd,0xbd,0xff)
    belt = tuple(0xff if row in (1,2,7,8,13,14) else 0xbd for row in range(16))
    burst = impact_burst[:64] + bytes(shoulders + belt + shoulders[::-1])
    c = Code(ENTRY)
    def a(op, addr):
        c.emit(op, addr & 255, addr >> 8)

    fixups = []
    def pmg(op, addr):
        label = f'pmg{len(fixups)}'
        c.label(label)
        a(op, addr)
        fixups.append((label, addr >> 8))

    c.emit(0xa2, len(STARTS)-1)
    c.label('find')
    a(0xad, 0x83e3); c.jump(0xdd, 'start_hi'); c.branch(0x90, 'previous')
    c.branch(0xd0, 'found')
    a(0xad, 0x83e2); c.jump(0xdd, 'start_lo'); c.branch(0xb0, 'found')
    c.label('previous')
    c.emit(0xca); c.branch(0x10, 'find'); c.jump(0x4c, 'hide_wait')
    c.label('found')
    c.emit(0x38); a(0xad, 0x83e2); c.jump(0xfd, 'start_lo'); a(0x8d, 0x83ec)
    a(0xad, 0x83e3); c.jump(0xfd, 'start_hi')
    c.branch(0xf0, 'age_low'); c.jump(0x4c, 'hide_wait')
    c.label('age_low')
    a(0xad, 0x83ec); c.emit(0xc9, DURATION)
    c.branch(0x90, 'visible'); c.jump(0x4c, 'hide_wait')
    c.label('visible')
    c.emit(0x4a, 0x4a); c.jump(0x8d, 'phase')
    c.emit(0x18); c.jump(0x7d, 'side_offset'); c.emit(0xaa)
    c.jump(0xbd, 'position_x'); a(0x8d, 0x83ec)
    c.jump(0xae, 'phase'); c.jump(0xbd, 'position_y')
    a(0xae, 0x83ed); c.branch(0xd0, 'position_ready')
    c.emit(0x18, 0x69, 15)
    c.label('position_ready'); a(0x8d, 0x83eb)

    a(0xad, PMBASE_SHADOW); c.emit(0x29, 0x80, 0x49, 0x80); a(0x8d, 0x83e9)
    c.jump(0x20, 'prepare')
    c.emit(0xa9, 0, 0xa2, 127)
    c.label('clear')
    for base in (0x980, 0xa00, 0xa80, 0xb00, 0xb80):
        pmg(0x9d, base)
    c.emit(0xca); c.branch(0x10, 'clear')

    # Use the BUM/BAM aperture masks and stack three black glyphs over them.
    c.jump(0xae, 'phase'); c.jump(0xbd, 'aperture'); c.emit(0xaa)
    a(0xad, 0x83eb); c.emit(0xa8, 0x18, 0x69, 32); a(0x8d, 0x83ef)
    c.label('bubble')
    c.jump(0xbd, 'burst'); pmg(0x99, 0x980)
    c.emit(0xe8, 0xc8); a(0xcc, 0x83ef); c.branch(0xd0, 'bubble')
    c.jump(0xae, 'phase'); c.jump(0xbd, 'aperture'); c.emit(0xc9, 64)
    c.branch(0xd0, 'publish')
    a(0xad, 0x83eb); c.emit(0x18, 0x69, 9, 0xa8, 0xa2, 0)
    c.label('letters')
    for plane, label in enumerate(('glyph_h','glyph_a','glyph_bang')):
        c.jump(0xbd,label); pmg(0x99,0xa00+plane*128)
    c.emit(0xe8, 0xc8, 0xe0, 14); c.branch(0xd0, 'letters')

    c.label('publish'); c.jump(0x20, 'blank')
    a(0xad, 0x83e9); c.emit(0x09, 8); a(0x8d, PMBASE_SHADOW); a(0x8d, 0xd407)
    a(0xad, 0x83ec)
    for plane in range(4):
        a(0x8d, 0xd004+plane)
        if plane < 3:
            c.emit(0x18, 0x69, 5); a(0x8d, 0xd000+plane)
            c.emit(0x18, 0x69, 3)
    c.emit(0xa9, 0)
    for plane in range(4):
        a(0x8d, 0xd008+plane); a(0x8d, 0xd012+plane)
    c.jump(0xae, 'phase'); c.jump(0xbd, 'colors'); a(0x8d, 0xd019)
    for addr, val in ((0xd00c,0xff),(0xd01b,0x11),(0xd01d,3),(0xd400,0x2e)):
        c.emit(0xa9,val); a(0x8d,addr)
    c.emit(0x60)
    c.label('hide_wait'); c.jump(0x20,'blank')
    for addr,val in ((0xd01d,0),(0xd400,0x22),(0xd01b,1)):
        c.emit(0xa9,val); a(0x8d,addr)
    c.emit(0x60)
    c.label('blank')
    a(0xad,0xd40b); c.emit(0xc9,124); c.branch(0x90,'blank')
    c.emit(0xc9,128); c.branch(0xb0,'blank'); c.emit(0x60)

    c.label('prepare')
    for high in (9,10,11):
        c.emit(0xa9,high); a(0x0d,0x83e9)
        for label, destination in fixups:
            if destination == high:
                c.jump(0x8d,label+'_hi')
    c.emit(0x60)
    for label,_ in fixups:
        c.labels[label+'_hi'] = c.labels[label]+2
    c.label('phase'); c.emit(0)
    c.label('start_lo'); c.emit(*(t&255 for t in STARTS))
    c.label('start_hi'); c.emit(*(t>>8 for t in STARTS))
    c.label('side_offset'); c.emit(*(side*PHASES for side in SIDE))
    # An outward hop overshoots, settles, and rises again as the burst vanishes.
    travel = (0,2,5,9,13,16,18,19,19,18,17,16,16,17,18,20,22,24,26,28)
    c.label('position_x')
    c.emit(*(48+36-step for step in travel), *(48+93+step for step in travel))
    c.label('position_y'); c.emit(24,23,21,19,17,16,15,15,16,17,18,19,19,18,17,16,15,13,11,10)
    c.label('aperture'); c.emit(0,32,*([64]*14),32,32,0,0)
    c.label('colors')
    c.emit(0x28,0x1c,0x0e,0x0e,0x1e,0x1e,0x1e,0x2e,0x2e,0x2e,
           0x3e,0x3e,0x4e,0x4c,0x4a,0x4a,0x58,0x56,0x54,0x52)
    c.label('burst'); c.emit(*burst)
    c.label('glyph_h'); c.emit(*(b for row in H for b in (row,row)))
    c.label('glyph_a'); c.emit(*glyphs[1])
    c.label('glyph_bang'); c.emit(*glyphs[4])
    result = bytes(c.finish())
    assert ENTRY + len(result) <= LIMIT, len(result)
    return result


def entrance_helper(bank_wrapper):
    """Entrance-only bitmap controller; impact code stays in action banks."""
    from school_portrait_bank import bank_value
    c=Code(0x6000)
    def a(op,addr):emit(c,op,addr)
    c.emit(0xa9,16);a(0x8d,0x83e0)
    a(0xad,0x83e3);c.emit(0xc9,MIDPOINT>>8);c.branch(0x90,'far');c.branch(0xd0,'near')
    a(0xad,0x83e2);c.emit(0xc9,MIDPOINT&255);c.branch(0x90,'far')
    c.label('near');c.emit(0xa9,1);c.jump(0x4c,'stage')
    c.label('far');c.emit(0xa9,0)
    c.label('stage');a(0x8d,0x83ed);c.emit(0x09,0x70);a(0xcd,0x83fa);c.branch(0xd0,'changed');c.jump(0x4c,'colors')
    c.label('changed');a(0x8d,0x83fa);a(0xad,0x83ed);a(0x8d,0x83fb);c.emit(0xaa)
    c.jump(0xbd,'source_hi');c.emit(0x48)
    a(0xad,0x83e6);c.emit(0x29,4,0x0a,0x0a,0x0a,0x49,0xb0);a(0x8d,0x83fe)
    c.emit(0x68,0xa2,2);a(0x20,COPY_PAGES);cached_display_list(c,2)
    a(0xad,0x83e6);c.jump(0x8d,'dl1_hi');c.jump(0x8d,'dl2_hi')
    c.emit(0xa9,3);c.jump(0x8d,'dl1_lo');c.emit(0xa9,4);c.jump(0x8d,'dl2_lo');c.emit(0xa0,0)
    c.label('rows');c.jump(0xb9,'row_lo');c.label('dl1');c.emit(0x8d,0,0)
    c.jump(0xb9,'row_hi');c.emit(0x18);a(0x6d,0x83fe);c.label('dl2');c.emit(0x8d,0,0)
    for label in ('dl1','dl2'):
        c.emit(0x18);c.jump(0xad,label+'_lo');c.emit(0x69,3);c.jump(0x8d,label+'_lo');c.branch(0x90,label+'ok');c.jump(0xee,label+'_hi');c.label(label+'ok')
    c.emit(0xc8,0xc0,192);c.branch(0xd0,'rows')
    c.label('swap');a(0xad,0xd40b);c.emit(0xc9,124);c.branch(0x90,'swap')
    c.emit(0xa9,0);a(0x8d,0xd402);a(0xad,0x83e6);a(0x8d,0xd403);c.emit(0x49,4);a(0x8d,0x83e6)
    c.emit(0xa9,255);a(0x8d,0x83f8);a(0x8d,0x83f9)
    c.label('colors');a(0xad,0xd40b);c.emit(0xc9,124);c.branch(0x90,'colors');c.emit(0xc9,128);c.branch(0xb0,'colors')
    for addr,value in ((0xd016,0x48),(0xd017,0x68),(0xd018,0x2a)):
        c.emit(0xa9,value);a(0x8d,addr)
    selector=bank_value(SLOT-14)
    for addr,value in ((bank_wrapper+5,selector&255),(bank_wrapper+6,selector>>8),(bank_wrapper+11,ENTRY&255),(bank_wrapper+12,ENTRY>>8)):
        c.emit(0xa9,value);a(0x8d,addr)
    a(0x20,bank_wrapper)
    for addr,value in ((bank_wrapper+5,0xb3),(bank_wrapper+6,0x24),(bank_wrapper+11,0),(bank_wrapper+12,0x60)):
        c.emit(0xa9,value);a(0x8d,addr)
    c.emit(0x60)
    for label in ('dl1','dl2'):
        c.labels[label+'_lo']=c.labels[label]+1;c.labels[label+'_hi']=c.labels[label]+2
    c.label('source_hi');c.emit(0x40,0x4a)
    c.label('row_lo');c.emit(*((y//3*40)&255 for y in range(192)))
    c.label('row_hi');c.emit(*((y//3*40)>>8 for y in range(192)))
    result=bytes(c.finish());assert 0x6000+len(result)<=0x66a0
    return result


def install(bank):
    out=bytearray(bank);data=helper();offset=ENTRY-0x4000
    assert not any(out[offset:offset+len(data)])
    out[offset:offset+len(data)]=data
    return bytes(out)
