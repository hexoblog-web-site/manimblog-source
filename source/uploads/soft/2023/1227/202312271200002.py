from manim import *

import numpy as np


class PointAlongPolyline(Scene):
    """ValueTracker 驱动动点沿折线走：pointwise_become_partial 按比例取点。"""

    def construct(self):
        pts = [np.array([-4, -1, 0]), np.array([-1, 2, 0]),
               np.array([1, -1, 0]), np.array([4, 2, 0])]
        line = VMobject(color=YELLOW).set_points_as_corners(pts)
        t = ValueTracker(0)
        dot = always_redraw(lambda: Dot(
            line.pointwise_become_partial(line, 0, t.get_value()).get_end(),
            color=RED, radius=0.1,
        ))
        self.play(Create(line), run_time=1.2)
        self.add(dot)
        self.play(t.animate.set_value(1), run_time=3, rate_func=linear)
        self.wait(0.8)
