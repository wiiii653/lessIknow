"""Actual callback chooses the eye close-up only in its montage window."""
import unittest
import test_sequence as sequence
from girl_eyes import START, END, HEIGHT, WIDTH, frame_at, pixels
import post_trevor_director as director

@unittest.skipIf(sequence.MPU is None, 'py65 required')
class GirlEyesTests(unittest.TestCase):
    def test_scene_boundaries_animation_and_bank_restoration(self):
        cpu = None
        seen = set()
        for tick in (START-1, START, START+32, START+64, START+96, END-1, END):
            cpu=sequence.execute(tick,cpu)
            m=cpu.memory
            expected=frame_at(tick,director.frame_at(tick))
            self.assertEqual(m[0x83ed],expected,tick)
            self.assertEqual(m[0xd301],0xff)
            if START<=tick<END:
                seen.add(expected)
                self.assertEqual(m[0xd016:0xd019], [0x2c, 0x36, 0x1e], tick)
                art=pixels(expected-60)
                self.assertEqual(len(art), WIDTH*HEIGHT)
                # The portrait bleeds into all four sides of the live raster.
                # Dark lids are fine; a black inset frame is not.
                for edge in (art[:WIDTH], art[-WIDTH:], art[::WIDTH], art[WIDTH-1::WIDTH]):
                    self.assertGreater(sum(bool(ink) for ink in edge), len(edge)//2)
                wanted=bytes(art[y//3*WIDTH+x] for y in range(192) for x in range(WIDTH))
                self.assertEqual(sequence.SequenceTests().raster(cpu),wanted,tick)
                display = m[0xd402] | m[0xd403] << 8
                addresses = [m[display+3+3*y] | m[display+4+3*y] << 8 for y in range(192)]
                stride = WIDTH//4
                self.assertEqual(addresses, [addresses[0]+(line//3)*stride for line in range(192)])
            else:
                self.assertLess(expected,60)
        self.assertEqual(seen,{60,61,62,63})
