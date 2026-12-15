# -*- coding: utf-8 -*-
"""SurroundingRectangle 可同时框多个对象：Group 包住所有 mobject 再量尺寸。"""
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


class BoxMultiple(Scene):
    def construct(self):
        title = cn("一个框圈住多项", 26).to_edge(UP, buff=0.26)
        tex = MathTex("a", "+", "b", "=", "c").scale(1.3)
        self.play(FadeIn(title), run_time=0.6)
        self.play(Write(tex), run_time=1.2)

        box = SurroundingRectangle(VGroup(tex[0], tex[1], tex[2]),
                                   buff=0.15, color=YELLOW, stroke_width=3)
        self.play(Create(box), run_time=0.8)
        c0 = cap("SurroundingRectangle(tex[0], tex[1], tex[2])",
                 "多个参数一起传，Group 包住后统一量尺寸", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.6)
        self.play(FadeOut(c0), run_time=0.3)

        box2 = SurroundingRectangle(tex, buff=0.15, color=TEAL_C,
                                    stroke_width=3)
        self.play(Transform(box, box2), run_time=1.0)
        c1 = cap("SurroundingRectangle(tex)",
                 "传整个 MathTex 就框住整条公式", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.8)
