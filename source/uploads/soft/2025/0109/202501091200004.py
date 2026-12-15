# -*- coding: utf-8 -*-
"""官方 MovingFrameBox：框从第二项 ReplacementTransform 到第四项。"""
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


class MovingFrameBox(Scene):
    def construct(self):
        title = cn("逐项框选：框从第二项移到第四项", 26).to_edge(
            UP, buff=0.26)
        text = MathTex("\\frac{d}{dx}f(x)g(x)=", "f(x)\\frac{d}{dx}g(x)",
                       "+", "g(x)\\frac{d}{dx}f(x)")
        text.scale(0.9)
        self.play(FadeIn(title), run_time=0.6)
        self.play(Write(text), run_time=1.2)

        framebox1 = SurroundingRectangle(text[1], buff=0.1)
        framebox2 = SurroundingRectangle(text[3], buff=0.1)
        c0 = cap("SurroundingRectangle(text[1])",
                 "先框住第二项，停一下让读者看清", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.play(Create(framebox1), run_time=0.7)
        self.wait(1.2)
        self.play(FadeOut(c0), run_time=0.3)

        c1 = cap("ReplacementTransform(box1, box2)",
                 "框平滑变形移动到第四项，原框被替换", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.play(ReplacementTransform(framebox1, framebox2), run_time=1.2)
        self.wait(1.8)
