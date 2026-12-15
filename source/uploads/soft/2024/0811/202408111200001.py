from manim import *

import numpy as np

CN = "STLiti"
MONO = "Consolas"


class DrivenHand(Scene):
    """ValueTracker 驱动指针角度：每帧从数值换算角度。"""

    def construct(self):
        t = ValueTracker(0)  # 0~12 小时
        hand = always_redraw(lambda: Line(
            ORIGIN,
            np.array([np.sin(t.get_value() * TAU / 12),
                      np.cos(t.get_value() * TAU / 12), 0]) * 2,
            color=YELLOW, stroke_width=5,
        ))
        self.add(hand)
        self.play(t.animate.set_value(12), run_time=4, rate_func=linear)
        self.wait(0.8)
