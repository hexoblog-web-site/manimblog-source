# -*- coding: utf-8 -*-
"""弧线上的括号跨的是包围盒投影（直径），不是弧长。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ArcBraceTip(Scene):
    def construct(self):
        title = cn("弧线括号：跨弦不跨弧", 30).to_edge(UP, buff=0.3)
        self.play(FadeIn(title), run_time=0.5)
        arc = Arc(radius=2, start_angle=0, angle=PI).set_color(ORANGE)
        arc.shift(UP * 0.8)
        brace = Brace(arc, direction=DOWN)
        chord_lab = brace.get_tex("4.0")
        arc_lab = cn("弧长 6.28", 22, YELLOW).next_to(arc, UP, buff=0.25)
        self.play(FadeIn(arc), run_time=0.8)
        c0 = cap("Brace(arc, direction=DOWN)",
                 "宽 4.0 = 直径（弦），不是弧长 6.28")
        self.play(FadeIn(c0), run_time=0.5)
        self.play(FadeIn(brace), FadeIn(chord_lab),
                  FadeIn(arc_lab), run_time=0.9)
        self.wait(1.5)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("target_width = right[0] - left[0]",
                 "旋转目标后取包围盒 x 跨度，不看弧长", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.6)
