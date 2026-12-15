# -*- coding: utf-8 -*-
"""238 支 3：运动错觉 —— Circle 点环 + Rotate 反向旋转，静止点阵看起来在流动。0.22.1 实跑。"""
from manim import *
import numpy as np

config.background_color = WHITE

CN = "STLiti"
MONO = "Consolas"


class MotionIllusion(Scene):
    """两圈等距点环反向匀速转动，交错配色让眼睛读出"流动"的方向。"""

    def construct(self):
        header = VGroup(
            Text("运动错觉：", font=CN, font_size=28, color=ORANGE),
            Text("Circle ", font=MONO, font_size=19, color=ORANGE),
            Text("点环", font=CN, font_size=19, color=ORANGE),
            Text(" + Rotate", font=MONO, font_size=19, color=ORANGE),
        ).arrange(RIGHT, buff=0.08).to_edge(UP, buff=0.35)
        self.add(header)

        def dot_ring(radius, n, color_a, color_b, dot_size=0.085):
            ring = VGroup()
            for i in range(n):
                angle = i * TAU / n
                dot = Circle(radius=dot_size,
                             fill_color=color_a if i % 2 == 0 else color_b,
                             fill_opacity=1.0)
                dot.set_stroke(width=0)
                dot.move_to(radius * np.array([np.cos(angle), np.sin(angle), 0]))
                ring.add(dot)
            return ring

        outer = dot_ring(1.7, 16, ORANGE, RED)
        inner = dot_ring(1.05, 12, TEAL, BLUE_D)
        core = Circle(radius=0.26, color=GOLD, fill_opacity=1)
        core.set_stroke(width=0)

        cap = VGroup(
            Text("点环反向旋转，", font=CN, font_size=19, color=GOLD),
            Text("Rotate(..., about_point=ORIGIN)", font=MONO, font_size=16, color=GOLD),
            Text(" 让静态点阵有了流动感", font=CN, font_size=19, color=GOLD),
        ).arrange(RIGHT, buff=0.06).to_edge(DOWN, buff=0.4)

        self.play(Create(outer), Create(inner), FadeIn(core), run_time=1.8)
        self.add(cap)
        self.play(
            AnimationGroup(
                Rotate(outer, angle=TAU, about_point=ORIGIN),
                Rotate(inner, angle=-TAU, about_point=ORIGIN),
            ),
            run_time=6.0,
        )
        self.play(
            AnimationGroup(
                Rotate(outer, angle=-TAU, about_point=ORIGIN),
                Rotate(inner, angle=TAU, about_point=ORIGIN),
            ),
            run_time=4.0,
        )
        self.wait(0.6)
