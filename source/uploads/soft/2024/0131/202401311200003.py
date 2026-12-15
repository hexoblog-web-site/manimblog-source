# -*- coding: utf-8 -*-
"""035 场景0：中文文本排版总览——原稿核对 + font 差异（STLiti vs Consolas）。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class TextLayoutOverview(Scene):
    def construct(self):
        self.camera.background_color = "#0d0d1a"
        title = VGroup(
            Text("中文文本排版", font=CN, font_size=38, color=YELLOW),
            Text("Text / Pango", font=MONO, font_size=22, color=WHITE),
        ).arrange(RIGHT, buff=0.6).to_edge(UP, buff=0.35)
        sub = VGroup(
            Text("不用 ", font=CN, font_size=17, color=GREY_B),
            Text("LaTeX", font=MONO, font_size=17, color=GREY_B),
            Text(" 就能显示中文，关键是选对字体", font=CN, font_size=17, color=GREY_B),
        ).arrange(RIGHT, buff=0.06).next_to(title, DOWN, buff=0.12)
        self.play(FadeIn(title), FadeIn(sub), run_time=0.6)

        # 原稿写法：中文用 Microsoft YaHei
        r1 = VGroup(
            Text("原稿：", font=CN, font_size=17, color=ORANGE),
            Text('font="Microsoft YaHei"', font=MONO, font_size=17, color=WHITE),
        ).arrange(RIGHT, buff=0.2)
        # 实测：中文改用 STLiti
        r2 = VGroup(
            Text("实测：", font=CN, font_size=17, color=TEAL),
            Text('font="STLiti"', font=MONO, font_size=17, color=WHITE),
        ).arrange(RIGHT, buff=0.2)
        # 纯英文/代码：Consolas
        r3 = VGroup(
            Text("英文：", font=CN, font_size=17, color=BLUE),
            Text('font="Consolas"', font=MONO, font_size=17, color=WHITE),
        ).arrange(RIGHT, buff=0.2)
        rows = VGroup(r1, r2, r3).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        rows.to_edge(LEFT, buff=0.8).shift(UP * 0.85)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows],
                              lag_ratio=0.18), run_time=1.0)

        # 三行示例：中文 STLiti / 英文 Consolas / 中英混排
        demo_cn = Text("中文文本排版", font=CN, font_size=34, color=YELLOW)
        demo_en = Text("Manim Text", font=MONO, font_size=30, color=WHITE)
        demo_mix = VGroup(
            Text("中英", font=CN, font_size=30, color=TEAL),
            Text(" Manim ", font=MONO, font_size=28, color=WHITE),
            Text("混排", font=CN, font_size=30, color=TEAL),
        ).arrange(RIGHT, buff=0.12)
        demos = VGroup(demo_cn, demo_en, demo_mix).arrange(DOWN, buff=0.32)
        demos.to_edge(RIGHT, buff=0.8).shift(DOWN * 0.2)
        self.play(FadeIn(demo_cn), run_time=0.5)
        self.play(FadeIn(demo_en), run_time=0.5)
        self.play(FadeIn(demo_mix), run_time=0.5)

        note = VGroup(
            Text("结论：", font=CN, font_size=16, color=GREEN),
            Text("中文显式指定中文字体，英文/代码用等宽字体", font=CN,
                 font_size=16, color=WHITE),
        ).arrange(RIGHT, buff=0.15).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.4)
