# -*- coding: utf-8 -*-
"""013-S4 中英混排：中文交给 Text(STLiti)，公式交给 MathTex，用 VGroup 并排。"""
import os

TEXBIN = r"D:\manim-tools\TinyTeX\TinyTeX\bin\windows"
os.environ["PATH"] = TEXBIN + os.pathsep + os.environ.get("PATH", "")

from manim import *

CN = "STLiti"
MONO = "Consolas"


class MixedChinese(Scene):
    """0.22.1 实跑：中文进 LaTeX 必报错，正解是 Text + MathTex 混排。"""

    def construct(self):
        title = VGroup(
            Text("中英混排：中文 Text + 公式 MathTex", font=CN,
                 font_size=32, color=BLUE_B),
            Text('  Text(font="STLiti")', font=MONO, font_size=17, color=BLUE_B),
        ).arrange(RIGHT, buff=0.2).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.6)

        # 错误写法（用 Text 演示，不真的交给 LaTeX）
        bad = VGroup(
            Text("错：", font=CN, font_size=21, color=MAROON),
            VGroup(
                Text('MathTex("', font=MONO, font_size=18, color=MAROON),
                Text("中文", font=CN, font_size=18, color=MAROON),
                Text('")  ->  Unicode character ', font=MONO,
                     font_size=18, color=MAROON),
                Text("报错", font=CN, font_size=18, color=MAROON),
            ).arrange(RIGHT, buff=0.03),
        ).arrange(RIGHT, buff=0.1).move_to(UP * 2.1)
        self.play(FadeIn(bad), run_time=0.5)

        # 正确写法 1：短公式
        good1 = VGroup(
            Text("质能方程：", font=CN, font_size=40, color=BLUE_B),
            MathTex(r"E = mc^2", font_size=40),
        ).arrange(RIGHT, buff=0.2).move_to(UP * 0.6)
        self.play(Write(good1), run_time=0.9)

        # 正确写法 2：稍长的公式，仍用 VGroup 并排
        good2 = VGroup(
            Text("前 n 项和：", font=CN, font_size=36, color=TEAL),
            MathTex(r"\sum_{k=1}^{n} k = \frac{n(n+1)}{2}", font_size=36),
        ).arrange(RIGHT, buff=0.2).move_to(DOWN * 0.8)
        self.play(Write(good2), run_time=0.9)

        note = VGroup(
            Text("中文说明一律 ", font=CN, font_size=17, color=GREY_B),
            Text('Text(font="STLiti")', font=MONO, font_size=17, color=TEAL),
            Text("，代码用 ", font=CN, font_size=17, color=GREY_B),
            Text("Consolas", font=MONO, font_size=17, color=TEAL),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 2.4)
        self.play(FadeIn(note), run_time=0.5)

        rule = VGroup(
            Text("中英同句拆成 VGroup(...).arrange(RIGHT)，中文不进 LaTeX。",
                 font=CN, font_size=17, color=MAROON),
        ).move_to(DOWN * 3.35)
        self.play(FadeIn(rule), run_time=0.5)
        self.wait(1.5)
