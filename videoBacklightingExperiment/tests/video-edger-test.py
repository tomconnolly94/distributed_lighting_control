#!/usr/bin/env python3

import unittest
import numpy

from videoEdger import extractColoursFromFrame


class TestVideoEdger(unittest.TestCase):
    """Unit tests for my_module.py"""

    @classmethod
    def setUpClass(cls):
        """Run once before all tests."""
        print("Setting up test class...")

    @classmethod
    def tearDownClass(cls):
        """Run once after all tests."""
        print("Tearing down test class...")

    def setUp(self):
        """Run before each test."""
        print("Setting up before a test...")
        # Example: self.obj = MyClass()

    def tearDown(self):
        """Run after each test."""
        print("Cleaning up after a test...")

    def test_extractColoursFromFrame(self):

        frame = numpy.array(
            [
                [
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                ],
                [
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                ],
                [
                    [11, 11, 11],
                    [10, 10, 10],
                    [10, 10, 10],
                    [10, 10, 10],
                    [10, 10, 10],
                    [10, 10, 10],
                    [10, 10, 10],
                    [10, 10, 10],
                    [10, 10, 10],
                    [10, 10, 10],
                ],
                [
                    [20, 20, 20],
                    [20, 20, 20],
                    [20, 20, 20],
                    [20, 20, 20],
                    [20, 20, 20],
                    [20, 20, 20],
                    [20, 20, 20],
                    [20, 20, 20],
                    [20, 20, 20],
                    [21, 21, 21],
                ],
                [
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                ],
                [
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                ],
            ]
        )

        edgeColours = extractColoursFromFrame(frame)

        topEdge = edgeColours[0]
        rightEdge = edgeColours[1]
        bottomEdge = edgeColours[2]
        leftEdge = edgeColours[3]

        # top edge is left to right
        self.assertEqual(
            [
                [11, 11, 11],
                [10, 10, 10],
                [10, 10, 10],
                [10, 10, 10],
                [10, 10, 10],
                [10, 10, 10],
                [10, 10, 10],
                [10, 10, 10],
                [10, 10, 10],
                [10, 10, 10],
            ],
            topEdge,
        )

        # right edge is top to bottom
        self.assertEqual(
            [
                [0, 0, 0],
                [0, 0, 0],
                [10, 10, 10],
                [21, 21, 21],
                [0, 0, 0],
                [0, 0, 0],
            ],
            rightEdge,
        )

        # bottom edge is right to left
        self.assertEqual(
            [
                [21, 21, 21],
                [20, 20, 20],
                [20, 20, 20],
                [20, 20, 20],
                [20, 20, 20],
                [20, 20, 20],
                [20, 20, 20],
                [20, 20, 20],
                [20, 20, 20],
                [20, 20, 20],
            ],
            bottomEdge,
        )

        # left edge is bottom to top
        self.assertEqual(
            [
                [0, 0, 0],
                [0, 0, 0],
                [20, 20, 20],
                [11, 11, 11],
                [0, 0, 0],
                [0, 0, 0],
            ],
            leftEdge,
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
