import unittest

import numpy as np

from hammer_occlusion import occlude


class HammerOcclusionTest(unittest.TestCase):
    def setUp(self):
        self.cloud = np.column_stack([np.arange(512), np.zeros(512), np.ones(512)]).astype("float32")
        self.agent = np.zeros(24, dtype="float32")

    def test_seeded_occlusion_preserves_shape_and_removes_local_points(self):
        original = self.cloud.copy()
        result, metadata = occlude({"point_cloud": self.cloud, "agent_pos": self.agent}, 64, 7)
        np.testing.assert_array_equal(self.cloud, original)
        self.assertEqual(result["point_cloud"].shape, (512, 3))
        removed = set(metadata["removed_indices"])
        self.assertEqual(len(removed), 64)
        self.assertFalse(removed & set(result["point_cloud"][:, 0]))
        self.assertLessEqual(max(removed) - min(removed), 63)
        np.testing.assert_array_equal(result["agent_pos"], self.agent)
        again, _ = occlude({"point_cloud": self.cloud, "agent_pos": self.agent}, 64, 7)
        np.testing.assert_array_equal(again["point_cloud"], result["point_cloud"])

    def test_rejects_non_hammer_dimensions(self):
        with self.assertRaises(ValueError):
            occlude({"point_cloud": self.cloud[:10], "agent_pos": self.agent}, 5, 7)
