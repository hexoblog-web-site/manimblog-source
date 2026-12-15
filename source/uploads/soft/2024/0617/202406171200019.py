# -*- coding: utf-8 -*-
"""067 支4: 反面教材 —— 在 interpolate_mobject 里累积 shift，回退 alpha 不复原。"""
from manim import *


class BadBubble(Animation):
    """错误示范：每帧 shift 累积，alpha 回退时不会回到起点。"""

    def __init__(self, **kwargs):
        b = Circle(radius=0.5, color=RED, fill_opacity=0.5, stroke_width=3)
        b.move_to(DOWN * 2.5)
        super().__init__(b, **kwargs)

    def interpolate_mobject(self, alpha):
        # 错误：每帧累加，与 alpha 无绝对对应
        self.mobject.shift(UP * 0.02)


class BadInterpolation(Scene):
    def construct(self):
        kw = dict(font="STLiti")
        title = Text("反面教材：累积 shift 的后果", font_size=36, color=RED, **kw).to_edge(UP, buff=0.3)
        self.play(Write(title), run_time=0.7)

        # 好的：按 alpha 绝对计算
        good = Circle(radius=0.5, color=GREEN, fill_opacity=0.5, stroke_width=3).shift(LEFT * 3 + DOWN * 2.5)
        good_lbl = Text("正确：从起点算绝对位置", font_size=19, color=GREEN, **kw).next_to(good, DOWN, buff=0.4)
        # 坏的：累积
        bad = Circle(radius=0.5, color=RED, fill_opacity=0.5, stroke_width=3).shift(RIGHT * 3 + DOWN * 2.5)
        bad_lbl = Text("错误：每帧 shift 累加", font_size=19, color=RED, **kw).next_to(bad, DOWN, buff=0.4)
        self.play(FadeIn(good), FadeIn(good_lbl), FadeIn(bad), FadeIn(bad_lbl), run_time=0.6)

        tr = ValueTracker(0)
        good.add_updater(lambda m: m.move_to([-3, -2.5 + 4 * tr.get_value(), 0]))
        # 坏的不加 updater，用 BadBubble 动画演示累积——这里直接手动累积
        def bad_step():
            bad.shift(UP * 0.06)
        self.add(good, bad)
        self.play(tr.animate.set_value(1), run_time=2, rate_func=linear)
        for _ in range(33):
            bad_step()
        self.wait(0.3)
        # alpha 回退
        self.play(tr.animate.set_value(0), run_time=2, rate_func=linear)
        for _ in range(33):
            bad_step()
        note = Text("alpha 回到 0，绿色回起点，红色仍在原位累积漂移",
                    font_size=18, color=YELLOW, **kw).to_edge(DOWN, buff=0.2)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.5)
