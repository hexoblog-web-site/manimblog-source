# -*- coding: utf-8 -*-
"""071 支2: 未知键静默过滤 —— 写错键名不报错也不生效。"""
from manim import *


class UnknownKeys(Scene):
    def construct(self):
        kw = dict(font="STLiti")
        title = Text("未知键：静默过滤，不报错也不生效", font_size=36, color=RED, **kw).to_edge(UP, buff=0.35)
        rule = Line(LEFT * 6.6, RIGHT * 6.6, color=BLUE_B, stroke_width=3).next_to(title, DOWN, buff=0.18)
        self.play(FadeIn(title), FadeIn(rule), run_time=0.7)

        code = VGroup(
            Text("with tempconfig({", font_size=25, color=YELLOW, font="Consolas"),
            Text('    "no_such_key": 1,', font_size=25, color=RED, font="Consolas"),
            Text('    "frame_rate": 45,', font_size=25, color=GREEN, font="Consolas"),
            Text("}): ...", font_size=25, color=YELLOW, font="Consolas"),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        code.shift(LEFT * 2.9 + DOWN * 0.2)
        self.play(LaggedStart(*[FadeIn(x) for x in code], lag_ratio=0.15, run_time=1.0))

        results = VGroup(
            Text("过滤源码：", font_size=22, color=BLUE_B, **kw),
            Text("{k:v for k,v in temp.items() if k in original}", font_size=17, color=WHITE, font="Consolas"),
            Text("no_such_key 不在 original -> 被丢掉", font_size=21, color=RED, **kw),
            Text("frame_rate 在 original -> 生效 = 45", font_size=21, color=GREEN, **kw),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        results.shift(RIGHT * 3.0 + DOWN * 0.2)
        self.play(FadeIn(results), run_time=0.8)
        self.wait(0.5)

        note = Text("写错键名既不报错也不生效，排查时最容易漏", font_size=22, color=YELLOW, **kw).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(2.2)
