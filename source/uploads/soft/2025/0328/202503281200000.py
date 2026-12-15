# -*- coding: utf-8 -*-
"""t_range 的两元与三元写法，步长决定采样点数。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class RangeStep(Scene):
    def construct(self):
        title = cn("同一个圆，三种步长写法", 26).to_edge(UP, buff=0.26)

        def circle(t):
            return np.array([np.cos(t), np.sin(t), 0.0])

        specs = [
            ("t_range=(0, TAU, TAU/12)", "13 个采样点", ORANGE, TAU / 12),
            ("t_range=(0, TAU, 0.1)", "63 个采样点", YELLOW, 0.1),
            ("t_range=(0, TAU)", "不写步长，按 0.01 走", TEAL, None),
        ]
        rows = VGroup()
        for i, (code, note, col, step) in enumerate(specs):
            y = 1.45 - i * 1.55
            tr = (0, TAU) if step is None else (0, TAU, step)
            curve = ParametricFunction(circle, t_range=tr,
                                       use_smoothing=False, color=col,
                                       stroke_width=3)
            curve.scale(1.05).shift(LEFT * 2.5 + UP * y)
            lab = VGroup(mono(code, 18, col), cn(note, 16, col)).arrange(
                DOWN, buff=0.06).move_to(RIGHT * 2.6 + UP * y)
            rows.add(VGroup(curve, lab))
        self.play(FadeIn(title), run_time=0.6)
        for row in rows:
            self.play(Create(row[0]), FadeIn(row[1]), run_time=1.4)

        c0 = cap("len(curve.points) ~ 4 * samples",
                 "三次贝塞尔：一个采样点存成四个点", YELLOW)
        self.play(FadeIn(c0), run_time=0.6)
        self.wait(1.0)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("t_range=(0, TAU) -> t_step=0.01",
                 "两元写法在内部被补成三元", TEAL)
        self.play(FadeIn(c1), run_time=0.6)
        self.wait(1.1)
        self.play(FadeOut(c1), FadeOut(title), run_time=0.5)
