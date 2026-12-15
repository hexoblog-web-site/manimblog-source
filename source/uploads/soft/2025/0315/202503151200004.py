# -*- coding: utf-8 -*-
"""family 决定改自己还是连子对象一起改。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class FamilyScope(Scene):
    def construct(self):
        title = cn("VGroup 上调用，改的是谁", 26).to_edge(UP, buff=0.26)
        g = VGroup(Square(side_length=2.0, color=WHITE),
                   Circle(radius=1.1, color=WHITE)).arrange(RIGHT, buff=1.6)
        g.move_to(UP * 0.2)
        self.play(FadeIn(title), Create(g), run_time=1.4)

        c1 = cap("g.set_fill(RED, 1, family=False)", "只写到容器自己身上，画面没变化")
        self.play(FadeIn(c1), run_time=0.4)
        self.play(g.animate.set_fill(RED, 1, family=False), run_time=1.2)
        self.wait(1.4)

        c2 = cap("g.set_fill(RED, 1)", "去掉 family=False，两个子对象一起填红")
        self.play(FadeOut(c1), FadeIn(c2), run_time=0.3)
        self.play(g.animate.set_fill(RED, 1), run_time=1.2)
        self.wait(1.2)

        c3 = cap("family=True", "这是默认值；只想改一个，就单独点名子对象")
        self.play(FadeOut(c2), FadeIn(c3), run_time=0.3)
        self.play(g[1].animate.set_fill(YELLOW, 1), run_time=1.0)
        self.wait(1.6)
