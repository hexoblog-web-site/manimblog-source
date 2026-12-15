# -*- coding: utf-8 -*-
"""161-3 改背景色：background_color 的 setter 会重建 background。"""
from manim import *


class BackgroundDemo(Scene):
    def construct(self):
        ring = Circle(radius=2.6, color=WHITE, stroke_width=8)
        label = Text("background_color", font_size=28, color=WHITE)
        label.move_to(ORIGIN)
        self.add(ring, label)
        self.wait(1.0)

        hint = Text("默认色：config.background_color", font_size=26, color=GREY_B)
        hint.to_edge(DOWN, buff=0.5)
        self.add(hint)
        self.wait(1.2)

        # 直接赋值就换色：setter 里调用 init_background() 重建数组
        self.camera.background_color = "#1b4332"
        new_hint = Text("background_color = 深绿", font_size=26, color=GREY_A)
        new_hint.to_edge(DOWN, buff=0.5)
        self.play(Transform(hint, new_hint), run_time=0.5)
        self.wait(1.6)

        self.camera.background_color = "#6a040f"
        h3 = Text("background_color = 深红", font_size=26, color=GREY_A)
        h3.to_edge(DOWN, buff=0.5)
        self.play(Transform(hint, h3), run_time=0.5)
        self.wait(1.6)

        self.camera.background_color = config.background_color
        h4 = Text("还原成默认色", font_size=26, color=GREY_A)
        h4.to_edge(DOWN, buff=0.5)
        self.play(Transform(hint, h4), run_time=0.5)
        self.wait(1.2)
