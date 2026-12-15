# -*- coding: utf-8 -*-
"""第三支：there_and_back 一趟来回；reverse_direction 掉头后 get_start 也换了。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ThereAndBackRun(Scene):
    def construct(self):
        title = cn("there_and_back：走到头再折回来", 26).to_edge(
            UP, buff=0.26)
        a = LEFT * 4 + UP * 0.5
        b = RIGHT * 4 + UP * 0.5
        line = Line(a, b, color=BLUE, stroke_width=5)
        la = cn("A", 26, BLUE).next_to(a, DOWN, buff=0.16)
        lb = cn("B", 26, BLUE).next_to(b, DOWN, buff=0.16)
        p = Dot(a, color=RED, radius=0.11)
        lp = cn("P", 26, RED).add_updater(
            lambda m: m.next_to(p, UP, buff=0.12))
        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(line), FadeIn(la, lb), run_time=1.0)
        self.add(p, lp)
        self.play(FadeIn(p), run_time=0.4)

        c0 = cap("rate_func=there_and_back",
                 "alpha 到 1 再折回 0，一次 play 完成往返")
        self.play(FadeIn(c0), run_time=0.4)
        self.wait(0.5)
        self.play(MoveAlongPath(p, line, rate_func=there_and_back),
                  run_time=4.6)
        self.wait(0.4)
        self.play(FadeOut(c0), run_time=0.3)

        c1 = cap("line.reverse_direction()",
                 "原地反转点序，get_start 与 get_end 互换")
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(0.6)
        line.reverse_direction()
        mark = always_redraw(
            lambda: Dot(line.get_start(), color=GREEN, radius=0.09))
        tag = cn("起点", 22, GREEN).next_to(b, UP, buff=0.55).shift(
            RIGHT * 0.32)
        self.play(FadeIn(mark, tag), run_time=0.5)
        self.wait(1.0)
        self.play(MoveAlongPath(p, line), run_time=2.6)
        self.wait(0.8)
        self.play(FadeOut(c1), run_time=0.3)

        c2 = cap("same line, reversed points",
                 "反向不必新建 Line，改点序就行", TEAL_C)
        self.play(FadeIn(c2), run_time=0.4)
        self.wait(1.4)
