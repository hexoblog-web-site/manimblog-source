# -*- coding: utf-8 -*-
"""alpha 经过 rate_func 后进入函数，颜色按 RGB 线性插值。"""
from manim import *


class AlphaColorBand(Scene):
    def construct(self):
        title = Text("alpha 怎么变成颜色：先过 rate_func，再做插值",
                     font_size=28, color=WHITE)
        title.to_edge(UP, buff=0.38)

        alphas = [0.0, 0.25, 0.5, 0.75, 1.0]
        xs = [-5.0, -2.5, 0.0, 2.5, 5.0]
        circles = VGroup()
        labs = VGroup()
        for a, x in zip(alphas, xs):
            col = interpolate_color(BLUE, RED, a)
            dot = Circle(radius=0.42, color=col, fill_color=col,
                         fill_opacity=1.0, stroke_width=2)
            dot.move_to([x, 1.15, 0])
            lab = Text("α = %.2f" % a, font_size=17, color=GREY_A)
            lab.move_to([x, 0.35, 0])
            circles.add(dot)
            labs.add(lab)

        cap = Text("BLUE → RED 的中点是灰紫色，不是鲜亮的过渡色",
                   font_size=18, color=YELLOW_B)
        cap.move_to([0, -0.35, 0])

        live = Circle(radius=0.55, color=BLUE, fill_color=BLUE,
                      fill_opacity=1.0, stroke_width=2)
        live.move_to([0, -1.65, 0])
        num = DecimalNumber(0.00, num_decimal_places=2,
                            font_size=22, color=WHITE)
        num.move_to([2.0, -1.65, 0])

        track = Line([-4.5, -2.55, 0], [4.5, -2.55, 0],
                     color=GREY_B, stroke_width=2)
        pointer = Dot([-4.5, -2.55, 0], radius=0.10, color=YELLOW_B)
        tracker_group = VGroup(live, num, pointer)

        def color_by_alpha(obj, alpha):
            col = interpolate_color(BLUE, RED, alpha)
            obj[0].set_color(col).set_fill(col, opacity=1.0)
            obj[1].set_value(alpha)
            obj[2].move_to([-4.5 + 9.0 * alpha, -2.55, 0])

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(circles), run_time=0.7)
        self.play(FadeIn(labs, cap), run_time=0.5)
        self.add(tracker_group)
        self.play(FadeIn(track), run_time=0.4)

        self.play(
            UpdateFromAlphaFunc(tracker_group, color_by_alpha,
                                rate_func=linear),
            run_time=3.2,
        )
        self.wait(0.7)
