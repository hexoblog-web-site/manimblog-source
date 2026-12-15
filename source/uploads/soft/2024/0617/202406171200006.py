# -*- coding: utf-8 -*-
"""067 支0: 正确版彩色气泡 —— 保存初始状态，按 alpha 算绝对位置/大小/透明度。"""
from manim import *
import random


class BubbleEffect(Animation):
    """彩色气泡：上升、变大、淡出，全部按 alpha 从初始状态算绝对值。"""

    def __init__(self, bubble_count=25, bubble_size_range=(0.1, 0.5),
                 rise_speed_range=(0.6, 2.2), growth_range=(1.0, 2.2),
                 fade_range=(0.6, 1.0), colors=None, seed=7, **kwargs):
        self.size_range = bubble_size_range
        self.rise_range = rise_speed_range
        self.growth_range = growth_range
        self.fade_range = fade_range
        self.colors = colors or [RED, BLUE, GREEN, YELLOW, PURPLE, ORANGE]
        rng = random.Random(seed)
        bubbles = VGroup()
        self.info = []
        for _ in range(bubble_count):
            size = rng.uniform(*self.size_range)
            color = rng.choice(self.colors)
            b = Circle(radius=size, color=color, fill_opacity=0.4, stroke_width=2)
            x = rng.uniform(-config.frame_width / 2 + 1, config.frame_width / 2 - 1)
            y = rng.uniform(-config.frame_height / 2 + 1, config.frame_height / 2 - 1)
            b.move_to([x, y, 0])
            bubbles.add(b)
            self.info.append({
                "start": b.get_center().copy(),
                "base_w": b.width,
                "rise": rng.uniform(*self.rise_range),
                "growth": rng.uniform(*self.growth_range),
                "fade": rng.uniform(*self.fade_range),
            })
        super().__init__(bubbles, **kwargs)

    def interpolate_mobject(self, alpha):
        # 关键：alpha 是 0→1 的绝对进度，每帧都从初始状态重算，绝不累积
        for b, info in zip(self.mobject, self.info):
            start = info["start"]
            b.move_to([start[0], start[1] + info["rise"] * alpha, start[2]])
            b.set_width(info["base_w"] * (1 + (info["growth"] - 1) * alpha))
            opacity = max(0.0, 0.4 * (1 - info["fade"] * alpha))
            b.set_fill(opacity=opacity)
            b.set_stroke(opacity=opacity)


class ColorfulBubbles(Scene):
    def construct(self):
        kw = dict(font="STLiti")
        title = Text("彩色气泡：按 alpha 绝对插值", font_size=34, color=RED, **kw).to_edge(UP, buff=0.3)
        self.play(Write(title), run_time=0.7)
        self.play(BubbleEffect(bubble_count=30, run_time=4), run_time=4)
        self.wait(0.5)
