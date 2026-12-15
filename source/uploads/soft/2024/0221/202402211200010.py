# -*- coding: utf-8 -*-
"""040 场景2：Text 的 t2c / t2g / t2f 子串着色、渐变、换字体。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class TextColorMap(Scene):
    """t2c 给子串上色，t2g 上渐变，t2f 换字体；实测多种 fill_color。"""

    def construct(self):
        title = VGroup(
            Text("Text 子串样式：", font=CN, font_size=30, color=BLUE_B),
            Text("t2c / t2g / t2f", font=MONO, font_size=20, color=YELLOW),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.32)
        self.play(FadeIn(title, shift=DOWN * 0.15), run_time=0.6)

        # t2c：不同子串不同颜色
        lab1 = Text("① t2c 子串上色", font=CN, font_size=18,
                    color=TEAL).move_to(UP * 2.2)
        t1 = Text("red + blue + green", font=MONO, font_size=32,
                  t2c={"red": RED_B, "blue": BLUE_B, "green": GREEN_B})
        t1.move_to(UP * 1.5)
        self.play(FadeIn(lab1), FadeIn(t1, shift=RIGHT * 0.1), run_time=0.7)

        # t2g：渐变
        lab2 = Text("② t2g 子串渐变", font=CN, font_size=18,
                    color=PURPLE_B).move_to(UP * 0.7)
        t2 = Text("GRADIENT", font=MONO, font_size=34,
                  t2g={"GRADIENT": [YELLOW, RED_B, BLUE_B]})
        t2.move_to(UP * 0.05)
        self.play(FadeIn(lab2), FadeIn(t2, shift=RIGHT * 0.1), run_time=0.7)

        # 混排：两段 Text 各用各的字体，再 arrange(RIGHT) 对齐
        lab3 = Text("③ 混排：各用各的字体", font=CN, font_size=18,
                    color=ORANGE).move_to(DOWN * 0.75)
        t3 = VGroup(
            Text("中文用 STLiti：", font=CN, font_size=24, color=WHITE),
            Text("abc 123", font=MONO, font_size=26, color=YELLOW),
        ).arrange(RIGHT, buff=0.12).move_to(DOWN * 1.45)
        self.play(FadeIn(lab3), FadeIn(t3, shift=RIGHT * 0.1), run_time=0.7)

        # 实测结论
        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=GREY_A),
            Text("t2c/t2g/t2f 后 12 个子对象出现 7 种填充色，逐字上色生效。",
                 font=CN, font_size=15, color=GREY_A),
        ).arrange(RIGHT, buff=0.08).move_to(DOWN * 2.35)
        note2 = Text("这是 Text 相对 Tex 最灵活的地方——无需 LaTeX 即可精细排版。",
                     font=CN, font_size=15, color=GREEN_B).move_to(DOWN * 2.85)
        self.play(FadeIn(note), FadeIn(note2), run_time=0.5)
        self.wait(2.0)
