# -*- coding: utf-8 -*-
"""direction 决定括号跨的是投影宽度还是线段真长。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class DirectionCompare(Scene):
    def construct(self):
        title = cn("direction 决定括号跨哪段长度", 30).to_edge(
            UP, buff=0.3)
        self.play(FadeIn(title), run_time=0.5)
        base = Line([-2, -1, 0], [2, 1, 0]).set_color(ORANGE)
        left = base.copy().shift(LEFT * 2.8 + UP * 0.5)
        right = base.copy().shift(RIGHT * 2.8 + UP * 0.5)
        normal = base.copy().rotate(PI / 2).get_unit_vector()
        b_down = Brace(left, direction=DOWN)
        b_norm = Brace(right, direction=normal)
        t_down = b_down.get_tex("4.0")
        t_norm = b_norm.get_tex("\\sqrt{20}")
        self.play(FadeIn(left), FadeIn(right), run_time=0.8)
        c0 = cap("Brace(line, direction=DOWN)",
                 "跨水平投影 4.0，不是斜线真长")
        self.play(FadeIn(c0), run_time=0.5)
        self.play(FadeIn(b_down), FadeIn(t_down), run_time=0.8)
        self.wait(1.3)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("direction = unit normal vector",
                 "跨斜线真长 sqrt(20) ≈ 4.4721", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.play(FadeIn(b_norm), FadeIn(t_norm), run_time=0.8)
        self.wait(1.5)
