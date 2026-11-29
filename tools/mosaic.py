"""Banked ANTIC E mosaic, tunnels and eye close-ups.

Banana banks hold four raw frames from either of the two 32-phase motifs.
Tunnel banks keep four raw frames and $7C00
copy code. Only the inactive RAM framebuffer is written;
ANTIC never fetches from a banked window.
"""
import math
from pmg_preview import atari_rgb
from functools import lru_cache
import girl_eyes
from engine_effects import COPY_PAGES, cached_display_list
from scene_palette_io import emit as emit_scene_io
from build_sequence import Code
from music_timing import tick_at_bar
from post_trevor_director import LATE_BANANA_START
ENTRY=0x7c00
SHARED_TABLES=0xdfc0
TABLE_LIMIT=0xe180
PUBLISH_START=124
PUBLISH_LIMIT=128
HIGHLIGHT_SHIFT=6  # Hold each hue for 16 PAL frames.
# One gentle brightness swell over 64 PAL frames, sampled every two frames.
# The existing hue cycle remains independent. Atari luminance uses even steps.
RING_LUMA_BOOST = tuple(2*round(3*(0.5-0.5*math.cos(i*math.tau/32)))
                        for i in range(32))
KALEIDO_START=tick_at_bar(32)
TREVOR_START=tick_at_bar(88)-4000

@lru_cache(maxsize=1)
def banana_tile():
    """Hand-traced hanging bunch; distinct tips, black seams and golden ribs."""
    shapes = (
        ((43,12),(48,21),(50,32),(47,43),(40,52),(29,57),(18,57),(11,52),
         (22,51),(32,45),(38,36),(40,25),(39,15)),
        ((38,13),(42,23),(41,34),(36,45),(27,51),(17,52),(9,48),(6,43),
         (17,45),(26,40),(31,32),(33,22),(33,15)),
        ((32,13),(35,22),(32,31),(26,39),(17,43),(9,42),(4,36),(4,32),
         (12,36),(19,33),(24,27),(27,19),(27,14)),
    )
    def contains(x,y,poly):
        hit=False
        for (ax,ay),(bx,by) in zip(poly,poly[1:]+poly[:1]):
            if (ay>y)!=(by>y) and x < (bx-ax)*(y-ay)/(by-ay)+ax:
                hit=not hit
        return hit
    tile=bytearray([2]*4096)
    for shape in shapes:
        mask={(x,y) for y in range(64) for x in range(64)
              if contains(x+.5,y+.5,shape)}
        for x,y in mask:
            edge=any((x+dx,y+dy) not in mask for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)))
            # Broad lower facets survive rotation better than a one-pixel
            # shadow. A broken gold rib follows each fruit's own curvature.
            shade = (x+3, y+2) not in mask
            rib = (x-3, y-2) not in mask and (x-2, y-1) in mask and y > 21
            tile[y*64+x] = 0 if edge else 1 if shade or rib else 3
    # Thick cut stalk and crown visibly join the three separate fruit.
    stalk=((27,15),(32,8),(35,3),(41,4),(40,9),(44,14),(40,19),(33,18))
    for y in range(3,20):
        for x in range(26,45):
            if contains(x+.5,y+.5,stalk):
                tile[y*64+x]=0 if y<6 or x<30 or x>40 else 1
    return bytes(tile)

