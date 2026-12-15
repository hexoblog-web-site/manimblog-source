# -*- coding: utf-8 -*-
"""buff 可传 (x, y) 二元组，横向纵向分别控制；corner_radius 做圆角。"""
import os
os.environ["PATH"] = os.pathsep.join([
    "D:/manim-tools/TinyTeX/TinyTeX/bin/windows", os.environ.get("PATH", "")])
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class BuffCorner(Scene):
    def construct(self):
        title = cn("buff 二元组与圆角", 26).to_edge(UP, buff=0.26)
        tex = MathTex("a^2+b^2=c^2").scale(1.3)
        self.play(FadeIn(title), run_time=0.6)
        self.play(Write(tex), run_time=1.0)

        box1 = SurroundingRectangle(tex, buff=(0.15, 0.5),
                                    color=BLUE_C, stroke_width=3)
        self.play(Create(box1), run_time=0.8)
        c0 = cap("buff = (0.15, 0.5)",
                 "横向加 0.15、纵向加 0.5，框变扁高", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.4)
        self.play(FadeOut(c0), run_time=0.3)

        box2 = SurroundingRectangle(tex, buff=0.2, corner_radius=0.25,
                                    color=ORANGE, stroke_width=3)
        self.play(Transform(box1, box2), run_time=1.0)
        c1 = cap("corner_radius = 0.25",
                 "框角变圆，默认 0 是直角", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.8)
