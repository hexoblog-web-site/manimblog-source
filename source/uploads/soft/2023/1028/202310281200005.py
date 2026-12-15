# -*- coding: utf-8 -*-
"""013-S0 基础 Tex：文本模式必须给公式加 $...$，MathTex 自动进数学模式。"""
import os

TEXBIN = r"D:\manim-tools\TinyTeX\TinyTeX\bin\windows"
os.environ["PATH"] = TEXBIN + os.pathsep + os.environ.get("PATH", "")

from manim import *

CN = "STLiti"
MONO = "Consolas"


class TexBasics(Scene):
    """0.22.1 实跑：Tex 是文本模式，MathTex 是数学模式。"""

    def construct(self):
        title = VGroup(
            Text("Tex 基础：公式要带 $...$", font=CN, font_size=34, color=BLUE_B),
            Text('  Tex(r"$E=mc^2$")', font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.2).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.6)

        # 上：Tex 文本模式，公式必须自己包 $...$
        tex = Tex(r"$E=mc^2$", font_size=64).move_to(UP * 1.55)
        lab1 = VGroup(
            Text("文本模式：", font=CN, font_size=19, color=TEAL),
            Text('Tex(r"$E=mc^2$")', font=MONO, font_size=19, color=GREY_B),
        ).arrange(RIGHT, buff=0.12).next_to(tex, DOWN, buff=0.35)
        self.play(Write(tex), run_time=0.9)
        self.play(FadeIn(lab1), run_time=0.5)
        self.wait(0.3)

        # 下：MathTex 数学模式，整串自动进数学模式
        mt = MathTex(r"E=mc^2", font_size=64).move_to(DOWN * 1.0)
        lab2 = VGroup(
            Text("数学模式：", font=CN, font_size=19, color=BLUE),
            Text('MathTex(r"E=mc^2")', font=MONO, font_size=19, color=GREY_B),
        ).arrange(RIGHT, buff=0.12).next_to(mt, DOWN, buff=0.35)
        self.play(Write(mt), run_time=0.9)
        self.play(FadeIn(lab2), run_time=0.5)
        self.wait(0.3)

        tip = VGroup(
            Text("不加 $ 的 Tex 会报 Missing $ inserted；", font=CN, font_size=17, color=MAROON),
            VGroup(
                Text("Tex ", font=MONO, font_size=17, color=GREY_B),
                Text("默认", font=CN, font_size=17, color=GREY_B),
                Text(" center", font=MONO, font_size=17, color=GREY_B),
                Text("，", font=CN, font_size=17, color=GREY_B),
                Text(" MathTex ", font=MONO, font_size=17, color=GREY_B),
                Text("默认", font=CN, font_size=17, color=GREY_B),
                Text(" align*", font=MONO, font_size=17, color=GREY_B),
            ).arrange(RIGHT, buff=0.02),
        ).arrange(RIGHT, buff=0.12).move_to(DOWN * 3.35)
        self.play(FadeIn(tip), run_time=0.5)
        self.wait(1.5)
