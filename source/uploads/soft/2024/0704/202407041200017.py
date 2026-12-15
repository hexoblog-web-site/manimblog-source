# -*- coding: utf-8 -*-
"""071 支4: 嵌套 tempconfig + 传 ManimConfig 对象 + 别改输出规格。"""
from manim import *


class NestedAndObject(Scene):
    def construct(self):
        kw = dict(font="STLiti")
        title = Text("嵌套、传对象、与输出规格的边界", font_size=34, color=RED, **kw).to_edge(UP, buff=0.35)
        rule = Line(LEFT * 6.6, RIGHT * 6.6, color=BLUE_B, stroke_width=3).next_to(title, DOWN, buff=0.18)
        self.play(FadeIn(title), FadeIn(rule), run_time=0.7)

        left = VGroup(
            Text("嵌套 tempconfig", font_size=24, color=BLUE, **kw),
            Text("外层 20 -> 内层 10", font_size=21, color=WHITE, font="Consolas"),
            Text("内层退出回 20", font_size=21, color=GREEN, font="Consolas"),
            Text("全部退出回 60", font_size=21, color=GREY_B, font="Consolas"),
        ).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
        left.shift(LEFT * 3.0 + DOWN * 0.2)
        self.play(FadeIn(left), run_time=0.7)

        right = VGroup(
            Text("传 ManimConfig 对象", font_size=24, color=TEAL, **kw),
            Text("mc = config.copy()", font_size=21, color=WHITE, font="Consolas"),
            Text("mc.frame_rate = 77", font_size=21, color=WHITE, font="Consolas"),
            Text("with tempconfig(mc): ...", font_size=21, color=GREEN, font="Consolas"),
        ).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
        right.shift(RIGHT * 2.9 + DOWN * 0.2)
        self.play(FadeIn(right), run_time=0.7)
        self.wait(0.5)

        note = Text("注意：渲染规格在 Scene 初始化时已锁定，运行中改帧率只影响读数",
                    font_size=20, color=YELLOW, **kw).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(2.0)
