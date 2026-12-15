# -*- coding: utf-8 -*-
"""aligned_edge 决定拿对象的哪个关键点去对目标点。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class AlignedEdge(Scene):
    def construct(self):
        title = cn("aligned_edge 决定哪个点去对", 26).to_edge(UP, buff=0.3)
        target = RIGHT * 1.4 + UP * 0.3
        cross = VGroup(
            Line(target + LEFT * 0.48, target + RIGHT * 0.48, color=RED),
            Line(target + DOWN * 0.48, target + UP * 0.48, color=RED),
        )
        self.play(FadeIn(title), FadeIn(cross), run_time=0.8)

        c1s = Circle(radius=0.62, color=YELLOW, fill_opacity=0.18)
        c1s.move_to(LEFT * 3.4)
        c1 = cap("move_to(p, aligned_edge=ORIGIN)", "圆心落到红点上")
        self.play(FadeIn(c1), Create(c1s), run_time=0.9)
        self.play(c1s.animate.move_to(target, aligned_edge=ORIGIN), run_time=1.3)
        t1 = mono("ORIGIN", 19, YELLOW).next_to(c1s, LEFT, buff=0.24)
        self.play(FadeIn(t1), run_time=0.3)
        self.wait(0.9)

        c2s = Circle(radius=0.62, color=TEAL, fill_opacity=0.18).move_to(LEFT * 3.4)
        c2 = cap("move_to(p, aligned_edge=LEFT)", "改成左边缘贴红点，整体右移一个半径")
        self.play(FadeOut(c1), FadeOut(c1s), FadeOut(t1), FadeIn(c2), run_time=0.4)
        self.play(Create(c2s), run_time=0.7)
        self.play(c2s.animate.move_to(target, aligned_edge=LEFT), run_time=1.3)
        t2 = mono("LEFT", 19, TEAL).next_to(c2s, RIGHT, buff=0.24)
        self.play(FadeIn(t2), run_time=0.3)
        self.wait(0.9)

        c3s = Circle(radius=0.62, color=ORANGE, fill_opacity=0.18).move_to(LEFT * 3.4)
        c3 = cap("move_to(p, aligned_edge=UR)", "换成右上角，两个方向同时偏")
        self.play(FadeOut(c2), FadeOut(c2s), FadeOut(t2), FadeIn(c3), run_time=0.4)
        self.play(Create(c3s), run_time=0.7)
        self.play(c3s.animate.move_to(target, aligned_edge=UR), run_time=1.3)
        t3 = mono("UR", 19, ORANGE).next_to(c3s, RIGHT, buff=0.24)
        self.play(FadeIn(t3), run_time=0.3)
        self.wait(1.2)
