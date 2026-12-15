# -*- coding: utf-8 -*-
"""Underline：宽度自动跟随对象，buff 管下间距，颜色走 Line 的 color。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 20, color), cn(text, 18, color)).arrange(
        DOWN, buff=0.10).to_edge(DOWN, buff=0.30)


class UnderlineDemo(Scene):
    def construct(self):
        title = cn("Underline：一条贴着对象的下划线", 30)
        title.to_edge(UP, buff=0.35)
        self.play(FadeIn(title), run_time=0.6)

        t1 = Text("Manim", font="Consolas", font_size=60, color=WHITE)
        t2 = cn("形状匹配", 48)
        sq = Square(side_length=0.95, color=WHITE, stroke_width=5)
        row = VGroup(t1, t2, sq).arrange(RIGHT, buff=1.8, aligned_edge=DOWN)
        row.move_to(UP * 0.55)
        self.play(FadeIn(row), run_time=0.9)

        us = VGroup(Underline(t1, color=GREEN), Underline(t2, color=BLUE),
                    Underline(sq, color=ORANGE))
        self.play(Create(us), run_time=1.2)
        c0 = cap("Underline(t1, color=GREEN)",
                 "宽度自动 match 对象，文字和图形通吃", GREEN)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c0), FadeOut(row), FadeOut(us), run_time=0.5)

        m = Text("Manim", font="Consolas", font_size=64, color=WHITE)
        m.move_to(UP * 1.0)
        ua = Underline(m, color=YELLOW)
        ub = Underline(m, color=RED, buff=0.55)
        self.play(FadeIn(m), run_time=0.8)
        self.play(Create(ua), run_time=0.7)
        self.play(Create(ub), run_time=0.7)
        c1 = cap("buff=0.1  vs  buff=0.55",
                 "buff 是下划线与对象底边的间距，默认 0.1", RED)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c1), FadeOut(m), FadeOut(ua), FadeOut(ub),
                  run_time=0.5)

        f = Text("a^2 + b^2 = c^2", font="Consolas", font_size=56,
                 color=WHITE)
        f.move_to(UP * 0.9)
        uf = Underline(f, color=ORANGE, stroke_width=10, buff=0.22)
        self.play(FadeIn(f), run_time=0.8)
        self.play(Create(uf), run_time=0.9)
        c2 = cap("Underline(f, stroke_width=10)",
                 "线宽也能调，公式串照样能压一条粗线", ORANGE)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(1.9)
