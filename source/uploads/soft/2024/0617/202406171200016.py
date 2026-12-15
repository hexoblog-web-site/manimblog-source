# -*- coding: utf-8 -*-
"""067 支3: 参数对比 —— bubble_count 与颜色列表的差别。"""
from manim import *
import random


class BubbleField(Animation):
    def __init__(self, count, colors, seed=3, **kwargs):
        rng = random.Random(seed)
        bubbles = VGroup()
        self.info = []
        for _ in range(count):
            size = rng.uniform(0.12, 0.4)
            b = Circle(radius=size, color=rng.choice(colors), fill_opacity=0.4, stroke_width=2)
            x = rng.uniform(-6, 6)
            y = rng.uniform(-2.5, 2.5)
            b.move_to([x, y, 0])
            bubbles.add(b)
            self.info.append({"start": b.get_center().copy(), "base_w": b.width,
                              "rise": rng.uniform(1, 4), "growth": rng.uniform(1.1, 1.9),
                              "fade": rng.uniform(0.6, 1.0)})
        super().__init__(bubbles, **kwargs)

    def interpolate_mobject(self, alpha):
        for b, info in zip(self.mobject, self.info):
            s = info["start"]
            b.move_to([s[0], s[1] + info["rise"] * alpha, s[2]])
            b.set_width(info["base_w"] * (1 + (info["growth"] - 1) * alpha))
            op = max(0.0, 0.4 * (1 - info["fade"] * alpha))
            b.set_fill(opacity=op); b.set_stroke(opacity=op)


class ParamCompare(Scene):
    def construct(self):
        kw = dict(font="STLiti")
        title = Text("调参数：数量与颜色", font_size=36, color=RED, **kw).to_edge(UP, buff=0.3)
        self.play(Write(title), run_time=0.7)

        left = Text("count=8, 2 色", font_size=20, color=BLUE, **kw).shift(LEFT * 3.4 + DOWN * 3.0)
        right = Text("count=40, 6 色", font_size=20, color=ORANGE, **kw).shift(RIGHT * 3.4 + DOWN * 3.0)
        self.play(FadeIn(left), FadeIn(right), run_time=0.5)

        # 左右两半各自的气泡动画（用两个 Animation 同时播）
        a1 = BubbleField(8, [BLUE, GREEN], seed=1, run_time=3)
        a2 = BubbleField(40, [RED, BLUE, GREEN, YELLOW, PURPLE, ORANGE], seed=2, run_time=3)
        # 把各自的 mobject 限制在左右半屏
        for b in a1.mobject: b.shift(LEFT * 3.4)
        for b in a2.mobject: b.shift(RIGHT * 3.4)
        for info in a1.info: info["start"] = info["start"] + LEFT * 3.4
        for info in a2.info: info["start"] = info["start"] + RIGHT * 3.4
        self.play(a1, a2, run_time=3)
        self.wait(0.4)
