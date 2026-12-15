from manim import *

import numpy as np


class PointCoordinates(Scene):
    """点的坐标用 np.array([x, y, 0])；z 恒为 0（2D 场景）。"""

    def construct(self):
        ax = Axes(x_range=[-4, 4, 1], y_range=[-3, 3, 1],
                  x_length=8, y_length=5, tips=False)
        pts = [ax.c2p(-3, -1), ax.c2p(-1, 2), ax.c2p(1, -1), ax.c2p(3, 2)]
        line = VMobject(color=YELLOW).set_points_as_corners(pts)
        dots = VGroup(*[Dot(p, color=YELLOW) for p in pts])
        self.play(Create(ax), run_time=0.6)
        self.play(Create(line), FadeIn(dots), run_time=1.5)
        self.wait(1.2)
