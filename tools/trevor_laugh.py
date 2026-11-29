"""Beat-staggered PMG laughter in the verified gap of loader slot 49."""
import math
from build_sequence import Code
from engine_effects import PMBASE_SHADOW, COPY_PAGES, cached_display_list
from scene_palette_io import emit
from music_timing import tick_at_beat
from trevor_awakens import START, MIDPOINT, FLIGHT_START

SLOT = 49
ENTRY, LIMIT = 0x4f20, 0x5400
STARTS = tuple(START + tick_at_beat(beat) for beat in range(1, 31, 2))
DURATION = 128
H = (0xc6,0xc6,0xc6,0xfe,0xc6,0xc6,0xc6)
A = (0x72,0x8a,0x8a,0xfa,0x8a,0x88,0x8a)  # A plus exclamation.


def motion(pair, phase):
    near = phase >= 16
    age = (phase & 15) - pair*2
    if age < 0 or age >= 14:
        return 0, 20, 0, 0
    scale = 1 if not near or age < 2 or age >= 12 else 2
    # Overshoot then settle; both words bend upward and away from the face.
    reach = round(12 + 3*age + 5*math.sin(age*math.pi/6))
    x = 80-reach-16*scale if pair == 0 else 80+reach
    x = max(0,min(160-16*scale,x))
    y = round(31 - age*.9 - 4*math.sin(age*math.pi/5))
    return x+48, y, scale-1, 16 if scale == 1 else 32


def helper():
    c = Code(ENTRY)
    def a(op,addr): c.emit(op,addr&255,addr>>8)
    fixups=[]
    def pmg(op,addr):
        name=f'pmg{len(fixups)}';c.label(name);a(op,addr);fixups.append((name,addr>>8))
    c.emit(0xa2,len(STARTS)-1)
    c.label('find');a(0xad,0x83e3);c.jump(0xdd,'start_hi');c.branch(0x90,'previous')
    c.branch(0xd0,'found');a(0xad,0x83e2);c.jump(0xdd,'start_lo');c.branch(0xb0,'found')
    c.label('previous');c.emit(0xca);c.branch(0x10,'find');c.jump(0x4c,'hide_wait')
    c.label('found');c.emit(0x38);a(0xad,0x83e2);c.jump(0xfd,'start_lo');a(0x8d,0x83ec)
    a(0xad,0x83e3);c.jump(0xfd,'start_hi');c.branch(0xf0,'age_low');c.jump(0x4c,'hide_wait')
    c.label('age_low');a(0xad,0x83ec);c.emit(0xc9,DURATION);c.branch(0x90,'visible');c.jump(0x4c,'hide_wait')
    c.label('visible');c.emit(0x4a,0x4a,0x4a);a(0xae,0x83ed);c.branch(0xf0,'phase_ready');c.emit(0x09,16)
    c.label('phase_ready');c.jump(0x8d,'phase')
    a(0xad,PMBASE_SHADOW);c.emit(0x29,0x80,0x49,0x80);a(0x8d,0x83e9)
    # Patch every read/write to the inactive PMG page before clearing it.
    c.jump(0x20,'prepare')
    c.emit(0xa9,0,0xa2,127)
    c.label('clear')
    for base in (0x980,0xa00,0xa80,0xb00,0xb80):pmg(0x9d,base)
    c.emit(0xca);c.branch(0x10,'clear')
    for plane in range(4):
        pair=plane//2
        c.jump(0xae,'phase');c.jump(0xbd,f'y{pair}');a(0x8d,0x83eb)
        a(0xad,0x83ed);c.branch(0xd0,f'near{plane}')
        a(0xad,0x83eb);c.emit(0x18,0x69,18);a(0x8d,0x83eb)
        c.label(f'near{plane}');a(0xac,0x83eb);c.jump(0xbd,f'g{pair}');c.emit(0xaa)
        c.emit(0xa9,16);a(0x8d,0x83ef)
        c.label(f'letters{plane}');c.jump(0xbd,'glyph_a' if plane&1 else 'glyph_h');pmg(0x99,0xa00+plane*128)
        c.emit(0xe8,0xc8);a(0xce,0x83ef);c.branch(0xd0,f'letters{plane}')
        # Two short streaks above each letter, with the player's own hue.
        c.jump(0xae,'phase');c.jump(0xbd,f'g{pair}');c.branch(0xf0,f'no_ray{plane}')
        a(0xac,0x83eb);c.emit(0x88,0x88,0x88,0xa9,3<<(plane*2));pmg(0x19,0x980);pmg(0x99,0x980)
        c.emit(0x88,0xa9,1<<(plane*2));pmg(0x19,0x980);pmg(0x99,0x980)
        c.label(f'no_ray{plane}')
    c.label('publish');a(0xad,0xd40b);c.emit(0xc9,124);c.branch(0x90,'publish');c.emit(0xc9,128);c.branch(0xb0,'publish')
    a(0xad,0x83e9);c.emit(0x09,8);a(0x8d,PMBASE_SHADOW);a(0x8d,0xd407)
    c.jump(0xae,'phase')
    for plane in range(4):
        pair=plane//2
        c.jump(0xbd,f'x{plane}');a(0x8d,0xd000+plane)
        c.emit(0x18,0x69,3);a(0x8d,0xd004+plane)
        c.jump(0xbd,f's{pair}');a(0x8d,0xd008+plane)
        c.jump(0xbd,'colors');a(0x8d,0xd012+plane)
    for addr,val in ((0xd00c,0),(0xd01b,1),(0xd01d,3),(0xd400,0x2e)):
        c.emit(0xa9,val);a(0x8d,addr)
    c.emit(0x60)
    c.label('hide_wait');a(0xad,0xd40b);c.emit(0xc9,124);c.branch(0x90,'hide_wait');c.emit(0xc9,128);c.branch(0xb0,'hide_wait')
    c.label('hide')
    # Entry comes from the entrance's bounded color window. No bitmap changes.
    for addr,val in ((0xd01d,0),(0xd400,0x22),(0xd01b,1)):
        c.emit(0xa9,val);a(0x8d,addr)
    c.emit(0x60)
    c.label('prepare')
    for high in (9,10,11):
        c.emit(0xa9,high);a(0x0d,0x83e9)
        for label,hi in fixups:
            if hi==high:c.jump(0x8d,label+'_hi')
    c.emit(0x60)
    for label,_ in fixups:c.labels[label+'_hi']=c.labels[label]+2
    c.label('phase');c.emit(0)
    c.label('start_lo');c.emit(*(t&255 for t in STARTS))
    c.label('start_hi');c.emit(*(t>>8 for t in STARTS))
    for pair in range(2):
        points=[motion(pair,p) for p in range(32)]
        for name,axis in (('y',1),('s',2),('g',3)):
            c.label(f'{name}{pair}');c.emit(*(p[axis] for p in points))
        for letter in range(2):
            c.label(f'x{pair*2+letter}');c.emit(*(p[0]+letter*8*(p[2]+1) if p[0] else 0 for p in points))
    c.label('colors');c.emit(*((0x0e,0x0e,0x1e,0x1e,0x2e,0x2c,0x3c,0x4c,0x4c,0x5a,0x5a,0x68,0x66,0x64,0x62,0)*2))
    for name,glyph in (('glyph_h',H),('glyph_a',A)):
        c.label(name);c.emit(*bytes(16))
        for scale in (1,2):c.emit(*(bytes(v for v in glyph for _ in range(scale))+bytes(16-7*scale)))
    result=bytes(c.finish());assert ENTRY+len(result)<=LIMIT,len(result)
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
