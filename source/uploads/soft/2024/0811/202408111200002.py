from manim import *

import numpy as np

CN = "STLiti"
MONO = "Consolas"


class RunningClock(Scene):
    """综合：表盘 + 刻度 + 时分针 + 数值驱动 + 数字时间显示。"""

    def construct(self):
        t = ValueTracker(0)  # 小时数 0~12
        face = Circle(radius=3, color=WHITE, stroke_width=3)
        ticks = VGroup()
        for k in range(12):
            ang = PI / 2 - k * TAU / 12
            p = np.array([3 * np.cos(ang), 3 * np.sin(ang), 0])
            ticks.add(Line(p, p * 0.9, color=GOLD))
        hour = always_redraw(lambda: Line(
            ORIGIN,
            np.array([np.sin(t.get_value() * TAU / 12),
                      np.cos(t.get_value() * TAU / 12), 0]) * 1.6,
            color=WHITE, stroke_width=6,
        ))
        minute = always_redraw(lambda: Line(
            ORIGIN,
            np.array([np.sin(t.get_value() * TAU),
                      np.cos(t.get_value() * TAU), 0]) * 2.3,
            color=GOLD, stroke_width=4,
        ))
        clock = VGroup(face, ticks, hour, minute, Dot(ORIGIN, color=RED, radius=0.1))
        self.play(Create(face), LaggedStart(*[Create(x) for x in ticks], lag_ratio=0.03), run_time=1.5)
        self.add(hour, minute)
        self.play(t.animate.set_value(12), run_time=5, rate_func=linear)
        self.wait(0.8)
