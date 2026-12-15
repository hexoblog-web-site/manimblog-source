# -*- coding: utf-8 -*-
"""040 场景1：行距 line_spacing 与字距（连字 disable_ligatures）。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class LineSpacingDemo(Scene):
    """line_spacing 直接改变整体高度；连字由字体与 Pango 决定。"""

    def construct(self):
        title = VGroup(
            Text("行距与字距：", font=CN, font_size=30, color=BLUE_B),
            Text("line_spacing / ligatures", font=MONO, font_size=18, color=YELLOW),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.32)
        self.play(FadeIn(title, shift=DOWN * 0.15), run_time=0.6)

        head = Text("同一段三行文字，只改 line_spacing：", font=CN,
                    font_size=17, color=GREY_A).move_to(UP * 2.35)
        self.play(FadeIn(head), run_time=0.4)

        def para(ls, col):
            p = Paragraph("春眠不觉晓", "处处闻啼鸟", "夜来风雨声",
                          font=CN, font_size=22, line_spacing=ls, color=col)
            return p

        specs = [(-1, WHITE), (1.0, TEAL), (1.8, GREEN_B)]
        paras = VGroup(*[para(ls, col) for ls, col in specs])
        paras.arrange(RIGHT, buff=0.7).move_to(UP * 0.55)
        labels = VGroup(*[
            Text("line_spacing=%s" % ls, font=MONO, font_size=14, color=col)
            for (ls, col) in specs
        ])
        for lab, pr in zip(labels, paras):
            lab.next_to(pr, DOWN, buff=0.2)
        self.play(LaggedStart(*[FadeIn(pr, shift=UP * 0.15) for pr in paras],
                              lag_ratio=0.2), run_time=1.2)
        self.play(FadeIn(*labels), run_time=0.4)

        # 高度实测标注
        hs = [pr.height for pr in paras]
        hnote = VGroup(
            Text("实测高度：", font=CN, font_size=15, color=GREY_A),
            Text("h=%.2f / %.2f / %.2f" % tuple(hs),
                 font=MONO, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.1).move_to(DOWN * 1.8)
        self.play(FadeIn(hnote), run_time=0.4)

        lig = VGroup(
            Text("字距由字体与 Pango 决定：", font=CN, font_size=16, color=GREY_A),
            Text("office", font=MONO, font_size=20, color=BLUE_B),
            Text(" 的连字可用 ", font=CN, font_size=16, color=GREY_A),
            Text("disable_ligatures=True", font=MONO, font_size=15, color=RED_B),
            Text(" 关闭。", font=CN, font_size=16, color=GREY_A),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 2.5)
        self.play(FadeIn(lig), run_time=0.5)
        self.wait(2.0)
