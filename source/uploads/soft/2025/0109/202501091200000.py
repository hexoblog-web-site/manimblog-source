# -*- coding: utf-8 -*-
"""MathTex 逗号分项，text[1] 单独取一项；SurroundingRectangle 框住它。"""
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


class TexParts(Scene):
    def construct(self):
        title = cn("MathTex 逗号分项，逐项可取", 26).to_edge(UP, buff=0.26)
        tex = MathTex("\\frac{d}{dx}f(x)g(x)=", "f(x)\\frac{d}{dx}g(x)",
                      "+", "g(x)\\frac{d}{dx}f(x)")
        tex.scale(0.9)
        self.play(FadeIn(title), run_time=0.6)
        self.play(Write(tex), run_time=1.4)

        c0 = cap("MathTex(s1, s2, s3, s4)",
                 "逗号分四项，下标 text[1] 取第二项", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c0), run_time=0.3)

        # 逐项高亮
        for i, col in [(0, BLUE_C), (1, YELLOW), (3, TEAL_C)]:
            part = tex[i]
            self.play(part.animate.set_color(col), run_time=0.4)
        c1 = cap("tex[0] / tex[1] / tex[3]",
                 "每一项都能单独设色，互不影响", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(2.0)
