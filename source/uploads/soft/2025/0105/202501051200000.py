# -*- coding: utf-8 -*-
"""-s 的产物：一张 PNG，文件名里带 Manim 版本号。"""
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


class StillBasics(Scene):
    def construct(self):
        title = cn("-s 的产物：一张 PNG", 26).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        term = RoundedRectangle(width=10.2, height=0.86, corner_radius=0.12,
                                fill_color="#111827", fill_opacity=1,
                                stroke_color=GREY_D, stroke_width=1.6)
        term.shift(UP * 1.45)
        dots = VGroup(*[Dot(radius=0.065, color=c)
                        for c in (RED, YELLOW, GREEN)])
        dots.arrange(RIGHT, buff=0.13).move_to(term.get_left() + RIGHT * 0.34)
        cmd = mono("manim -ql -s demo.py DemoScene", 20, GREEN_C)
        cmd.next_to(dots, RIGHT, buff=0.34)
        self.play(FadeIn(term), FadeIn(dots), run_time=0.5)
        self.play(Write(cmd), run_time=1.0)

        arrow = Arrow(term.get_bottom() + DOWN * 0.08,
                      term.get_bottom() + DOWN * 0.72,
                      buff=0, color=YELLOW, stroke_width=4)
        self.play(GrowArrow(arrow), run_time=0.5)

        card = RoundedRectangle(width=10.2, height=1.5, corner_radius=0.12,
                                fill_color="#F6F9FE", fill_opacity=1,
                                stroke_color=BLUE_C, stroke_width=2)
        card.shift(DOWN * 0.72)
        d1 = mono("media/images/demo/", 19, GREY_B)
        d2 = mono("DemoScene_ManimCE_", 19, BLUE_C)
        d3 = mono("v0.22.1", 19, YELLOW)
        d4 = mono(".png", 19, BLUE_C)
        line2 = VGroup(d2, d3, d4).arrange(RIGHT, buff=0.04)
        path = VGroup(d1, line2).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
        path.next_to(card.get_left(), RIGHT, buff=0.46)
        self.play(FadeIn(card), run_time=0.4)
        self.play(FadeIn(d1), run_time=0.4)
        self.play(FadeIn(line2), run_time=0.6)

        c0 = cap("DemoScene_ManimCE_v0.22.1.png",
                 "文件名带版本号，换版本后旧图不会被覆盖", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.6)
