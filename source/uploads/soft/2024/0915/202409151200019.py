# -*- coding: utf-8 -*-
"""第五支：for i in range(3) 连跑三趟，there_and_back 保证每趟都回原位。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class LoopThreeTimes(Scene):
    def construct(self):
        title = cn("for 循环：来回跑三趟", 26).to_edge(UP, buff=0.26)
        a = LEFT * 3.9 + DOWN * 0.2
        b = RIGHT * 3.9 + DOWN * 0.2
        line = Line(a, b, color=BLUE, stroke_width=5)
        la = cn("A", 24, BLUE).next_to(a, DOWN, buff=0.4)
        lb = cn("B", 24, BLUE).next_to(b, DOWN, buff=0.4)
        p = Dot(a, color=RED, radius=0.12)
        lp = cn("P", 24, RED).add_updater(
            lambda m: m.next_to(p, UP, buff=0.12))
        counter = cn("第 1 趟", 24, YELLOW).to_corner(UL, buff=0.62)
        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(line), FadeIn(la, lb), run_time=1.0)
        self.add(p, lp)
        self.play(FadeIn(p), FadeIn(counter), run_time=0.5)

        c0 = cap("for i in range(3):",
                 "循环体里只放一条 MoveAlongPath")
        self.play(FadeIn(c0), run_time=0.4)
        self.wait(0.8)

        for i in range(3):
            if i > 0:
                nxt = cn("第 %d 趟" % (i + 1), 24, YELLOW).to_corner(
                    UL, buff=0.62)
                self.play(ReplacementTransform(counter, nxt), run_time=0.25)
                counter = nxt
            self.play(MoveAlongPath(p, line, rate_func=there_and_back),
                      run_time=2.6)
        self.wait(0.5)
        self.play(FadeOut(c0), run_time=0.3)

        c1 = cap("alpha: 0 -> 1 -> 0",
                 "每趟都收在起点 A，循环不用手动复位", TEAL_C)
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(2.0)
