"""Actual callback chooses the eye close-up only in its montage window."""
import unittest
import test_sequence as sequence
from girl_eyes import START, END, HEIGHT, WIDTH, frame_at, pixels
import post_trevor_director as director

class EyeArtworkTests(unittest.TestCase):
    def test_glances_move_together_and_blink_keeps_face_registered(self):
        from girl_eyes_art import frames, eye_layers, EYE_WINDOWS
        art = frames()
        master, layers = eye_layers()
        self.assertEqual(art[1], master)
        self.assertEqual(len(set(art)), 4)
        windows = {y*WIDTH+x for x0,y0,x1,y1 in EYE_WINDOWS
                   for y in range(y0,y1) for x in range(x0,x1)}
        for frame in art:
            self.assertEqual(len(frame), WIDTH*HEIGHT)
            self.assertEqual(set(frame), {0,1,2,3})
            self.assertTrue(all(frame[n] == master[n]
                                for n in range(len(master)) if n not in windows))
        for aperture, iris in layers:
            pupil = {n for n, ink in iris.items() if ink == 0}
            self.assertGreater(len(pupil), 12)
            for phase, offset in ((0,-6),(3,6)):
                self.assertTrue(all(n+offset in aperture and art[phase][n+offset] == 0
                                    for n in pupil))
            # A closed lid must remove all cream sclera and iris catchlights.
            self.assertFalse(any(art[2][n] == 3 for n in aperture))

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
