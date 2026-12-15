from manim import *

import numpy as np


class PolygonVariants(Scene):
    """折线变体：Polygon 自动闭合、DashedLine 分段虚线。"""

    def construct(self):
        tri = Polygon(
            np.array([-3, -1, 0]), np.array([-1, 2, 0]), np.array([1, -1, 0]),
            color=BLUE, stroke_width=4,
        )
        poly = Polygon(
            np.array([1.5, -1, 0]), np.array([2.5, 2, 0]),
            np.array([4, 1, 0]), np.array([3, -1.5, 0]),
            color=PINK, stroke_width=4,
        )
        dash = DashedLine(LEFT * 2 + DOWN * 2.5, RIGHT * 2 + DOWN * 2.5,
                          color=GOLD, stroke_width=3)
        self.play(Create(tri), Create(poly), Create(dash), run_time=1.5)
        self.wait(1.5)
