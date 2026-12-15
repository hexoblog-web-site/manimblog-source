# -*- coding: utf-8 -*-
"""151-1 实证：always_redraw 每帧调用 func()，再用 become() 替换内容。"""
from manim import *


class AlwaysRedrawBasics(Scene):
    def construct(self):
        title = Text("always_redraw：每帧重建同一个对象", font_size=29, color=WHITE)
        title.to_edge(UP, buff=0.35)

        ax = Axes(
            x_range=[0, 10, 2],
            y_range=[0, 3, 1],
            x_length=6.0,
            y_length=3.2,
            axis_config={"include_tip": False, "stroke_width": 2},
        ).shift(LEFT * 2.2 + DOWN * 0.45)

        ax_label = Text("数据坐标 x", font_size=18, color=GREY_A)
        ax_label.next_to(ax, DOWN, buff=0.28)

        t = ValueTracker(2.0)
        calls = ValueTracker(0)

        def make_bar():
            calls.increment_value(1)
            x = t.get_value()
            p0 = ax.c2p(0, 0.45)
            p1 = ax.c2p(x, 1.25)
            bar = Rectangle(
                width=max(p1[0] - p0[0], 0.01),
                height=p1[1] - p0[1],
                color=YELLOW_B,
                fill_color=BLUE_D,
                fill_opacity=0.75,
                stroke_width=2,
            )
            bar.move_to((p0 + p1) / 2)
            return bar

        bar = always_redraw(make_bar)
        call_num = Integer(0, font_size=30, color=GREEN_B)
        call_num.add_updater(lambda m: m.set_value(int(calls.get_value())))
        call_cap = Text("func() 调用次数", font_size=18, color=GREY_A)

        code1 = Text("mob = func()", font_size=18, color=BLUE_B)
        code2 = Text("每帧：mob.become(func())", font_size=18, color=YELLOW_B)
        note = Text(
            "旧对象还在，内容被新对象整体替换",
            font_size=17,
            color=GREY_A,
        )

        right = VGroup(call_cap, call_num, code1, code2, note)
        right.arrange(DOWN, buff=0.34, aligned_edge=LEFT)
        right.move_to(RIGHT * 3.65 + DOWN * 0.25)

        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(ax), FadeIn(ax_label), run_time=0.8)
        self.add(bar)
        self.add(call_num)
        self.play(FadeIn(call_cap, code1, code2, note), run_time=0.6)
        self.wait(0.4)
        self.play(t.animate.set_value(8.0), run_time=2.6, rate_func=linear)
        self.wait(0.6)
