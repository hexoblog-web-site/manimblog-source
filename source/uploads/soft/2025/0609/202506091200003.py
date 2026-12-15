# -*- coding: utf-8 -*-
"""每帧调用更新函数：UpdateFromFunc 忽略 alpha，UpdateFromAlphaFunc 用 rate_func(alpha)。"""
from manim import *


class FuncVsAlpha(Scene):
    def construct(self):
        title = Text("UpdateFromFunc 与 UpdateFromAlphaFunc 差在哪",
                     font_size=28, color=WHITE)
        title.to_edge(UP, buff=0.38)

        def rotor(cx, color):
            sq = Square(1.45, color=color, fill_color=color,
                        fill_opacity=0.18, stroke_width=3)
            mark = Line(ORIGIN, UP * 0.68, color=YELLOW_B, stroke_width=5)
            return VGroup(sq, mark).move_to([cx, 0.75, 0])

        left = rotor(-4.15, BLUE_B)
        mid = rotor(0, GREEN_B)
        right = rotor(4.15, ORANGE)

        lab_l = Text("UpdateFromFunc\n每帧 +1.5°，不看 alpha",
                     font_size=17, color=BLUE_B)
        lab_l.move_to([-4.15, -1.35, 0])
        lab_m = Text("UpdateFromAlphaFunc\nrate_func=linear",
                     font_size=17, color=GREEN_B)
        lab_m.move_to([0, -1.35, 0])
        lab_r = Text("UpdateFromAlphaFunc\n默认 smooth",
                     font_size=17, color=ORANGE)
        lab_r.move_to([4.15, -1.35, 0])

        tip = Text("左侧总角度 = 帧数 × 1.5°；换帧率就换结果",
                   font_size=17, color=RED_B)
        tip.move_to([0, -2.45, 0])

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(left, mid, right), run_time=0.6)
        self.play(FadeIn(lab_l, lab_m, lab_r, tip), run_time=0.6)

        def step_rotate(m):
            m.rotate(PI / 120)

        def alpha_rotate(cx, color):
            def updater(m, alpha):
                m.become(rotor(cx, color).rotate(TAU * alpha))
            return updater

        self.play(
            UpdateFromFunc(left, step_rotate),
            UpdateFromAlphaFunc(mid, alpha_rotate(0, GREEN_B),
                                rate_func=linear),
            UpdateFromAlphaFunc(right, alpha_rotate(4.15, ORANGE)),
            run_time=3.0,
        )
        self.wait(0.8)
