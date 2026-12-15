# -*- coding: utf-8 -*-
"""偏移 diff 在 MaintainPositionRelativeTo 创建时快照。"""
from manim import *


class OffsetSnapshot(Scene):
    def construct(self):
        title = Text("偏移 diff：在动画创建那一刻拍快照",
                     font_size=28, color=WHITE)
        title.to_edge(UP, buff=0.38)

        c = Circle(radius=0.55, color=BLUE_B, fill_color=BLUE_D,
                   fill_opacity=0.7).move_to([-3.3, 1.55, 0])
        s = Square(1.0, color=GREEN_B, fill_color=GREEN_D,
                   fill_opacity=0.7).move_to([-3.3, -1.45, 0])
        link = always_redraw(lambda: DashedLine(
            c.get_center(), s.get_center(), color=GREY_B, stroke_width=2
        ))

        step1 = Text("第 1 步：先单独把方块上移 1 格",
                     font_size=19, color=ORANGE)
        step1.move_to([0, 2.45, 0])
        step2 = Text("第 2 步：再创建动画并移动圆",
                     font_size=19, color=GREEN_B)
        step2.move_to([0, -3.05, 0])

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(c, s, link), FadeIn(step1), run_time=0.7)
        self.play(s.animate.shift(UP * 1.0), run_time=1.0)
        self.wait(0.4)

        # 关键：动画对象在方块已经上移之后才创建，diff 因此变成 (0, -2)
        follow = MaintainPositionRelativeTo(s, c)
        self.play(FadeOut(step1), FadeIn(step2), run_time=0.4)
        self.play(
            c.animate.shift(RIGHT * 5.4),
            follow,
            run_time=2.2,
        )
        self.wait(0.8)
