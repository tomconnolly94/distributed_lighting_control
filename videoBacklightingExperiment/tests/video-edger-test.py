#!/usr/bin/env python3

import unittest
import numpy

from videoEdger import extractColoursFromFrame, extractColoursFromSide


class TestVideoEdger(unittest.TestCase):

    def test_extractColoursFromFrame_10x6(self):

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

    def test_extractColoursFromFrame_20x20(self):
        rawFrame = [
            [[0, 0, 0]] * 20,  # 1
            [[0, 0, 0]] * 20,  # 2
            [[0, 0, 0]] * 20,  # 3
            [[11, 11, 11]] + ([[10, 10, 10]] * 19),  # 4
            [[11, 11, 11]] + ([[10, 10, 10]] * 19),  # 5
            [[11, 11, 11]] + ([[10, 10, 10]] * 19),  # 6
            [[11, 11, 11]] + ([[10, 10, 10]] * 19),  # 7
            [[11, 11, 11]] + ([[10, 10, 10]] * 19),  # 8
            [[11, 11, 11]] + ([[10, 10, 10]] * 19),  # 9
            [[11, 11, 11]] + ([[10, 10, 10]] * 19),  # 10
            ([[20, 20, 20]] * 19) + [[21, 21, 21]],  # 11
            ([[20, 20, 20]] * 19) + [[21, 21, 21]],  # 12
            ([[20, 20, 20]] * 19) + [[21, 21, 21]],  # 13
            ([[20, 20, 20]] * 19) + [[21, 21, 21]],  # 14
            ([[20, 20, 20]] * 19) + [[21, 21, 21]],  # 15
            ([[20, 20, 20]] * 19) + [[21, 21, 21]],  # 16
            ([[20, 20, 20]] * 19) + [[21, 21, 21]],  # 17
            [[0, 0, 0]] * 20,  # 18
            [[0, 0, 0]] * 20,  # 19
            [[0, 0, 0]] * 20,  # 20
        ]

        from pprint import pprint

        pprint(rawFrame)

        frame = numpy.array(rawFrame)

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
                [10, 10, 10],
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
                [0, 0, 0],
                [10, 10, 10],
                [10, 10, 10],
                [10, 10, 10],
                [10, 10, 10],
                [10, 10, 10],
                [10, 10, 10],
                [10, 10, 10],
                [21, 21, 21],
                [21, 21, 21],
                [21, 21, 21],
                [21, 21, 21],
                [21, 21, 21],
                [21, 21, 21],
                [21, 21, 21],
                [0, 0, 0],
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
                [20, 20, 20],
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
                [0, 0, 0],
                [20, 20, 20],
                [20, 20, 20],
                [20, 20, 20],
                [20, 20, 20],
                [20, 20, 20],
                [20, 20, 20],
                [20, 20, 20],
                [11, 11, 11],
                [11, 11, 11],
                [11, 11, 11],
                [11, 11, 11],
                [11, 11, 11],
                [11, 11, 11],
                [11, 11, 11],
                [0, 0, 0],
                [0, 0, 0],
                [0, 0, 0],
            ],
            leftEdge,
        )

    def test_extractColoursFromSide(self):
        rawFrame = [[[2, 2, 2]] * 20, [[2, 2, 2]] * 20, [[2, 2, 2]] * 20]

        frame = numpy.array(rawFrame)

        from pprint import pprint

        pprint(rawFrame)
        coloursFromTopSide = extractColoursFromSide(frame, 0, 19, 0, 1)

        print(coloursFromTopSide)


if __name__ == "__main__":
    unittest.main(verbosity=2)
