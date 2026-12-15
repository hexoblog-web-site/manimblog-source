# -*- coding: utf-8 -*-
"""become 整条替换：对比直接追加会怎样。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class BecomeReplace(Scene):
    def construct(self):
        title = cn("每帧重建一条，再整条替换", 26).to_edge(UP, buff=0.26)
        tracker = ValueTracker(0.0)
        dot = always_redraw(lambda: Dot(
            np.array([-3.2 + 6.4 * tracker.get_value(),
                      1.4 * np.sin(2 * PI * tracker.get_value()), 0]),
            color=YELLOW, radius=0.09))

        corners = []
        path = VMobject(color=TEAL, stroke_width=3)

        def update_path(m):
            p = dot.get_center()
            if not corners or np.linalg.norm(corners[-1] - p) > 0.06:
                corners.append(p)
                fresh = VMobject(color=TEAL, stroke_width=3)
                fresh.set_points_as_corners(corners)
                m.become(fresh)

        path.add_updater(update_path)
        self.add(path, dot)
        self.play(FadeIn(title), run_time=0.6)
        self.play(tracker.animate.set_value(1.0), run_time=4.5, rate_func=linear)
        self.wait(0.5)
        c0 = cap("fresh.set_points_as_corners(corners)",
                 "新对象一次建好全部拐角，再整条覆盖", TEAL)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("m.become(fresh)",
                 "连同颜色、线宽一起替换，不是只改点", YELLOW)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c1), FadeOut(title), run_time=0.5)
