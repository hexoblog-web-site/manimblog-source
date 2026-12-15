# -*- coding: utf-8 -*-
"""官方示例还原：水平括号配 get_text，斜向括号配 get_tex。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class BraceBasics(Scene):
    def construct(self):
        title = cn("官方示例：给一条线段加两种括号", 30).to_edge(
            UP, buff=0.3)
        self.play(FadeIn(title), run_time=0.5)
        dot = Dot([-2, -1, 0])
        dot2 = Dot([2, 1, 0])
        line = Line(dot.get_center(), dot2.get_center()).set_color(ORANGE)
        b1 = Brace(line)
        b1text = b1.get_text("Horizontal distance")
        normal = line.copy().rotate(PI / 2).get_unit_vector()
        b2 = Brace(line, direction=normal)
        b2text = b2.get_tex("x-x_1")
        self.play(*[FadeIn(o) for o in (line, dot, dot2)], run_time=0.8)
        c0 = cap("b1 = Brace(line)",
                 "direction 默认 DOWN，括号跨水平投影")
        self.play(FadeIn(c0), run_time=0.5)
        self.play(FadeIn(b1), FadeIn(b1text), run_time=0.9)
        self.wait(1.4)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("b2 = Brace(line, direction=normal)",
                 "rotate(PI/2) 得单位法向，括号跨斜线真长", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.play(FadeIn(b2), FadeIn(b2text), run_time=0.9)
        self.wait(1.6)
