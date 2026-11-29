"""Entrance laughter preserves the portrait, active PMG page and ball handoff."""
import unittest
import json
from pathlib import Path
import test_sequence as sequence
from test_tunnel_raster import BeamMemory
from trevor_laugh import STARTS, DURATION, ENTRY, LIMIT, SLOT, SPARK_PHASE, helper
from trevor_awakens import MIDPOINT, FLIGHT_START
from trevor_polished import bang_art, frames
from pmg_preview import player_masks
from dump_bitmap_assets import demo_banks


class TrevorLaughTests(unittest.TestCase):
    def test_laugh_uses_impact_bubble_with_black_lettering(self):
        cpu = sequence.execute(STARTS[4]+32)
        memory = cpu.memory
        base = (memory[0xd407] & 0xfc) << 8
        row = memory[0x83eb]
        _, glyphs = bang_art()
        self.assertEqual(memory[0xd01b], 0x11)
        self.assertEqual(memory[0xd00c], 0xff)
        self.assertEqual(memory[0xd012:0xd015], [0, 0, 0])
        belt = memory[base+0x180+row+9:base+0x180+row+23]
        self.assertTrue(all(value & 0xbd == 0xbd for value in belt))
        self.assertEqual(bytes(memory[base+0x280+row+9:base+0x280+row+23]), glyphs[1])

    def test_lettered_hold_shrinks_into_fanning_missiles(self):
        start = STARTS[4]
        cpu = None
        widths = []
        for age, expected_mode in ((104, 0xff), (124, 0xff), (132, 0x55), (156, 0)):
            cpu = sequence.execute(start + age, cpu)
            memory = cpu.memory
            base = (memory[0xd407] & 0xfc) << 8
            missiles = memory[base+0x180:base+0x200]
            glyphs = memory[base+0x200:base+0x400]
            self.assertEqual(memory[0xd00c], expected_mode)
            self.assertTrue(any(missiles), age)
            self.assertEqual(bool(any(glyphs)), age == 104)
            if age >= SPARK_PHASE*4:
                for plane in range(4):
                    self.assertTrue(any(value & (3 << (2*plane)) for value in missiles))
                widths.append(memory[0xd007] - memory[0xd004])
        self.assertGreater(widths[1], widths[0])
        cpu = sequence.execute(start + DURATION, cpu)
        self.assertEqual(cpu.memory[0xd01d], 0)

    def test_music_interrupts_preserve_banked_laugh_and_portrait(self):
        tick=STARTS[8]+32
        memory=sequence.RuntimeMemory(sequence.XEX.read_bytes());cpu=sequence.MPU(memory=memory)
        memory[0xd301]=memory.values[3];memory[0xd40b]=124
        for address in (0x232d,0x237d):
            cpu.pc=address;cpu.sp=0xfd;memory[0x1fe:0x200]=[0xfe,0x7f]
            for _ in range(10000):
                if cpu.pc==0x7fff:break
                cpu.step()
            else:self.fail('music initialization did not return')
        for i in range(3):memory[0x24a7+i]=tick>>(8*i)&255
        memory[0xd301]=0xff;cpu.pc=json.loads(sequence.METADATA.read_text())['callback']
        cpu.sp=0xfd;memory[0x1fe:0x200]=[0xfe,0x7f]
        next_nmi=cpu.processorCycles+500;count=0
        for _ in range(100000):
            if cpu.pc==0x7fff:break
            if cpu.processorCycles>=next_nmi:
                bank,pc=memory[0xd301],cpu.pc;cpu.nmi()
                for _ in range(10000):
                    cpu.step()
                    if cpu.pc==pc:break
                else:self.fail('music interrupt did not return')
                self.assertEqual(memory[0xd301],bank)
                count+=1;next_nmi=cpu.processorCycles+2000
            cpu.step()
        else:self.fail('laugh callback did not return')
        self.assertGreater(count,3)
        reference=sequence.execute(tick)
        self.assertEqual(sequence.SequenceTests().raster(cpu),sequence.SequenceTests().raster(reference))
        self.assertEqual(memory[0xd000:0xd01e],reference.memory[0xd000:0xd01e])
        self.assertEqual(memory[0xd301],0xff)

    def test_all_bursts_preserve_portrait_and_stay_inside_picture(self):
        self.assertLess(STARTS[-1]+DURATION,FLIGHT_START)
        seen=set()
        portraits=frames()
        for start in STARTS:
            for age in range(0,DURATION,8):
                tick=start+age;cpu=sequence.execute(tick);m=cpu.memory
                art=portraits[tick>=MIDPOINT]
                picture=bytes(art[y//3*160+x] for y in range(192) for x in range(160))
                self.assertEqual(sequence.SequenceTests().raster(cpu),picture)
                self.assertEqual(m[0xd301],0xff)
                visible=player_masks(picture,m,192)
                seen.add(bytes(m[0xd000:0xd004]))
                # The face itself stays clear: entrance and close-up masks.
                box=(75,30,86,39) if tick<MIDPOINT else (69,16,92,29)
                for y in range(box[1]*3,box[3]*3):
                    for x in range(box[0],box[2]):
                        self.assertEqual(visible[y*160+x],picture[y*160+x],(tick,x,y))
                for plane in range(4):
                    x=m[0xd000+plane]
                    if x:self.assertTrue(48<=x<=200)
        self.assertGreater(len(seen),12)

    def test_only_inactive_spans_written_and_publication_is_bounded(self):
        tick=STARTS[8]+32
        for line in (0,248,254,256,280,305):
            memory=BeamMemory(sequence.XEX.read_bytes());cpu=sequence.MPU(memory=memory)
            sequence.execute(tick,cpu)
            active=(memory[0xd407]&0xfc)<<8
            cpu.processorCycles=0;memory.start=line*114;memory.cpu=cpu;memory.events.clear()
            sequence.execute(tick+8,cpu)
            commits=[]
            for cycle,address,value in memory.events:
                if address==0xd407:
                    commits.append(cycle/114%312);active=(value&0xfc)<<8
                if 0x980<=address<0xc00 or 0x8980<=address<0x8c00:
                    self.assertFalse(active+0x180<=address<active+0x400)
            self.assertEqual(len(commits),1)
            self.assertTrue(248<=commits[0]<257,commits)
            self.assertEqual(memory[0xd301],0xff)

    def test_gap_allocation_and_incoming_ball_handoff(self):
        data=helper();self.assertLessEqual(ENTRY+len(data),LIMIT)
        bank=demo_banks(Path(sequence.XEX))[SLOT]
        self.assertEqual(bank[ENTRY-0x4000:ENTRY-0x4000+len(data)],data)
        cpu=sequence.execute(STARTS[-1]+32)
        cpu=sequence.execute(FLIGHT_START-1,cpu)
        self.assertEqual(cpu.memory[0xd01d],0)
        cpu=sequence.execute(FLIGHT_START,cpu)
        reference=sequence.execute(FLIGHT_START)
        self.assertEqual(cpu.memory[0xd000:0xd01e],reference.memory[0xd000:0xd01e])
        self.assertEqual(cpu.memory[0xd301],0xff)
