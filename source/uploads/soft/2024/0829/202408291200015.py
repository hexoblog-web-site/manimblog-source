# -*- coding: utf-8 -*-
"""set_fill / set_stroke / set_color 三个开关各自管什么。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class PaintModes(Scene):
    def construct(self):
        title = cn("填充与描边的三个开关", 30).to_edge(UP, buff=0.3)
        self.play(FadeIn(title), run_time=0.4)

        a = Square(side_length=2.1, stroke_width=7, color=BLUE)
        a.move_to([-4.2, 0.55, 0])
        b = Square(side_length=2.1, stroke_width=7, color=BLUE)
        b.set_fill(BLUE, 0.4).move_to([0, 0.55, 0])
        c = Square(side_length=2.1, stroke_width=7, color=BLUE)
        c.set_fill(BLUE, 1).set_stroke(width=0).move_to([4.2, 0.55, 0])
        la = mono("hollow", 18, BLUE_B).move_to([-4.2, -0.95, 0])
        lb = mono("fill 0.4", 18, BLUE_B).move_to([0, -0.95, 0])
        lc = mono("fill 1, stroke 0", 18, BLUE_B).move_to([4.2, -0.95, 0])

        self.play(Create(a), run_time=0.7)
        self.play(FadeIn(la), run_time=0.3)
        c0 = cap("Square(stroke_width=7, color=BLUE)",
                 "fill_opacity 默认 0，只剩一圈描边")
        self.play(FadeIn(c0), run_time=0.4)
        self.wait(1.6)

        self.play(Create(b), run_time=0.7)
        self.play(FadeIn(lb), run_time=0.3)
        c1 = cap("b.set_fill(BLUE, opacity=0.4)",
                 "只改填充，描边的粗细和颜色都不动", TEAL)
        self.play(FadeOut(c0), FadeIn(c1), run_time=0.4)
        self.wait(1.8)

        self.play(Create(c), run_time=0.7)
        self.play(FadeIn(lc), run_time=0.3)
        c2 = cap("c.set_stroke(width=0)",
                 "去掉描边，外形尺寸才等于标称的边长", TEAL)
        self.play(FadeOut(c1), FadeIn(c2), run_time=0.4)
        self.wait(1.8)

        self.play(b.animate.set_color(TEAL), run_time=0.9)
        c3 = cap("b.set_color(TEAL)", "描边填充一起换色，透明度保持 0.4", TEAL)
        self.play(FadeOut(c2), FadeIn(c3), run_time=0.4)
        self.wait(2.4)
