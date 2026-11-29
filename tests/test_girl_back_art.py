"""Compare the encounter artwork with the actual v330 raster."""
from hashlib import sha256
import unittest
from unittest.mock import patch

from school_story import GIRL_PLACEMENTS, boy_poses, foreground_girl, party_girl, story_frames


class GirlBackArtTests(unittest.TestCase):
    def test_untouched_party_sprite(self):
        self.assertEqual(
            sha256(b''.join(party_girl())).hexdigest(),
            '7048e7bc1244e3a55522169e37c3e10da002d55c52d0d73cfc77d64e6db2663a')

    def test_foreground_uses_one_source_cell_per_scene_cell(self):
        left, top, width, height = GIRL_PLACEMENTS[0]
        girl, mask = foreground_girl()
        self.assertEqual(len(girl), width * height)
        foreground = story_frames()[2]
        turned = boy_poses()[1]
        expected = bytearray(turned)
        for y in range(64 - top):
            for x in range(width):
                at = y * width + x
                if mask[at]:
                    for dy in range(3):
                        expected[((top + y) * 3 + dy) * 160 + left + x] = girl[at]
        self.assertEqual(foreground, expected)

        # Native hair detail includes both unequal pixel pairs and unequal
        # row pairs inside the sprite, where a doubled 48x64 image repeats.
        self.assertTrue(any(mask[i] and mask[i+1] and girl[i] != girl[i+1]
                            for i in range(0, 23 * width, 2)))
        self.assertTrue(any(mask[i] and mask[i+width] and girl[i] != girl[i+width]
                            for y in range(0, 22, 2)
                            for i in range(y * width, (y + 1) * width)))

    def test_three_distant_views_show_the_blue_skirt_and_small_bolt(self):
        from arena_art import background
        import arena_hair
        current = story_frames()[3:]
        with patch('arena_art.background', return_value=background(polished=False)), \
             patch('arena_hair.apply', side_effect=lambda girl,mask,w,h:(girl,mask)):
            reference = story_frames()[3:]
        first, second, doorway = reference
        # Keep the historical full-frame hashes below, and verify every opaque
        # girl pixel independently of the newly polished arena behind her.
        _, mask = party_girl()
        _, hair_mask = arena_hair.overlay(48,64)
        for before, after, (left, top, width, height) in zip(reference, current, GIRL_PLACEMENTS[1:]):
            for y in range(min(height,64-top)):
                sy = (2*y+1)*64//(2*height)
                for x in range(width):
                    sx = (2*x+1)*48//(2*width)
                    if left+x < 104 and mask[sy*48+sx] and not hair_mask[sy*48+sx]:
                        for dy in range(3):
                            n = ((top+y)*3+dy)*160+left+x
                            self.assertEqual(before[n], after[n], (left,x,y,dy))
        # The first two shots also contain the raised whistling boy.
        girl_views = [b''.join(frame[y*160:y*160+81] for y in range(192))
                      for frame in (first, second)]
        self.assertEqual([sha256(frame).hexdigest() for frame in (*girl_views, doorway)], [
            'b3eb1ead217a5bb3b4ae8b823d07c5d801a4fc1e7289e640848a18dd76c8e047',
            'd6fe6cb193f034cf65005f7279be15744f7ab33e69bc3611345725baeb5ca356',
            '7b9432eae267cb9b89614cd553a30c3d6ee77e75043ce8b507439f4344f3e18a',
        ])

    def test_long_hair_keeps_the_body_and_reaches_below_the_collar_at_both_scales(self):
        import arena_hair
        from school_story import load_girl
        for width,height,path in ((96,128,'build/north-girl-close.rgba'),(48,64,'build/north-girl.rgba')):
            girl,mask = load_girl(path,width,height)
            new,new_mask = arena_hair.apply(girl,mask,width,height)
            inks,alpha = arena_hair.overlay(width,height)
            ends = [n//width for n,v in enumerate(alpha) if v]
            self.assertGreaterEqual(max(ends)+1,height*0.27)
            self.assertLess(max(ends)+1,height*0.32)
            for n,keep in enumerate(alpha):
                if keep:
                    self.assertEqual(new[n],inks[n]);self.assertEqual(new_mask[n],1)
                else:
                    self.assertEqual((new[n],new_mask[n]),(girl[n],mask[n]))
