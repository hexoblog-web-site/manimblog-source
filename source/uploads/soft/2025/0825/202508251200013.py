# -*- coding: utf-8 -*-
"""同一套发光层套在直线、圆环与心形上。"""
from manim import *
import numpy as np

CN = "STLiti"
MONO = "Consolas"
CYAN = "#4aa8ff"
MINT = "#5ee0b0"
AMBER = "#ffc857"
DIM = "#8a93b0"
BG = "#0d1018"

WIDTHS = [8, 16, 26, 40, 56]
ALPHAS = [0.75, 0.38, 0.18, 0.08, 0.03]


def head(cn, en):
    t = Text(cn, font=CN, font_size=26).to_edge(UP, buff=0.35)
    s = Text(en, font=MONO, font_size=16, color=CYAN)
    s.next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font=CN, font_size=19, color=AMBER).to_edge(DOWN)


def heart_points():
    pts = []
    for i in range(80):
        t = TAU * i / 80
        x = 16 * np.sin(t) ** 3
        y = 13 * np.cos(t) - 5 * np.cos(2*t) - 2 * np.cos(3*t) - np.cos(4*t)
        pts.append(np.array([x / 6.0, y / 6.0, 0]))
    return pts


class GlowShapes(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(head("换个形状，光晕照样贴着走",
                      "line  →  circle  →  heart"))

        tracker = ValueTracker(0.0)
        line = Line(LEFT * 3.2, RIGHT * 3.2)
        circle = Circle(radius=1.7)
        heart = VMobject().set_points_smoothly(heart_points())

        def shape_at(t):
            if t < 1.0:
                return line
            if t < 2.0:
                return circle
            return heart

        def make_core():
            return shape_at(tracker.get_value()).copy().set_stroke(
                color="#d5ecff", width=3.5, opacity=1.0)

        def make_glow():
            base = shape_at(tracker.get_value())
            pulse = 0.35 + 0.65 * (np.sin(tracker.get_value() * 4) + 1) / 2
            g = VGroup(*[
                base.copy().set_stroke(color="#3d9bff", width=w,
                                       opacity=a * pulse)
                for w, a in zip(WIDTHS, ALPHAS)
            ])
            return g

        core = always_redraw(make_core)
        glow = always_redraw(make_glow)
        self.add(glow, core)

        lab = Text("直线", font=CN, font_size=18, color=MINT)
        lab.move_to([-4.6, -2.4, 0])
        self.add(lab)

        self.play(tracker.animate.set_value(1.0), run_time=0.8,
                  rate_func=linear)
        lab2 = Text("圆环", font=CN, font_size=18, color=MINT)
        lab2.move_to([-4.6, -2.4, 0])
        self.play(Transform(lab, lab2), run_time=0.3)
        self.play(tracker.animate.set_value(2.0), run_time=0.8,
                  rate_func=linear)

        lab3 = Text("心形", font=CN, font_size=18, color=MINT)
        lab3.move_to([-4.6, -2.4, 0])
        self.play(Transform(lab, lab3), run_time=0.3)
        self.play(tracker.animate.set_value(3.4), run_time=1.0,
                  rate_func=linear)
        self.play(FadeIn(foot("光晕层跟着任意 VMobject 的点集走")),
                  run_time=0.4)
        self.wait(1.0)
