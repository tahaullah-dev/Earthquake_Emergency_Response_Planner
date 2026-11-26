"""Unit tests for the Earthquake Emergency Response Planner."""

import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.earthquake_response_planner import EarthquakeResponsePlanner, build_sample_city_network


class TestEarthquakeResponsePlanner(unittest.TestCase):
    def setUp(self):
        self.planner = build_sample_city_network()

    def test_bfs_shortest_path_avoids_blocked_road(self):
        target, path = self.planner.bfs_nearest_facility("Old_Town_Epicenter")
        self.assertEqual(target, "North_Shelter")
        self.assertEqual(path, ["Old_Town_Epicenter", "Market_Square", "North_Shelter"])

    def test_bfs_isolated_zone_returns_none(self):
        target, path = self.planner.bfs_nearest_facility("Hilltop_Village")
        self.assertIsNone(target)
        self.assertEqual(path, [])

    def test_bfs_evacuation_layers(self):
        layers = self.planner.bfs_evacuation_layers("Old_Town_Epicenter")
        self.assertEqual(layers[0], ["Old_Town_Epicenter"])
        self.assertEqual(layers[1], ["Market_Square"])
        self.assertIn("North_Shelter", layers[2])
        self.assertIn("Rescue_HQ", layers[2])

    def test_dfs_connected_components_detects_isolated_sector(self):
        components = self.planner.dfs_find_connected_components()
        self.assertEqual(len(components), 2)
        isolated = [c for c in components if "Hilltop_Village" in c][0]
        self.assertEqual(isolated, ["Hilltop_Village"])

    def test_unknown_zone_returns_empty(self):
        target, path = self.planner.bfs_nearest_facility("NonExistent_Zone")
        self.assertIsNone(target)
        self.assertEqual(path, [])


if __name__ == "__main__":
    unittest.main()
