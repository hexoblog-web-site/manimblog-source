# -*- coding: utf-8 -*-
"""013-S2 多段对齐：align* 用 & 对齐，VGroup.arrange 逐行对齐，align_to 左边缘对齐。"""
import os

TEXBIN = r"D:\manim-tools\TinyTeX\TinyTeX\bin\windows"
os.environ["PATH"] = TEXBIN + os.pathsep + os.environ.get("PATH", "")

from manim import *

CN = "STLiti"
MONO = "Consolas"


class MathTexAlignment(Scene):
    """0.22.1 实跑：公式内部的 & 对齐与公式之间的 arrange 对齐。"""

    def construct(self):
        title = VGroup(
            Text("MathTex 多段对齐", font=CN, font_size=34, color=BLUE_B),
            VGroup(
                Text("  & ", font=MONO, font_size=18, color=BLUE_B),
                Text("对齐 + ", font=CN, font_size=18, color=BLUE_B),
                Text("arrange / align_to", font=MONO, font_size=18, color=BLUE_B),
            ).arrange(RIGHT, buff=0.02),
        ).arrange(RIGHT, buff=0.2).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.6)

        # 上：align* 内部用 & 对齐
        aligned = MathTex(r"x + y &= 3 \\", r"x - y &= 1",
                          font_size=40).move_to(UP * 2.0)
        lab_a = VGroup(
            Text("内部对齐：", font=CN, font_size=18, color=TEAL),
            Text("r\"x+y &= 3 \\\\\"", font=MONO, font_size=17, color=GREY_B),
        ).arrange(RIGHT, buff=0.1).next_to(aligned, DOWN, buff=0.3)
        self.play(Write(aligned), run_time=0.9)
        self.play(FadeIn(lab_a), run_time=0.4)
        self.wait(0.2)

        # 下：逐行 MathTex，用 VGroup 对齐左边缘
        r1 = MathTex(r"a^2 + b^2", "=", r"c^2", font_size=36)
        r2 = MathTex(r"x = ", r"\frac{-b \pm \sqrt{b^2-4ac}}{2a}", font_size=36)
        r3 = MathTex(r"\sum_{i=1}^{n}", "i", "=", r"\frac{n(n+1)}{2}", font_size=36)
        block = VGroup(r1, r2, r3).arrange(DOWN, buff=0.36, aligned_edge=LEFT)
        block.move_to(DOWN * 1.0)

        x0 = block.get_left()[0] - 0.15
        guide = DashedLine([x0, block.get_top()[1] + 0.1, 0],
                           [x0, block.get_bottom()[1] - 0.1, 0],
                           color=GREY_B, dash_length=0.08)
        self.play(
            LaggedStart(*[FadeIn(r, shift=LEFT * 0.12) for r in block], lag_ratio=0.25),
            FadeIn(guide), run_time=1.2,
        )

        lab_b = VGroup(
            Text("逐行对齐：", font=CN, font_size=18, color=BLUE),
            Text(".arrange(DOWN, aligned_edge=LEFT)", font=MONO,
                 font_size=16, color=GREY_B),
        ).arrange(RIGHT, buff=0.1).next_to(block, DOWN, buff=0.3)
        self.play(FadeIn(lab_b), run_time=0.4)
        self.wait(0.2)

        tip = VGroup(
            Text("align_to(mob, LEFT) 也能左对齐，实测边缘差 ", font=CN,
                 font_size=16, color=GREY_B),
            Text("0.000000", font=MONO, font_size=16, color=MAROON),
        ).arrange(RIGHT, buff=0.08).move_to(DOWN * 3.4)
        self.play(FadeIn(tip), run_time=0.5)
        self.wait(1.5)
