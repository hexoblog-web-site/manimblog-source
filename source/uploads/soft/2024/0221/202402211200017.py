# -*- coding: utf-8 -*-
"""040 场景4：混排与对齐——VGroup.arrange(RIGHT) / aligned_edge / next_to。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class MixedAlignment(Scene):
    """实测：arrange(RIGHT) 中心线对齐；aligned_edge=DOWN 底对齐；next_to 对齐边。"""

    def construct(self):
        title = VGroup(
            Text("混排与对齐：", font=CN, font_size=30, color=BLUE_B),
            Text("arrange(RIGHT) / aligned_edge", font=MONO,
                 font_size=16, color=YELLOW),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.32)
        self.play(FadeIn(title, shift=DOWN * 0.15), run_time=0.6)

        # ① arrange(RIGHT) 默认中心线对齐
        lab1 = Text("① 默认：中心线对齐（y 相同）", font=CN, font_size=17,
                    color=TEAL).move_to(UP * 2.25)
        a = VGroup(
            Text("中文说明", font=CN, font_size=32, color=WHITE),
            MathTex("E=mc^2", font_size=40, color=YELLOW),
        ).arrange(RIGHT, buff=0.3).move_to(UP * 1.55)
        self.play(FadeIn(lab1), FadeIn(a, shift=RIGHT * 0.1), run_time=0.7)

        # ② aligned_edge=DOWN 底对齐
        lab2 = Text("② aligned_edge=DOWN：底边对齐（bottom 相同）", font=CN,
                    font_size=17, color=PURPLE_B).move_to(UP * 0.75)
        b = VGroup(
            Text("中文说明", font=CN, font_size=32, color=WHITE),
            MathTex("E=mc^2", font_size=40, color=YELLOW),
        ).arrange(RIGHT, buff=0.3, aligned_edge=DOWN).move_to(UP * 0.05)
        self.play(FadeIn(lab2), FadeIn(b, shift=RIGHT * 0.1), run_time=0.7)

        # ③ next_to + aligned_edge=LEFT
        lab3 = Text("③ next_to(DOWN, aligned_edge=LEFT)：左对齐", font=CN,
                    font_size=17, color=GREEN_B).move_to(DOWN * 0.75)
        row = VGroup(
            Text("勾股定理：", font=CN, font_size=30, color=BLUE_B),
            MathTex("a^2+b^2=c^2", font_size=38, color=YELLOW),
        ).arrange(RIGHT, buff=0.2).move_to(DOWN * 1.45)
        note = Text("其中 c 为斜边", font=CN, font_size=22, color=GREY_A)
        note.next_to(row, DOWN, aligned_edge=LEFT, buff=0.35)
        self.play(FadeIn(lab3), FadeIn(row), FadeIn(note), run_time=0.8)

        tip = VGroup(
            Text("小结：", font=CN, font_size=15, color=GREY_A),
            Text("VGroup(Text(", font=MONO, font_size=14, color=TEAL),
            Text("中文", font=CN, font_size=15, color=TEAL),
            Text(",font=STLiti), MathTex(", font=MONO, font_size=14, color=TEAL),
            Text("公式", font=CN, font_size=15, color=TEAL),
            Text(")).arrange(RIGHT)", font=MONO, font_size=14, color=TEAL),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 2.85)
        self.play(FadeIn(tip), run_time=0.5)
        self.wait(2.0)
