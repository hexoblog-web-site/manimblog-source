# -*- coding: utf-8 -*-
"""073 支4: 中文必须显式字体 + config 读取方式 —— 两个高频坑。"""
from manim import *


class FontAndRead(Scene):
    def construct(self):
        kw = dict(font="STLiti")
        title = Text("两个高频坑：中文字体 与 读取配置", font_size=36, color=RED, **kw).to_edge(UP, buff=0.35)
        rule = Line(LEFT * 6.6, RIGHT * 6.6, color=BLUE_B, stroke_width=3).next_to(title, DOWN, buff=0.18)
        self.play(FadeIn(title), FadeIn(rule), run_time=0.7)

        # 左：字体
        left = VGroup(
            Text("中文 Text 必须指定字体", font_size=23, color=GREEN, **kw),
            Text('Text("优先级", font="STLiti")', font_size=20, color=WHITE, font="Consolas"),
            Text("默认西文字体 -> 方块/豆腐", font_size=20, color=RED, **kw),
        ).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
        left.shift(LEFT * 2.9 + DOWN * 0.2)
        self.play(FadeIn(left), run_time=0.7)

        # 右：读取配置
        right = VGroup(
            Text("读取全局 config", font_size=23, color=BLUE, **kw),
            Text('config["frame_rate"]', font_size=20, color=WHITE, font="Consolas"),
            Text("-> 60.0", font_size=20, color=GREY_B, font="Consolas"),
            Text('config["background_color"]', font_size=20, color=WHITE, font="Consolas"),
            Text("-> #000000", font_size=20, color=GREY_B, font="Consolas"),
        ).arrange(DOWN, buff=0.26, aligned_edge=LEFT)
        right.shift(RIGHT * 3.0 + DOWN * 0.2)
        self.play(FadeIn(right), run_time=0.7)
        self.wait(0.5)

        note = Text("config 是全局单例，改它之前想清楚是否要 tempconfig 兜底",
                    font_size=20, color=YELLOW, **kw).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(2.0)
