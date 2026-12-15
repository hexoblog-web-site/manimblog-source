# -*- coding: utf-8 -*-
"""013-S1 多行环境：align* / 内嵌 aligned / gather*，以及 aligned 单独用的坑。"""
import os

TEXBIN = r"D:\manim-tools\TinyTeX\TinyTeX\bin\windows"
os.environ["PATH"] = TEXBIN + os.pathsep + os.environ.get("PATH", "")

from manim import *

CN = "STLiti"
MONO = "Consolas"


class MultiLineEnv(Scene):
    """0.22.1 实跑：可用环境与 amsmath 报错的边界。"""

    def construct(self):
        title = VGroup(
            Text("多行环境：对齐与换行", font=CN, font_size=34, color=BLUE_B),
            Text("  align* / aligned / gather*", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.2).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.6)

        rows = []

        # (1) align*：默认环境，\\ 换行、& 对齐
        a = MathTex(r"a &= b + c \\", r"d &= e - f",
                    tex_environment="align*", font_size=38)
        la = VGroup(
            Text("(1) align* 默认：", font=CN, font_size=17, color=TEAL),
            VGroup(
                Text("  \\\\", font=MONO, font_size=16, color=GREY_B),
                Text(" 换行，", font=CN, font_size=16, color=GREY_B),
                Text("&", font=MONO, font_size=16, color=GREY_B),
                Text(" 对齐", font=CN, font_size=16, color=GREY_B),
            ).arrange(RIGHT, buff=0.02),
        ).arrange(RIGHT, buff=0.1)
        rows.append((VGroup(a, la).arrange(DOWN, buff=0.28).move_to(UP * 2.0), a, la))

        # (2) aligned 必须内嵌进公式文本
        b = MathTex(r"\begin{aligned} a &= b + c \\ d &= e - f \end{aligned}",
                    font_size=38)
        lb = VGroup(
            Text("(2) aligned 内嵌：", font=CN, font_size=17, color=BLUE),
            Text("  \\begin{aligned}...\\end{aligned}", font=MONO,
                 font_size=15, color=GREY_B),
        ).arrange(RIGHT, buff=0.1)
        rows.append((VGroup(b, lb).arrange(DOWN, buff=0.28).move_to(UP * 0.1), b, lb))

        # (3) gather*：多行居中，不需要 &
        c = MathTex(r"a = b + c \\", r"d = e - f",
                    tex_environment="gather*", font_size=38)
        lc = VGroup(
            Text("(3) gather*：", font=CN, font_size=17, color=GOLD),
            Text("  多行居中，不用 &", font=CN, font_size=16, color=GREY_B),
        ).arrange(RIGHT, buff=0.1)
        rows.append((VGroup(c, lc).arrange(DOWN, buff=0.28).move_to(DOWN * 1.8), c, lc))

        for block, formula, label in rows:
            self.play(Write(formula), run_time=0.85)
            self.play(FadeIn(label), run_time=0.4)
            self.wait(0.2)

        warn = Text("踩坑：tex_environment=\"aligned\" 单独用会报 amsmath 错",
                    font=CN, font_size=17, color=MAROON).move_to(DOWN * 3.35)
        self.play(FadeIn(warn), run_time=0.5)
        self.wait(1.5)
