# -*- coding: utf-8 -*-
"""152-1 实证：add_updater 的 call_updater 默认值与 updater 的逐帧调用。"""
from manim import *


class UpdaterBasics(Scene):
    def construct(self):
        title = Text("add_updater：添加之后立刻执行吗？",
                     font_size=30, color=WHITE)
        title.to_edge(UP, buff=0.38)

        dot = Dot(RIGHT * 2.5, color=BLUE, radius=0.13)
        dot_cap = Text("被跟随的点", font_size=19, color=BLUE)
        dot_cap.next_to(dot, UP, buff=0.18)

        cap1 = Text("call_updater=False（默认）", font_size=20, color=GREY_A)
        cap1.move_to([-4.15, 0.80, 0])
        num1 = DecimalNumber(2.5, num_decimal_places=2,
                             font_size=28, color=GREY_A)
        num1.move_to([-4.15, 0.20, 0])
        # 故意给一个错误的初值，用来观察是否立即更新
        num1.set_value(0)

        cap2 = Text("call_updater=True", font_size=20, color=GREEN_B)
        cap2.move_to([-4.15, -1.00, 0])
        num2 = DecimalNumber(0, num_decimal_places=2,
                             font_size=28, color=GREEN_B)
        num2.move_to([-4.15, -1.60, 0])

        num1.add_updater(lambda m: m.set_value(dot.get_center()[0]))
        num2.add_updater(lambda m: m.set_value(dot.get_center()[0]),
                         call_updater=True)

        note = Text("添加后立刻看：上面还是 0，下面已经是 2.5",
                    font_size=19, color=YELLOW)
        note.move_to([0, -2.65, 0])

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(dot), FadeIn(dot_cap),
                  FadeIn(cap1), FadeIn(num1),
                  FadeIn(cap2), FadeIn(num2), run_time=0.8)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(0.6)

        self.play(Rotate(dot, angle=PI, about_point=ORIGIN), run_time=2.2)
        self.wait(0.8)
