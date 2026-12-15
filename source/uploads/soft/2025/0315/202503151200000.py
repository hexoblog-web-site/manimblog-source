# -*- coding: utf-8 -*-
"""填充和描边是两套独立属性，可以只开一套。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class TwoLayers(Scene):
    def construct(self):
        title = cn("一个图形，两层外观", 26).to_edge(UP, buff=0.26)
        s1 = Square(side_length=2.2, color=WHITE).move_to(LEFT * 4)
        s2 = Square(side_length=2.2, color=WHITE).set_fill(YELLOW, 1).move_to(ORIGIN)
        s3 = (Square(side_length=2.2, color=WHITE).set_fill(BLUE, 0.55)
              .set_stroke(RED, 10).move_to(RIGHT * 4))
        self.play(FadeIn(title), *[Create(o) for o in (s1, s2, s3)], run_time=1.6)

        labs = VGroup(mono("stroke only", 18, GREY_B),
                      mono("fill only", 18, GREY_B),
                      mono("both", 18, GREY_B))
        for lab, o in zip(labs, (s1, s2, s3)):
            lab.next_to(o, DOWN, buff=0.34)
        self.play(FadeIn(labs), run_time=0.5)

        c1 = cap("Square()", "默认只有描边：fill_opacity 是 0")
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(1.4)

        c2 = cap("set_fill(YELLOW, 1)", "填上一层，描边还在，只是同色看不出来")
        self.play(FadeOut(c1), FadeIn(c2), run_time=0.3)
        self.play(Indicate(s2, scale_factor=1.06), run_time=1.2)
        self.wait(0.6)

        c3 = cap("set_stroke(RED, 10)", "两层各改各的，互不影响")
        self.play(FadeOut(c2), FadeIn(c3), run_time=0.3)
        self.play(Indicate(s3, scale_factor=1.06), run_time=1.2)
        self.wait(1.4)