@lru_cache(maxsize=128)
def pixels(frame,variant=0):
    phase=((frame+(16 if variant and frame<32 else 0))&31)/32*math.tau
    # A full turn over all 32 stored frames. A quarter-turn cannot wrap
    # seamlessly for the asymmetric banana tile.
    angle=phase
    scale=0.78+0.3*math.cos(phase)
    co,si=math.cos(angle)*scale,math.sin(angle)*scale
    if frame<32:
        from banana_variants import peeled_tile
        tile=peeled_tile() if variant else banana_tile()
    out=bytearray()
    for y in range(96):
        for x in range(160):
            xx,yy=x-79.5,(y-47.5)*1.66
            if frame<32:
                u=int(co*xx-si*yy+32)%64
                v=int(si*xx+co*yy+32)%64
                color=tile[v*64+u]
            else:
                radius=math.hypot(xx,yy)
                theta=math.atan2(yy,xx)
                # The eye portrait owns IDs 60–63, so the organic tunnel
                # uses twelve evenly spaced frames in IDs 48–59. Its phase
                # still completes a full revolution at the same cadence.
                tunnel_phase=((frame-48)%12)/12*math.tau if frame>=48 else (frame&15)/16*math.tau
                if frame<48:
                    # First tunnel texture: the existing curling spiral.
                    wave=math.sin(theta*6+math.log(max(3,radius))*4-tunnel_phase)
                    ripple=math.sin(math.log(max(3,radius))*9-2*tunnel_phase+math.sin(theta*3))
                    if radius<5:color=0
                    elif abs(wave)<0.09:color=0
                    # Light grazes the lip of each winding blade. The glint
                    # narrows into the distance and vanishes before the hole.
                    elif radius > 12 and 0.10 < wave < 0.42 + 0.22*ripple:
                        color = 3
                    elif wave > 0.72 and ripple > 0.93 and radius > 18:
                        color = 3
                    # Restore release 058's expanding oval ring at its exact
                    # original phase and coordinates, over the polished blades.
                    # Keep the opaque centre and dark blade seams above intact.
                    elif ripple > 0.92:
                        color = 3
                    else:color=1 if wave>0 else 2
                else:
                    # Warped liquid folds: continuous contours instead of
                    # intersecting radial/ring signs that formed a checkerboard.
                    depth=math.log(max(3,radius))
                    bend=theta+0.28*math.sin(depth*2.7-tunnel_phase)
                    fold=math.sin(5*bend+depth*5.2-tunnel_phase
                                  +1.2*math.sin(3*theta+depth*1.7+tunnel_phase))
                    glow=math.sin(depth*7-2*tunnel_phase
                                  +2*math.sin(bend*3+tunnel_phase))
                    if radius<5:color=0
                    elif abs(fold)<0.075:color=0
                    elif fold>0.76 and glow>0.25:color=3
                    else:color=1 if fold>0 else 2
            out.append(color)
    return bytes(out)


def palette_pairs():
    """Separate hues by at least 60 degrees and keep both pulse states distinct."""
    angles=(0,42,25,8,330,300,270,240,220,195,165,140,110,80,60,45)
    def separated(a,b,luma_a,luma_b):
        return math.dist(atari_rgb(a*16+luma_a),atari_rgb(b*16+luma_b))>=105
    candidates=[]
    for a in range(1,16):
        for b in range(1,16):
            gap=abs(angles[a]-angles[b]);gap=min(gap,360-gap)
            if gap>=60 and all(separated(a,b,l,l+4) for l in (6,10)):
                candidates.append((a,b))
    assert len(candidates)==144
    pairs=[candidates[(i*73)%len(candidates)] for i in range(len(candidates))]
    alternate=[pair for pair in pairs if all(separated(*pair,l+2,l-2) for l in (6,10))]
    return pairs+alternate[-17:]

@lru_cache(maxsize=1)
def shared_tables():
    """One lookup table for each source row and one copy of the palette data."""
    data = bytearray()
    labels = {}
    tables = (
        ('source_hi', (0x40, 0x4f, 0x5e, 0x6d)),
        ('divisor_lo', ((187 << i) & 255 for i in range(8))),
        ('divisor_hi', ((187 << i) >> 8 for i in range(8))),
        ('quotient_bits', (1 << i for i in range(8))),
        ('hue_pairs', ((a << 4) | b for a, b in palette_pairs())),
        ('row_lo', ((row*40) & 255 for row in range(96))),
        ('row_hi', ((row*40) >> 8 for row in range(96))),
    )
    for name, values in tables:
        labels[name] = SHARED_TABLES + len(data)
        data.extend(values)
    assert SHARED_TABLES + len(data) <= TABLE_LIMIT
    return bytes(data), labels

