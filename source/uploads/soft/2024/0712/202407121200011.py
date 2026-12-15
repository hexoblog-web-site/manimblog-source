# -*- coding: utf-8 -*-
"""073 支2: manim.cfg 真实键名 —— [CLI] 段哪些能写、scene_names 不能写。"""
from manim import *


class CfgKeys(Scene):
    def construct(self):
        kw = dict(font="STLiti")
        title = Text("manim.cfg 里到底能写哪些键", font_size=36, color=RED, **kw).to_edge(UP, buff=0.35)
        rule = Line(LEFT * 6.6, RIGHT * 6.6, color=BLUE_B, stroke_width=3).next_to(title, DOWN, buff=0.18)
        self.play(FadeIn(title), FadeIn(rule), run_time=0.7)

        left = VGroup(
            Text("[CLI]", font_size=26, color=YELLOW, font="Consolas"),
            Text("frame_rate = 60", font_size=23, color=GREEN, font="Consolas"),
            Text("pixel_width = 1920", font_size=23, color=GREEN, font="Consolas"),
            Text("pixel_height = 1080", font_size=23, color=GREEN, font="Consolas"),
            Text("background_color = BLACK", font_size=23, color=GREEN, font="Consolas"),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        left.next_to(rule, DOWN, buff=0.5).shift(LEFT * 2.7)
        box = SurroundingRectangle(left, color=GREEN, buff=0.28, stroke_width=2)
        self.play(Create(box), LaggedStart(*[FadeIn(x) for x in left], lag_ratio=0.15, run_time=1.2))

        head = Text("default.cfg 里有的键 → 可写进 manim.cfg", font_size=20, color=GREEN, **kw)
        head.next_to(box, DOWN, buff=0.3)
        self.play(FadeIn(head), run_time=0.5)
        self.wait(0.4)

        right = VGroup(
            Text("scene_names = MyScene", font_size=23, color=RED, font="Consolas"),
            Text("× 不在 default.cfg", font_size=21, color=RED, **kw),
            Text("它是 CLI --scene_names 的运行时键", font_size=19, color=GREY_B, **kw),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        right.next_to(rule, DOWN, buff=0.5).shift(RIGHT * 2.9)
        box2 = SurroundingRectangle(right, color=RED, buff=0.28, stroke_width=2)
        self.play(Create(box2), LaggedStart(*[FadeIn(x) for x in right], lag_ratio=0.15, run_time=1.0))

        note = Text("写进 cfg 不生效的键，configparser 会保留但 ManimConfig 不认",
                    font_size=20, color=GREY_B, **kw).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(2.0)
