"""Beat-staggered PMG laughter in the verified gap of loader slot 49."""
from build_sequence import Code
from engine_effects import PMBASE_SHADOW, COPY_PAGES, cached_display_list
from scene_palette_io import emit
from music_timing import tick_at_beat
from trevor_awakens import START, MIDPOINT, FLIGHT_START

SLOT = 49
ENTRY, LIMIT = 0x4f20, 0x5400
# Leave two beats between calls so the entire burst and tail fit.
STARTS = tuple(START + tick_at_beat(beat) for beat in (1,3,9,11,17,19,23,25,27,29))
DURATION = 160
PHASES = DURATION // 4
SPARK_PHASE = 33
SIDE = (0,1,1,0,0,1,1,0,0,1)
assert all(a + DURATION < b for a,b in zip(STARTS, STARTS[1:]))
assert STARTS[-1] + DURATION < FLIGHT_START
H = (0xcc,0xcc,0xcc,0xfc,0xcc,0xcc,0xcc)


def helper():
    from trevor_polished import IMPACT_HUES, bang_art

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

    c.jump(0xae, 'phase'); c.emit(0xe0, SPARK_PHASE)
    c.branch(0x90, 'bubble_frame'); c.jump(0x4c, 'sparks')
    # Use the BUM/BAM aperture masks and stack three black glyphs over them.
    c.label('bubble_frame'); c.jump(0xbd, 'aperture'); c.emit(0xaa)
    a(0xad, 0x83eb); c.emit(0xa8, 0x18, 0x69, 32); a(0x8d, 0x83ef)
    c.label('bubble')
    c.jump(0xbd, 'burst'); pmg(0x99, 0x980)
    c.emit(0xe8, 0xc8); a(0xcc, 0x83ef); c.branch(0xd0, 'bubble')
    c.jump(0xae, 'phase'); c.jump(0xbd, 'aperture'); c.emit(0xc9, 64)
    c.branch(0xf0, 'draw_letters'); c.jump(0x4c, 'publish')
    c.label('draw_letters')
    a(0xad, 0x83eb); c.emit(0x18, 0x69, 9, 0xa8, 0xa2, 0)
    c.label('letters')
    for plane, label in enumerate(('glyph_h','glyph_a','glyph_bang')):
        c.jump(0xbd,label); pmg(0x99,0xa00+plane*128)
    c.emit(0xe8, 0xc8, 0xe0, 14); c.branch(0xd0, 'letters')
    c.jump(0x4c, 'publish')

    # The four missiles detach from opposite corners, spread and thin out.
    c.label('sparks')
    for plane in range(4):
        upper = plane in (0, 2)
        c.emit(0xa9, 10 if upper else 22, 0x18); a(0x6d, 0x83eb)
        c.emit(0x38 if upper else 0x18)
        c.jump(0xfd if upper else 0x7d, 'spark_spread'); c.emit(0xa8)
        for step, bits in enumerate((1,3,1)):
            if step:
                c.emit(0xc8)
            c.emit(0xa9, bits << (2*plane)); pmg(0x19, 0x980); pmg(0x99, 0x980)

    c.label('publish'); c.jump(0x20, 'blank')
    a(0xad, 0x83e9); c.emit(0x09, 8); a(0x8d, PMBASE_SHADOW); a(0x8d, 0xd407)
    c.jump(0xae, 'phase')
    for plane in range(4):
        c.jump(0xbd, f'missile_x{plane}'); c.emit(0x18); a(0x6d, 0x83ec)
        a(0x8d, 0xd004+plane)
        if plane < 3:
            a(0xad, 0x83ec); c.emit(0x18, 0x69, 5+plane*8); a(0x8d, 0xd000+plane)
    c.emit(0xa9, 0)
    for plane in range(4):
        a(0x8d, 0xd008+plane); a(0x8d, 0xd012+plane)
    c.jump(0xbd, 'colors'); a(0x8d, 0xd019)
    c.emit(0xa9, 0xff, 0xe0, SPARK_PHASE); c.branch(0x90, 'size_ready')
    c.emit(0xa9, 0x55, 0xe0, SPARK_PHASE+3); c.branch(0x90, 'size_ready')
    c.emit(0xa9, 0)
    c.label('size_ready'); a(0x8d, 0xd00c)
    for addr, val in ((0xd01b,0x11),(0xd01d,3),(0xd400,0x2e)):
        c.emit(0xa9,val); a(0x8d,addr)
    c.emit(0x60)
    c.label('hide_wait'); c.jump(0x20,'blank')
    for addr,val in ((0xd01d,0),(0xd400,0x22),(0xd01b,1)):
        c.emit(0xa9,val); a(0x8d,addr)
    c.emit(0x60)
    c.label('blank')
    a(0xad,0xd40b); c.emit(0xc9,124); c.branch(0x90,'blank')
    c.emit(0xc9,128); c.branch(0xb0,'blank')
    # Publish the entrance palette in the same window as the overlay.
    for addr, value in ((0xd016,0x48),(0xd017,0x68),(0xd018,0x2a)):
        c.emit(0xa9,value); emit(c,0x8d,addr)
    c.emit(0x60)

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
    # Jump outward, hang in place long enough to read, then drift up.
    travel = (0,2,5,8,11,13,15,16,17,17,16,16,15,15,14,14,14,15,15,16,
              16,17,17,18,18,19,19,20,20,21,21,22,22,22,22,22,22,22,22,22)
    height = (24,23,21,19,17,16,15,15,16,17,18,19,19,19,18,18,17,17,17,17,
              17,17,17,17,17,16,16,15,15,14,13,12,11,11,11,11,11,11,11,11)
    spread = (0,1,2,3,4,6,8)
    aperture = (0,32,32) + (64,)*26 + (32,32,0,0)
    # Match the BUM/BAM missile rainbow, including its two-frame hue step.
    # Keep the laugh's flash and fade envelope as the hue continues cycling.
    luminance = (8,12) + (14,)*27 + (12,10,8,6,14,12,10,8,6,4,2)
    colors = tuple((IMPACT_HUES[(phase//2+2) % len(IMPACT_HUES)] & 0xf0) | light
                   for phase, light in enumerate(luminance))
    assert len(travel) == len(height) == len(colors) == PHASES
    assert len(aperture) == SPARK_PHASE and len(spread) == PHASES-SPARK_PHASE
    c.label('position_x')
    c.emit(*(48+36-step for step in travel), *(48+93+step for step in travel))
    c.label('position_y'); c.emit(*height)
    c.label('aperture'); c.emit(*aperture)
    c.label('colors'); c.emit(*colors)
    c.label('spark_spread'); c.emit(*([0]*SPARK_PHASE),*spread)
    for plane, x in enumerate((3,9,21,27)):
        c.label(f'missile_x{plane}')
        c.emit(*([plane*8]*SPARK_PHASE),*((x+(-d if plane<2 else d))&255 for d in spread))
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
    c.label('stage');a(0x8d,0x83ed);c.emit(0x09,0x70);a(0xcd,0x83fa);c.branch(0xd0,'changed');c.jump(0x4c,'overlay')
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
    # Prepare the inactive PMG before waiting for blanking. The helper
    # commits its palette with the sprites in one publication window.
    c.label('overlay')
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
