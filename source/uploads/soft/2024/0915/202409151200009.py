# -*- coding: utf-8 -*-
"""第二支：同一条线两行跑，linear 与 smooth（默认）在同一时刻的位置对比。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class RateFuncCompare(Scene):
    def construct(self):
        title = cn("linear 与 smooth：同一时刻差多少", 26).to_edge(
            UP, buff=0.26)
        y1, y2 = 1.55, -0.55
        l1 = Line([-5, y1, 0], [5, y1, 0], color=TEAL, stroke_width=4)
        l2 = Line([-5, y2, 0], [5, y2, 0], color=ORANGE, stroke_width=4)
        t1 = mono("linear", 21, TEAL).next_to(l1, UP, buff=0.22)
        t2 = mono("smooth  (default)", 21, ORANGE).next_to(l2, UP, buff=0.22)
        ticks = VGroup()
        for y in (y1, y2):
            ticks.add(Line([-2.5, y - 0.22, 0], [-2.5, y + 0.22, 0],
                           color=GREY_B, stroke_width=2))
            ticks.add(Text("0.25", font="Consolas", font_size=15,
                           color=GREY_B).next_to([-2.5, y - 0.3, 0], DOWN,
                                                 buff=0.05))
        guide = DashedLine([-2.5, y1 + 0.42, 0], [-2.5, y2 - 0.42, 0],
                           color=GREY_B, stroke_width=2)
        d1 = Dot(l1.get_start(), color=TEAL, radius=0.11)
        d2 = Dot(l2.get_start(), color=ORANGE, radius=0.11)
        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(l1), Create(l2), FadeIn(t1, t2), run_time=1.0)
        self.play(FadeIn(ticks, guide), run_time=0.5)
        self.add(d1, d2)
        self.play(FadeIn(d1, d2), run_time=0.4)

        c0 = cap("run_time=5, same line",
                 "过了 0.25 刻度线的时间差得很远")
        self.play(FadeIn(c0), run_time=0.4)
        self.wait(0.6)
        self.play(
            MoveAlongPath(d1, l1, rate_func=linear),
            MoveAlongPath(d2, l2, rate_func=smooth),
            run_time=5.0,
        )
        self.wait(0.5)
        self.play(FadeOut(c0), run_time=0.3)

        c1 = cap("smooth(0.1)=0.0114   linear(0.1)=0.1",
                 "默认值不是匀速，源码里写的是 smooth", ORANGE)
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(2.0)
