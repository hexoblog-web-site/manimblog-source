# -*- coding: utf-8 -*-
"""不新建对象，只换外观：set_color 会连描边一起改。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ReuseStyle(Scene):
    def construct(self):
        title = cn("同一个圆，换四次外观", 26).to_edge(UP, buff=0.26)
        c = Circle(radius=1.9, color=WHITE).set_stroke(width=6).move_to(UP * 0.2)
        self.play(FadeIn(title), Create(c), run_time=1.2)

        c1 = cap("set_fill(RED, 1)", "第一次：填红，描边仍是白的")
        self.play(FadeIn(c1), run_time=0.4)
        self.play(c.animate.set_fill(RED, 1), run_time=1.0)
        self.wait(1.0)

        c2 = cap("set_stroke(YELLOW, 10)", "第二次：只动描边，红面不动")
        self.play(FadeOut(c1), FadeIn(c2), run_time=0.3)
        self.play(c.animate.set_stroke(YELLOW, 10), run_time=1.0)
        self.wait(1.0)

        c3 = cap("set_fill(opacity=0.3)", "第三次：只给透明度，颜色不用重写")
        self.play(FadeOut(c2), FadeIn(c3), run_time=0.3)
        self.play(c.animate.set_fill(opacity=0.3), run_time=1.0)
        self.wait(1.0)

        c4 = cap("set_color(GREEN)", "第四次：这一步两层颜色一起换")
        self.play(FadeOut(c3), FadeIn(c4), run_time=0.3)
        self.play(c.animate.set_color(GREEN), run_time=1.2)
        self.wait(1.6)
