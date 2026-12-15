# -*- coding: utf-8 -*-
"""067 支2: alpha 插值原理 —— 进度条与主气泡同步，直观看出 alpha 0→1 驱动绝对状态。"""
from manim import *


class AlphaPrinciple(Scene):
    def construct(self):
        kw = dict(font="STLiti")
        title = Text("alpha 是绝对进度，每帧从初始状态重算", font_size=32, color=RED, **kw).to_edge(UP, buff=0.3)
        self.play(Write(title), run_time=0.7)

        # 进度条（tracker 必须先定义，否则 always_redraw 的 lambda 引用不到）
        tracker = ValueTracker(0)
        track = Line(LEFT * 5, RIGHT * 5, color=GREY_B, stroke_width=6).shift(DOWN * 2.2)
        bar = always_redraw(lambda: Line(LEFT * 5, LEFT * 5 + RIGHT * 10 * tracker.get_value(),
                                         color=YELLOW, stroke_width=6).shift(DOWN * 2.2))
        lbl = always_redraw(lambda: Text("alpha = %.2f" % tracker.get_value(),
                                         font_size=22, color=YELLOW, font="Consolas").next_to(track, UP, buff=0.3))
        self.add(track, bar, lbl)

        # 一个气泡：位置随 alpha 绝对上升
        bubble = Circle(radius=0.5, color=BLUE, fill_opacity=0.5, stroke_width=3)
        bubble.add_updater(lambda m: m.move_to([-3.5, 2.5 - 4.5 * tracker.get_value(), 0]))
        self.add(bubble)

        # 公式说明
        formula = Text("位置 = 起点 + 速度 × alpha（不是每帧 shift 累加）",
                       font_size=20, color=TEAL, **kw).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(formula), run_time=0.5)
        self.play(tracker.animate.set_value(1), run_time=4, rate_func=linear)
        self.wait(0.4)
