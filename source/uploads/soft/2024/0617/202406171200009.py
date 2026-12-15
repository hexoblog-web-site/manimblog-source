# -*- coding: utf-8 -*-
"""067 支1: 灰度气泡 —— colors=[GRAY]，演示单个颜色参数如何切换风格。"""
from manim import *
import random


class BubbleEffect(Animation):
    def __init__(self, bubble_count=20, bubble_size_range=(0.1, 0.4),
                 rise_speed_range=(0.6, 2.0), growth_range=(1.0, 1.8),
                 fade_range=(0.6, 1.0), colors=None, seed=11, **kwargs):
        self.colors = colors or [RED, BLUE, GREEN]
        rng = random.Random(seed)
        bubbles = VGroup()
        self.info = []
        for _ in range(bubble_count):
            size = rng.uniform(*bubble_size_range)
            b = Circle(radius=size, color=rng.choice(self.colors),
                       fill_opacity=0.4, stroke_width=2)
            x = rng.uniform(-config.frame_width / 2 + 1, config.frame_width / 2 - 1)
            y = rng.uniform(-config.frame_height / 2 + 1, config.frame_height / 2 - 1)
            b.move_to([x, y, 0])
            bubbles.add(b)
            self.info.append({
                "start": b.get_center().copy(), "base_w": b.width,
                "rise": rng.uniform(*rise_speed_range),
                "growth": rng.uniform(*growth_range),
                "fade": rng.uniform(*fade_range),
            })
        super().__init__(bubbles, **kwargs)

    def interpolate_mobject(self, alpha):
        for b, info in zip(self.mobject, self.info):
            s = info["start"]
            b.move_to([s[0], s[1] + info["rise"] * alpha, s[2]])
            b.set_width(info["base_w"] * (1 + (info["growth"] - 1) * alpha))
            op = max(0.0, 0.4 * (1 - info["fade"] * alpha))
            b.set_fill(opacity=op); b.set_stroke(opacity=op)


class GrayBubbles(Scene):
    def construct(self):
        kw = dict(font="STLiti")
        title = Text("灰度气泡：colors=[GRAY]", font_size=36, color=RED, **kw).to_edge(UP, buff=0.3)
        self.play(Write(title), run_time=0.7)
        note = Text("只换颜色列表，动画逻辑完全不用动", font_size=22, color=GREY_B, **kw)
        note.to_edge(DOWN, buff=0.3)
        self.play(FadeIn(note), run_time=0.5)
        self.play(BubbleEffect(bubble_count=24, colors=[GREY_B, GREY_A], run_time=4), run_time=4)
        self.wait(0.4)
