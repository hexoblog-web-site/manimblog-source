# -*- coding: utf-8 -*-
"""156-2 FadeTransform 与 Transform 同屏对照：一个是溶解，一个是形变。"""
from manim import *


class FadeVsTransform(Scene):
    def construct(self):
        title = Text("同样是圆变三角，过程完全不同", font_size=31, color=WHITE)
        title.to_edge(UP, buff=0.36)

        def pair(x0):
            c = Circle(radius=0.72, color=BLUE, stroke_width=7)
            c.move_to([x0, 1.20, 0])
            t = Triangle(color=YELLOW, stroke_width=7, radius=0.95)
            t.move_to([x0, -0.85, 0])
            return c, t

        c1, t1 = pair(-3.55)
        c2, t2 = pair(3.55)

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(c1, shift=DOWN * 0.2), FadeIn(c2, shift=DOWN * 0.2),
                  run_time=0.8)
        self.wait(0.5)

        self.play(
            FadeTransform(c1, t1),
            Transform(c2, t2),
            run_time=2.6,
        )
        self.wait(0.5)

        l1 = Text("FadeTransform", font_size=24, color=TEAL_C)
        l1.move_to([-3.55, -2.30, 0])
        l2 = Text("Transform", font_size=24, color=ORANGE)
        l2.move_to([3.55, -2.30, 0])
        s1 = Text("交叉溶解 + 移动", font_size=19, color=GREY_B)
        s1.next_to(l1, DOWN, buff=0.14)
        s2 = Text("点对点插值，真的形变", font_size=19, color=GREY_B)
        s2.next_to(l2, DOWN, buff=0.14)

        self.play(FadeIn(l1), FadeIn(l2), run_time=0.6)
        self.play(FadeIn(s1), FadeIn(s2), run_time=0.6)
        self.wait(1.0)

        cap = Text("左边全程都是圆，只是越来越淡；右边才是圆慢慢长成三角",
                   font_size=22, color=GREY_A)
        cap.to_edge(DOWN, buff=0.36)
        self.play(FadeIn(cap, shift=UP * 0.12), run_time=0.6)
        self.wait(2.2)
