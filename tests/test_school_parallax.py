"""Verify all precomposed two-layer frames and their clocked transitions."""
from hashlib import sha256
import unittest
from unittest.mock import patch
import test_sequence as sequence
from school_parallax import CAMERA_OFFSETS, FACE_OFFSETS, PROFILE_POLISH, frames, party_frames

class SchoolParallaxArtTests(unittest.TestCase):
    def test_v330_walk_with_profile_and_sleeve_polish(self):
        original = party_frames()
        self.assertEqual(sha256(b''.join(original)).hexdigest(),
                         'ca87ddba2adaed2cf082f42c4c013b3db221ce48e43803a956a1954b36b02fa4')
        from arena_art import background
        plate = background(polished=False)
        for i, (before, after, offset) in enumerate(zip(original, frames(), FACE_OFFSETS)):
            changed = {n: b for n, (a, b) in enumerate(zip(before, after)) if a != b}
            expected = {y * 160 + x + offset: ink for x, y, ink in PROFILE_POLISH}
            for y in range(31, 36):
                for x in range(38, 44):
                    pixel = y * 160 + x + offset
                    if before[pixel] == 3:
                        expected[pixel] = 1
            # Keep every character row intact, including jacket pixels which
            # happen to match the original glass color.
            camera = CAMERA_OFFSETS[i]
            protected = set()
            for y in range(64):
                occupied = [x for x in range(160) if before[y*160+x] != plate[y*200+x+camera]]
                if occupied:
                    protected.update(range(y*160+min(occupied), y*160+max(occupied)+1))
            from arena_profile import LEFT,TOP,WIDTH,HEIGHT
            from arena_art import PAN_BODY_TOP, pan_body_actor
            protected = {n for n in protected if n//160 < PAN_BODY_TOP}
            protected.update(y*160+x+offset for x,y in pan_body_actor()
                             if 0 <= x+offset < 160)
            face = {y*160+x+offset for y in range(TOP,TOP+HEIGHT) for x in range(LEFT,LEFT+WIDTH)}
            self.assertEqual({n:v for n,v in changed.items() if n in protected and n not in face},
                             {n:v for n,v in expected.items() if n not in face}, i)
            self.assertTrue(set(changed)-protected, i)

    def test_generated_profile_stays_registered_and_preserves_every_pixel_outside_its_patch(self):
        from arena_profile import LEFT,TOP,WIDTH,HEIGHT,patch as face_patch
        actual=frames();inks,mask=face_patch()
        with patch('arena_profile.apply', side_effect=lambda frame,offset,camera:bytes(frame)):
            previous=frames()
        for before,after,offset in zip(previous,actual,FACE_OFFSETS):
            for y in range(64):
                for x in range(160):
                    pos=y*160+x
                    if LEFT+offset<=x<LEFT+offset+WIDTH and TOP<=y<TOP+HEIGHT:
                        n=(y-TOP)*WIDTH+x-LEFT-offset
                        if mask[n]:self.assertEqual(after[pos],inks[n],(offset,x,y))
                    else:self.assertEqual(after[pos],before[pos],(offset,x,y))
            self.assertNotEqual(before,after)

    def test_arena_finish_preserves_lettering_sky_and_interior(self):
        from arena_art import background
        old,new = background(polished=False),background()
        self.assertEqual(len(new),200*64)
        self.assertEqual(old[:12*200],new[:12*200])
        for y in range(22,31):
            self.assertEqual(old[y*200+49:y*200+151],new[y*200+49:y*200+151])
        self.assertEqual(background(True,polished=False),background(True))

    def test_forecourt_has_one_surface_through_every_walk_frame(self):
        from arena_art import background, FORECOURT_TOP, pan_body_actor
        plate = background()
        self.assertEqual(set(plate[200*FORECOURT_TOP:]), {0, 1})
        actor = pan_body_actor()
        originals = party_frames()
        for x, y in actor:
            self.assertEqual(len({frame[y*160+x+offset]
                                  for frame, offset in zip(originals, FACE_OFFSETS)
                                  if 0 <= x+offset < 160}), 1)
        for original, frame, camera, offset in zip(party_frames(), frames(), CAMERA_OFFSETS, FACE_OFFSETS):
            for y in range(FORECOURT_TOP, 64):
                for x in range(160):
                    n = y*160+x
                    expected = original[n] if (x-offset, y) in actor else plate[y*200+x+camera]
                    self.assertEqual(frame[n], expected, (offset, x, y))
        # This old painted stripe was enclosed by the broad arm/body row mask.
        self.assertEqual(party_frames()[2][59*160+24], 3)
        self.assertNotIn((24-FACE_OFFSETS[2], 59), actor)
        self.assertIn(frames()[2][59*160+24], (0, 1))

    def test_canopy_shadow_stays_behind_the_jacket(self):
        from arena_art import background
        plate = background()
        # The old compositor mistook these ten sleeve pixels for the canopy
        # as the girl crossed it near the end of the pan.
        for frame, camera, offset in zip(frames(), CAMERA_OFFSETS, FACE_OFFSETS):
            sleeve = 31*160 + 28 + offset
            self.assertEqual(frame[sleeve:sleeve+10], bytes([1])*10)
            # The same dark canopy remains visible beyond the actor.
            self.assertEqual(frame[31*160+120], plate[31*200+120+camera])


@unittest.skipIf(sequence.MPU is None,'py65 required')
class SchoolParallaxTests(unittest.TestCase):
    def test_each_frame_and_unchanged_timing(self):
        art=frames();self.assertEqual(len(art),18)
        self.assertEqual(len(set(art)),18)
        cpu=None
        for i in range(18):
            tick=3553+32*i
            cpu=sequence.execute(tick,cpu)
            expected=bytes(art[i][y//3*160+x] for y in range(192) for x in range(160))
            self.assertEqual(sequence.SequenceTests().raster(cpu),expected,i)
            self.assertEqual(cpu.memory[0x83e0],14)
        self.assertEqual(sequence.execute(4114,cpu).memory[0x83e0],8)
        self.assertEqual(sequence.execute(4488,cpu).memory[0x83e0],9)

    def test_boy_hair_and_jacket_stay_opaque_in_both_portraits(self):
        from school_story import BOY_LIFT_ROWS, load_rgb
        cpu=None
        for tick,path in ((2992,'build/school-neutral.rgb'),(4114,'build/school-neutral.rgb'),
                          (4488,'build/school.rgb'),(4862,'build/school-front.rgb'),
                          (5236,'build/school-front.rgb'),(5610,'build/school.rgb')):
            source=load_rgb(path);cpu=sequence.execute(tick,cpu)
            pixels=sequence.SequenceTests().raster(cpu)
            lift=0 if path=='build/school.rgb' else BOY_LIFT_ROWS
            for x0,y0,x1,y1 in ((120,8,147,19),(117,56,130,64),(149,55,158,64)):
                for y in range(y0,y1):
                    for x in range(x0,x1):
                        for dy in range(3):
                            self.assertEqual(pixels[((y-lift)*3+dy)*160+x],source[y*160+x],(tick,x,y))
            for y in range(64-lift,64):
                for dy in range(3):
                    offset=(y*3+dy)*160
                    self.assertEqual(pixels[offset+117:offset+158],
                                     source[63*160+117:63*160+158],(tick,y))
            for y in range(55,64):
                self.assertEqual(pixels[(y*3)*160+158:(y*3)*160+160],bytes((1,1)))

    def test_reaction_follows_girl_and_whistle_waits_for_doors(self):
        from school_story import boy_poses
        neutral,turned,whistle=boy_poses()
        self.assertNotEqual(neutral,turned)
        self.assertNotEqual(turned,whistle)
        for tick,expected in ((2992,neutral),(4114,neutral),(4488,turned),
                              (4862,whistle),(5236,whistle),(5610,turned)):
            cpu=sequence.execute(tick)
            pixels=sequence.SequenceTests().raster(cpu)
            for y in range(192):
                self.assertEqual(pixels[y*160+104:(y+1)*160],
                                 expected[y*160+104:(y+1)*160],(tick,y))
            # Leave the notes' space clear while the boy is whistling.
            if expected is whistle:
                for y in range(27,39):
                    self.assertEqual(pixels[y*160+70:y*160+94],
                                     expected[y*160+70:y*160+94],(tick,y))