def helper(origin=ENTRY,copy_entry=COPY_PAGES,cache_key=None,banana_only=False,cache_address=0x83fa,raw=False,peeled=False,eye_shot=False):
    c=Code(origin)
    c.labels.update(shared_tables()[1])
    def a(op,address):emit_scene_io(c,op,address)
    # Frame number is computed from the coherent music clock by the main callback.
    a(0xad,0x83ed)
    if cache_key is None:c.emit(0x09,0x80)
    else:a(0x0d,cache_key)
    a(0xcd,cache_address)
    c.branch(0xd0,'changed');c.jump(0x4c,'colors')
    c.label('changed');a(0x8d,cache_address)
    if not banana_only or raw:
        a(0xad,0x83ed);c.emit(0x29,3,0xaa)
        c.jump(0xbd,'eye_source_hi' if eye_shot else 'source_hi');c.emit(0x48)
    a(0xad,0x83e6);c.emit(0x29,4,0x0a,0x0a,0x0a,0x49,0xb0);a(0x8d,0x83fe)
    if not banana_only or raw:c.emit(0x68,0xa2,2 if eye_shot else 3)
    a(0x20,copy_entry)
    # The eye bank uses the same 192 scanlines with three fetches per row.
    # Use a distinct key so cuts cannot reuse a doubled-row list.
    cached_display_list(c, 9 if eye_shot else 1)
    repeat = 3 if eye_shot else 2
    lms = tuple(f'line{line}_{part}' for line in range(repeat) for part in ('lo', 'hi'))
    a(0xad,0x83e6)
    for name in lms:
        c.jump(0x8d,name+'_page')
    for offset, name in enumerate(lms):
        offset = 3 + (offset//2)*3 + offset%2
        c.emit(0xa9,offset);c.jump(0x8d,name+'_offset')
    c.emit(0xa0,0)
    c.label('rows')
    c.jump(0xb9,'row_lo')
    for name in lms[::2]:
        c.label(name);c.emit(0x8d,0,0)
    c.jump(0xb9,'row_hi');c.emit(0x18);a(0x6d,0x83fe)
    for name in lms[1::2]:
        c.label(name);c.emit(0x8d,0,0)
    for name in lms:
        c.emit(0x18);c.jump(0xad,name+'_offset');c.emit(0x69,3*repeat)
        c.jump(0x8d,name+'_offset');c.branch(0x90,name+'_ready')
        c.jump(0xee,name+'_page');c.label(name+'_ready')
    c.emit(0xc8,0xc0,192//repeat);c.branch(0xd0,'rows')
    # Keep the old display list live if the copy finishes after early blanking.
    c.label('swap');a(0xad,0xd40b)
    c.emit(0xc9,PUBLISH_START);c.branch(0x90,'swap')
    c.emit(0xc9,PUBLISH_LIMIT);c.branch(0xb0,'swap')
    c.emit(0xa9,0);a(0x8d,0xd402);a(0xad,0x83e6);a(0x8d,0xd403);c.emit(0x49,4);a(0x8d,0x83e6)
    c.emit(0xa9,255);a(0x8d,0x83f8);a(0x8d,0x83f9)
    c.label('colors')
    if eye_shot:
        c.label('portrait_wait');a(0xad,0xd40b);c.emit(0xc9,PUBLISH_START)
        c.branch(0x90,'portrait_wait')
        for register, ink in enumerate(girl_eyes.PORTRAIT_INKS, 0xd016):
            c.emit(0xa9,ink);a(0x8d,register)
    else:
        emit_rotator_colors(c, banana_only, raw, peeled)
    # Keep the previous ball and its DMA alive until the PMG helper can
    # safely update it. A second wait may cross an entire frame boundary.
    for addr,val in ((0xd01a,0),):
        c.emit(0xa9,val);a(0x8d,addr)
    if raw:c.emit(0xa9,0xff);a(0x8d,0x83fa)
    c.emit(0x60)
    for name in lms:
        c.labels[name+'_offset']=c.labels[name]+1
        c.labels[name+'_page']=c.labels[name]+2
    if eye_shot:
        c.label('eye_source_hi')
        c.emit(*(0x40+i*(girl_eyes.FRAME_BYTES//256) for i in range(girl_eyes.FRAME_COUNT)))
    elif not banana_only:
        c.label('ring_luma_boost');c.emit(*RING_LUMA_BOOST)
    result=c.finish();assert len(result)<=1024,len(result)
    return result

def emit_rotator_colors(c, banana_only, raw, peeled):
    def a(op,address):emit_scene_io(c,op,address)
    def highlight_index():
        a(0xad,0x83e3);c.emit(0x0a,0x0a);a(0x8d,0x83ea)
        a(0xad,0x83e2);c.emit(*([0x4a]*HIGHLIGHT_SHIFT))
        a(0x0d,0x83ea);c.emit(0x29,15,0xaa)
    def before_late(early, late):
        a(0xad,0x83e3);c.emit(0xc9,LATE_BANANA_START>>8)
        c.branch(0x90,early);c.branch(0xd0,late)
        a(0xad,0x83e2);c.emit(0xc9,LATE_BANANA_START&255)
        c.branch(0x90,early)
    # Preserve v051's visual pulse phase; scene dispatch uses the corrected clock.
    a(0xad,0x0dd4);c.emit(0xc9,32912>>8);c.branch(0x90,'intro_base')
    c.emit(0xa2,16);a(0xad,0x0dd3);c.emit(0x38,0xe9,32912&255);a(0x8d,0x83ea)
    a(0xad,0x0dd4);c.emit(0xe9,32912>>8);a(0x8d,0x83eb);c.branch(0xb0,'mod')
    c.emit(0xa9,0);a(0x8d,0x83ea);a(0x8d,0x83eb);c.jump(0x4c,'mod')
    c.label('intro_base');c.emit(0xa2,0);a(0xad,0x0dd3);c.emit(0x38,0xe9,11968&255);a(0x8d,0x83ea)
    a(0xad,0x0dd4);c.emit(0xe9,11968>>8);a(0x8d,0x83eb);c.branch(0xb0,'mod')
    c.emit(0xa9,0);a(0x8d,0x83ea);a(0x8d,0x83eb)
    c.label('mod');c.emit(0xa0,7)
    c.label('divide')
    a(0xad,0x83eb);c.jump(0xd9,'divisor_hi');c.branch(0x90,'divide_next');c.branch(0xd0,'divide_sub')
    a(0xad,0x83ea);c.jump(0xd9,'divisor_lo');c.branch(0x90,'divide_next')
    c.label('divide_sub');c.emit(0x38);a(0xad,0x83ea);c.jump(0xf9,'divisor_lo');a(0x8d,0x83ea)
    a(0xad,0x83eb);c.jump(0xf9,'divisor_hi');a(0x8d,0x83eb)
    c.emit(0x8a,0x18);c.jump(0x79,'quotient_bits');c.emit(0xaa)
    c.label('divide_next');c.emit(0x88);c.branch(0x10,'divide')
    # Change the hue pair on the music cue with steady brightness.
    c.emit(0xa9,6);a(0x8d,0x83ea)
    c.label('color_wait');a(0xad,0xd40b);c.emit(0xc9,124);c.branch(0x90,'color_wait')
    c.label('palette');c.emit(0xe0,161);c.branch(0x90,'palette_index_ok');c.emit(0xa2,160)
    c.label('palette_index_ok');c.emit(0xe0,144);c.branch(0x90,'brightness_ready')
    a(0xad,0x83ea);c.emit(0x18,0x69,2);a(0x8d,0x83ea)
    c.label('brightness_ready');c.jump(0xbd,'hue_pairs');a(0x8d,0x83eb)
    c.emit(0x29,0xf0);a(0x0d,0x83ea);a(0x8d,0xd016)
    # Keep the second ink brighter while the darker first ink keeps the PAL
    # hues strong.
    a(0xad,0x83ea);c.emit(0x18,0x69,4);a(0x8d,0x83ea)
    a(0xad,0x83eb);c.emit(0x29,0x0f,0x0a,0x0a,0x0a,0x0a);a(0x0d,0x83ea);a(0x8d,0xd017)
    # On the late banana passes, cycle only the backdrop (PF1).
    if banana_only and raw:
        before_late('early_banana','late_banana_hue')
        c.label('late_banana_hue')
        highlight_index()
        c.jump(0xbd,'hue_pairs');c.emit(0x29,0xf0,0x09,0x0a);a(0x8d,0xd017)
        c.jump(0x4c,'banana_highlight')
        c.label('early_banana')
        c.emit(0xa9,0xee);a(0x8d,0xd018)
        c.emit(0xa9,0xca if peeled else 0xea);a(0x8d,0xd016)
        c.jump(0x4c,'highlight_done')
    if not banana_only:
        a(0xad,0x83ed);c.emit(0xc9,32);c.branch(0x90,'banana_highlight')
        before_late('early_tunnel','tunnel_hue')
        c.label('tunnel_hue')
        c.emit(0xa9,0x0a);c.branch(0xd0,'tunnel_luma')
        c.label('early_tunnel')
        c.emit(0xa9,0x08)
        c.label('tunnel_luma')
        c.jump(0x8d,'highlight_luma')
        # Only the spiral (IDs 32–47) contains the restored party ring.
        # Add to its original early/late luminance and cap at maximum brightness.
        a(0xad,0x83ed);c.emit(0xc9,48);c.branch(0xb0,'ring_luma_ready')
        a(0xad,0x83e2);c.emit(0x4a,0x4a,0x4a,0x29,31,0xaa)
        c.jump(0xbd,'ring_luma_boost');c.emit(0x18)
        c.jump(0x6d,'highlight_luma');c.emit(0xc9,15)
        c.branch(0x90,'ring_luma_store');c.emit(0xa9,14)
        c.label('ring_luma_store');c.jump(0x8d,'highlight_luma')
        c.label('ring_luma_ready')
        highlight_index()
        c.jump(0xbd,'hue_pairs');c.emit(0x29,0xf0,0x09)
        c.label('highlight_luma');c.emit(0)
        a(0x8d,0xd018)
        c.jump(0x4c,'highlight_done')
    c.label('banana_highlight');c.emit(0xa9,0xee);a(0x8d,0xd018)
    # Bright yellow flesh with a lighter yellow highlight.
    c.emit(0xa9,0xec if not peeled else 0xea);a(0x8d,0xd016)
    c.label('highlight_done')

def banks():
    code=helper()
    for bank in range(16):
        if bank<8:
            from banana_variants import raw_bank as banana_bank
            yield banana_bank(bank)
            continue
        out=bytearray(16384)
        eye_shot = bank*4 == girl_eyes.FIRST_FRAME
        renderer = helper(eye_shot=True) if eye_shot else code
        out[0x3c00:0x3c00+len(renderer)]=renderer
        frame_bytes = girl_eyes.FRAME_BYTES if eye_shot else 3840
        assert 4*frame_bytes <= 0x3c00
        for phase in range(4):
            offset = phase*frame_bytes
            art = girl_eyes.pixels(phase) if eye_shot else pixels(bank*4+phase)
            assert len(art) == 4*frame_bytes
            out[offset:offset+frame_bytes]=bytes(
                sum(art[i+k]<<(6-k*2) for k in range(4)) for i in range(0,len(art),4))
        yield bytes(out)
