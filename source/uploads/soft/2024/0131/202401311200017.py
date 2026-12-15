# -*- coding: utf-8 -*-
"""035 场景4：Paragraph 分行对齐 + font_size 字号 + 中英混排综合。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class ParagraphAndMixScene(Scene):
    def construct(self):
        self.camera.background_color = "#0d0d1a"
        title = VGroup(
            Text("段落与字号", font=CN, font_size=36, color=YELLOW),
            Text("Paragraph / font_size / ", font=MONO, font_size=17, color=WHITE),
            Text("混排", font=CN, font_size=17, color=WHITE),
        ).arrange(RIGHT, buff=0.4).to_edge(UP, buff=0.4)
        self.play(FadeIn(title), run_time=0.6)

        # 字号阶梯
        sizes = VGroup()
        for fs, col in ((24, TEAL), (36, YELLOW), (48, ORANGE), (64, RED)):
            t = VGroup(
                Text("字号 %d" % fs, font=CN, font_size=18, color=GREY_B),
                Text("排版", font=CN, font_size=fs, color=col),
            ).arrange(RIGHT, buff=0.3)
            sizes.add(t)
        sizes.arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        sizes.to_edge(LEFT, buff=0.7).shift(UP * 0.55)
        self.play(LaggedStart(*[FadeIn(s, shift=RIGHT * 0.2) for s in sizes],
                              lag_ratio=0.15), run_time=1.0)

        # Paragraph 三行对齐
        para = Paragraph(
            "中文排版第一行", "中文排版第二行", "中文排版第三行",
            font=CN, font_size=30, line_spacing=1.0,
            alignment="left", warn_missing_font=False)
        para.to_edge(RIGHT, buff=0.8).shift(UP * 0.5)
        self.play(FadeIn(para), run_time=0.7)

        # 底部：中英混排综合
        mix = VGroup(
            Text("中文用 ", font=CN, font_size=24, color=TEAL),
            Text("STLiti", font=MONO, font_size=24, color=WHITE),
            Text("，代码用 ", font=CN, font_size=24, color=TEAL),
            Text("Consolas", font=MONO, font_size=24, color=WHITE),
            Text("，用 ", font=CN, font_size=24, color=TEAL),
            Text("arrange(RIGHT)", font=MONO, font_size=22, color=BLUE),
            Text(" 拼接", font=CN, font_size=24, color=TEAL),
        ).arrange(RIGHT, buff=0.08).to_edge(DOWN, buff=0.6)
        self.play(FadeIn(mix), run_time=0.6)
        self.wait(1.3)
