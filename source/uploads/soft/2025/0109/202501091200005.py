# -*- coding: utf-8 -*-
"""Replace vs Transform：用场景真实状态证明源对象的去留。"""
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


class TransformCompare(Scene):
    def construct(self):
        title = cn("框的迁移：Replace 与 Transform", 26).to_edge(
            UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        axis = DashedLine(UP * 2.6, DOWN * 2.4, color=GREY_D, stroke_width=1.4)
        self.play(Create(axis), run_time=0.4)

        # 左：ReplacementTransform —— clean_up 时 scene.replace 换掉源
        la = mono("ReplacementTransform", 16, YELLOW).shift(
            LEFT * 3.2 + UP * 2.65)
        a1 = Square(side_length=0.75, color=YELLOW, stroke_width=3).shift(
            LEFT * 3.2 + UP * 1.75)
        a2 = Square(side_length=1.3, color=TEAL_C, stroke_width=3,
                    fill_opacity=0.14).shift(LEFT * 3.2 + DOWN * 0.3)
        self.play(Create(a1), FadeIn(la), run_time=0.7)
        self.play(ReplacementTransform(a1, a2), run_time=1.1)

        s_a1 = mono("a1 in scene: %s" % (a1 in self.mobjects), 15, RED).shift(
            LEFT * 3.2 + DOWN * 1.6)
        s_a2 = mono("a2 in scene: %s" % (a2 in self.mobjects), 15, GREEN).shift(
            LEFT * 3.2 + DOWN * 2.05)
        self.play(FadeIn(s_a1), FadeIn(s_a2), run_time=0.5)

        # 右：Transform —— 不改 scene 列表，源本体被原地改写
        lb = mono("Transform", 16, ORANGE).shift(RIGHT * 3.2 + UP * 2.65)
        b1 = Square(side_length=0.75, color=ORANGE, stroke_width=3).shift(
            RIGHT * 3.2 + UP * 1.75)
        b2 = Square(side_length=1.3, color=BLUE_C, stroke_width=3,
                    fill_opacity=0.14).shift(RIGHT * 3.2 + DOWN * 0.3)
        self.play(Create(b1), FadeIn(lb), run_time=0.7)
        self.play(Transform(b1, b2), run_time=1.1)

        s_b1 = mono("b1 in scene: %s" % (b1 in self.mobjects), 15, GREEN).shift(
            RIGHT * 3.2 + DOWN * 1.6)
        s_b2 = mono("b2 in scene: %s" % (b2 in self.mobjects), 15, RED).shift(
            RIGHT * 3.2 + DOWN * 2.05)
        self.play(FadeIn(s_b1), FadeIn(s_b2), run_time=0.5)

        c0 = cap("Replace: a1 removed / Transform: b1 rewritten",
                 "左框换成了新对象，右框还是原来那个，只是形状变了", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
