"""Verify the shaded motifs and the original silhouettes through the camera cycle."""
from hashlib import sha256
import unittest

from mosaic import pixels


class BananaRotationTests(unittest.TestCase):
    def test_rotator_frames(self):
        # Frame-order digests of the decoded 160×96 bank images. The first
        # digest keeps the release-119 geometry with both yellow inks treated
        # as fruit. The second includes the new face and shadow inks.
        references = (
            ('gold',
             'fa74d698c6bb4a2c5576ab735a9c3fe0c6e7f39b7937791d0400e80284e82e28',
             '88bc45d669e4a67a2f784fdd14de38860af271008ddeaa4b8a9738f991f8e339'),
            ('peeled',
             'b21e157644b28ccb29b921ab66b13f93c616f3e32e133fcd03915e489637985a',
             '343c82199e0cabf51c33e996e5a46ea368846e5b8bc8dfdec2e1ffba60a4c0e5'),
        )
        merge_yellows = bytes.maketrans(bytes([3]), bytes([1]))
        for variant, (motif, shape_digest, ink_digest) in enumerate(references):
            with self.subTest(motif=motif):
                cycle = b''.join(pixels(frame, variant) for frame in range(32))
                self.assertEqual(sha256(cycle.translate(merge_yellows)).hexdigest(), shape_digest)
                self.assertEqual(sha256(cycle).hexdigest(), ink_digest)
