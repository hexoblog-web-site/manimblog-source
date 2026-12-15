# -*- coding: utf-8 -*-
"""040 场景0：Text 的 font 参数——中文 STLiti / 英文 Consolas / 默认字体。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class TextFonts(Scene):
    """font 参数直接生效：同一串文本换字体，字形宽高随之改变。"""

    def construct(self):
        title = VGroup(
            Text("Text 的字体：", font=CN, font_size=30, color=BLUE_B),
            Text("font = ...", font=MONO, font_size=20, color=YELLOW),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.32)
        sub = Text("font 参数直接生效；不传则用 Manim 默认字体（在进程内读回为空串）",
                   font=CN, font_size=16, color=GREY_A).next_to(title, DOWN, buff=0.16)
        self.play(FadeIn(title, shift=DOWN * 0.15), FadeIn(sub), run_time=0.6)

        def row(tag, txt, font, col, size=34):
            t = Text(txt, font=font, font_size=size, color=col)
            lab = Text(tag, font=MONO, font_size=15, color=GREY_B)
            grp = VGroup(lab, t).arrange(RIGHT, buff=0.3)
            return grp

        r1 = row("font=''", "排版 ABC 123", "", WHITE)
        r2 = row("STLiti", "中文排版", CN, TEAL)
        r3 = row("Consolas", "ABC abc 123", MONO, YELLOW)
        r4 = row("STLiti+EN", "中英混排", CN, GREEN_B)
        for r, y in zip((r1, r2, r3, r4), (2.3, 1.2, 0.1, -1.0)):
            r.move_to(UP * y)
        self.play(LaggedStart(FadeIn(r1, shift=RIGHT * 0.2),
                              FadeIn(r2, shift=RIGHT * 0.2),
                              FadeIn(r3, shift=RIGHT * 0.2),
                              FadeIn(r4, shift=RIGHT * 0.2), lag_ratio=0.25),
                  run_time=1.4)

        # 中英混排：拆成两个 Text 各用各的字体，再 arrange(RIGHT) 对齐
        note1 = VGroup(
            Text("中文用 STLiti，英文代码用 Consolas；", font=CN, font_size=16, color=GREY_A),
            Text("VGroup(...).arrange(RIGHT)", font=MONO, font_size=15, color=TEAL),
        ).arrange(RIGHT, buff=0.08).move_to(DOWN * 2.25)

        mixed = VGroup(
            Text("结果：", font=CN, font_size=20, color=BLUE_B),
            Text("a^2+b^2", font=MONO, font_size=22, color=YELLOW),
            Text(" 与中文并排", font=CN, font_size=20, color=GREEN_B),
        ).arrange(RIGHT, buff=0.1).move_to(DOWN * 2.8)
        self.play(FadeIn(note1), FadeIn(mixed), run_time=0.6)

        tip = Text("MathTex 不能传 font：字体由 LaTeX(Computer Modern) 决定",
                   font=CN, font_size=15, color=RED_B).move_to(DOWN * 3.35)
        self.play(FadeIn(tip), run_time=0.5)
        self.wait(2.0)
