# -*- coding: utf-8 -*-
"""get_text 返回 Tex、get_tex 返回 MathTex，中文须自己建 Text。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class LabelTypesCompare(Scene):
    def construct(self):
        title = cn("get_text 与 get_tex 的真实身份", 30).to_edge(
            UP, buff=0.3)
        self.play(FadeIn(title), run_time=0.5)
        line = Line([-2.6, 0, 0], [2.6, 0, 0]).set_color(ORANGE)
        brace = Brace(line, direction=DOWN)
        self.play(FadeIn(line), FadeIn(brace), run_time=0.8)
        c0 = cap("b.get_text('Horizontal distance')",
                 "返回 Tex：center 环境，走 LaTeX 编译")
        self.play(FadeIn(c0), run_time=0.5)
        lab1 = brace.get_text("Horizontal distance")
        self.play(FadeIn(lab1), run_time=0.8)
        self.wait(1.2)
        self.play(FadeOut(lab1), FadeOut(c0), run_time=0.4)
        c1 = cap("b.get_tex('x-x_1')",
                 "返回 MathTex：align* 环境", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        lab2 = brace.get_tex("x-x_1")
        self.play(FadeIn(lab2), run_time=0.8)
        self.wait(1.2)
        self.play(FadeOut(lab2), FadeOut(c1), run_time=0.4)
        c2 = cap("Text(...).put_at_tip(...)",
                 "中文自己建 Text 再 put_at_tip", ORANGE)
        self.play(FadeIn(c2), run_time=0.5)
        cn_lab = Text("水平距离", font="STLiti", font_size=30,
                      color=YELLOW)
        brace.put_at_tip(cn_lab)
        self.play(FadeIn(cn_lab), run_time=0.8)
        self.wait(1.4)
