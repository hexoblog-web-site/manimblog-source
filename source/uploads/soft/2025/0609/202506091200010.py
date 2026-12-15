# -*- coding: utf-8 -*-
"""MaintainPositionRelativeTo 在 play 期间维持固定偏移，结束后失效。"""
from manim import *


class RelativeFollow(Scene):
    def construct(self):
        title = Text("MaintainPositionRelativeTo：只在 play 期间跟随",
                     font_size=28, color=WHITE)
        title.to_edge(UP, buff=0.38)

        c = Circle(radius=0.55, color=BLUE_B, fill_color=BLUE_D,
                   fill_opacity=0.7).move_to([-3.2, 0.95, 0])
        s = Square(1.0, color=GREEN_B, fill_color=GREEN_D,
                   fill_opacity=0.7).move_to([-3.2, -1.05, 0])
        link = always_redraw(lambda: DashedLine(
            c.get_center(), s.get_center(), color=GREY_B, stroke_width=2
        ))

        lab1 = Text("只移动圆，方块保持偏移跟随", font_size=19, color=GREEN_B)
        lab1.move_to([0, 2.45, 0])
        lab2 = Text("play 结束后再移圆，方块不再跟随",
                    font_size=19, color=ORANGE)
        lab2.move_to([0, -3.05, 0])

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(c, s, link), FadeIn(lab1), run_time=0.7)
        self.wait(0.3)

        self.play(
            c.animate.shift(RIGHT * 5.2),
            MaintainPositionRelativeTo(s, c),
            run_time=2.4,
        )
        self.wait(0.5)

        self.play(FadeOut(lab1), FadeIn(lab2), run_time=0.4)
        self.play(c.animate.shift(LEFT * 2.2), run_time=1.2)
        self.wait(0.7)
