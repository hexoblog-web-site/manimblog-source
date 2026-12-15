# -*- coding: utf-8 -*-
"""become 会连样式一起覆盖，颜色每帧被还原。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class BecomeStyle(Scene):
    def construct(self):
        title = cn("become 会把颜色一起换掉", 26).to_edge(UP, buff=0.26)
        o = LEFT * 3.0 + DOWN * 2.2
        l1 = Line(o, o + RIGHT * 6.0, color=BLUE_B, stroke_width=4)
        k = ValueTracker(40.0)
        self.play(FadeIn(title), Create(l1), run_time=1.0)
        l2 = always_redraw(lambda: Line(
            o, o + 3.8 * np.array([np.cos(k.get_value() * DEGREES),
                                   np.sin(k.get_value() * DEGREES), 0]),
            color=TEAL, stroke_width=4))
        self.play(FadeIn(l2), run_time=0.8)

        arc = Angle(l1, l2, radius=1.1, color=YELLOW, stroke_width=5)
        arc.add_updater(lambda m: m.become(
            Angle(l1, l2, radius=1.1, color=YELLOW, stroke_width=5)))
        self.play(Create(arc), run_time=1.0)

        c1 = cap("become(Angle(...))", "每帧整体替换，位置对，但样式也一起被替换")
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(0.8)

        c2 = cap("arc.set_color(RED)", "改成红色，只维持一帧，下一帧又被打回黄色")
        self.play(FadeOut(c1), FadeIn(c2), run_time=0.3)
        self.play(arc.animate.set_color(RED), run_time=0.6)
        self.wait(1.4)

        c3 = cap("always_redraw(..., color=RED)", "想稳住样式，就把颜色交给重建函数")
        self.play(FadeOut(c2), FadeOut(arc), run_time=0.4)
        arc2 = always_redraw(lambda: Angle(l1, l2, radius=1.1, color=RED,
                                           stroke_width=5))
        self.play(FadeIn(c3), Create(arc2), run_time=1.0)
        self.wait(1.2)

        c4 = cap("k.animate.set_value(110)", "动起来看：红色一直在，弧也一直跟着")
        self.play(FadeOut(c3), FadeIn(c4), run_time=0.3)
        self.play(k.animate.set_value(110), run_time=2.4, rate_func=smooth)
        self.wait(1.4)
