"""Every training cut uses a gutter-free frame with the same sampling ratio."""
import unittest

from prepare_practice_art import BOXES, frames
from gym_practice import PRACTICE_CUTS, practice_pixels, practice_shot


class PracticeResolutionTests(unittest.TestCase):
    def test_equal_source_windows_and_full_destination_coverage(self):
        self.assertEqual({(r-l, b-t) for l,t,r,b in BOXES}, {(936,547)})
        for frame in frames():
            self.assertEqual(frame.size, (160,64))
            # No comic panel frame may become a blank destination edge.
            for box in ((0,0,160,1),(0,63,160,64),(0,0,1,64),(159,0,160,64)):
                self.assertIsNotNone(frame.crop(box).getbbox())

    def test_each_shot_expands_all_64_rows_exactly_three_times(self):
        atlas = practice_pixels()
        for index,tick in enumerate(PRACTICE_CUTS):
            raster = practice_shot(tick)
            self.assertEqual(len(raster), 160*192)
            for y in range(64):
                row = atlas[(index*64+y)*160:(index*64+y+1)*160]
                self.assertEqual(raster[y*480:(y+1)*480], row*3)
