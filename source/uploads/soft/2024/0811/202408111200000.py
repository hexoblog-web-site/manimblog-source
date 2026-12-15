from manim import *

import numpy as np

CN = "STLiti"
MONO = "Consolas"


class ClockHands(Scene):
    """时针分针：Line 绕 about_point 旋转，长度不同。"""

    def construct(self):
        hour = Line(ORIGIN, UP * 1.6, color=WHITE, stroke_width=6)
        minute = Line(ORIGIN, UP * 2.3, color=GOLD, stroke_width=4)
        hub = Dot(ORIGIN, color=RED, radius=0.1)
        self.play(Create(hour), Create(minute), FadeIn(hub), run_time=0.8)
        # 时针走 3 小时 = -3*PI/6（顺时针），分针走一圈 = -TAU
        self.play(
            Rotate(hour, angle=-3 * PI / 6, about_point=ORIGIN),
            Rotate(minute, angle=-TAU, about_point=ORIGIN),
            run_time=3, rate_func=linear,
        )
        self.wait(0.8)
