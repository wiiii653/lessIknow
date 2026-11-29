"""Per-PAL glass motion, protected artwork and inactive PMG publication."""
import unittest

import test_sequence as sequence
from test_tunnel_raster import BeamMemory
from basketball_hero import SHATTER_START, END, SHARD_FRAMES, glass_paths, glass_colors
from hero_illustration import frame, shattered, PALETTE


class HeroGlassTests(unittest.TestCase):
    def test_twelve_chips_move_on_every_four_tick_step_and_leave_the_hoop_fixed(self):
        cpu = None
        previous = None
        paths = glass_paths()
        for age in range(SHARD_FRAMES):
            cpu = sequence.execute(SHATTER_START+age*4, cpu)
            m = cpu.memory
            base = (m[0xd407] & 0xfc) << 8
            plane = bytes(m[base+0x180:base+0x200])
            self.assertEqual(tuple(m[0xd004:0xd008]), tuple(p[age][0] for p in paths))
            self.assertEqual(m[0xd019], glass_colors()[age])
            self.assertEqual(m[0xd01b], 0x11)
            self.assertEqual(tuple(m[0xd016:0xd019]), PALETTE[1:])
            for i, path in enumerate(paths):
                occupied = [y for y, value in enumerate(plane) if value & (3 << (2*i))]
                starts = [y for y in occupied if y-1 not in occupied]
                # Main chipped wedge has a one-row slit, then two trailing chips.
                self.assertEqual(len(starts), 4, (age, i, occupied))
                self.assertEqual(min(occupied), path[age][1])
                self.assertLess(max(occupied), 105)
            state = (tuple(m[0xd004:0xd008]), m[0xd00c], plane)
            self.assertNotEqual(state, previous, age)
            previous = state
            self.assertEqual(m[0xd301], 0xff)
        self.assertEqual(sequence.execute(END, cpu).memory[0x83e0], 16)

    def test_glass_opens_progressively_and_preserves_the_rim_and_net(self):
        intact = frame(5)
        pictures = [intact]+[shattered(stage) for stage in (1,2,3)]
        remaining = [sum(im.getpixel((x,y)) == 3 for y in range(20)
                         for x in range(112,155)) for im in pictures]
        self.assertEqual(remaining, sorted(remaining, reverse=True))
        self.assertLess(remaining[-1], remaining[0]*.45)
        for im in pictures[1:]:
            self.assertEqual(im.crop((115,8,133,22)).tobytes(),
                             intact.crop((115,8,133,22)).tobytes())

    def test_glass_prepares_only_inactive_pmg_and_publishes_during_blanking(self):
        for age in (0,12,24,36):
            for start_line in (0,124,250,300):
                memory = BeamMemory(sequence.XEX.read_bytes())
                cpu = sequence.MPU(memory=memory)
                sequence.execute(SHATTER_START-4, cpu)
                active = (memory[0xd407]&0xfc)<<8
                cpu.processorCycles = 0
                memory.start = start_line*114
                memory.cpu = cpu
                memory.events.clear()
                sequence.execute(SHATTER_START+age*4, cpu)
                commits = []
                for cycle, address, value in memory.events:
                    if address == 0xd407:
                        commits.append(cycle/114 % 312)
                        active = (value&0xfc)<<8
                    self.assertFalse(active+0x180 <= address < active+0x400)
                self.assertEqual(len(commits), 1)
                self.assertGreaterEqual(commits[0], 248)
                self.assertLess(commits[0], 257)
