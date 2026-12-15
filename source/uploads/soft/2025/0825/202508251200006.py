# -*- coding: utf-8 -*-
"""ValueTracker 推动正弦脉冲，always_redraw 每帧重建光晕。"""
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


class GlowPulse(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(head("让光一呼一吸",
                      "ValueTracker + always_redraw"))

        tracker = ValueTracker(0.0)
        core = Line(LEFT * 3.6, RIGHT * 3.6, color="#cfe9ff")
        core.set_stroke(width=4.0, opacity=1.0)

        def make_glow():
            t = tracker.get_value()
            pulse = 0.20 + 0.80 * (np.sin(t * 2.2) + 1) / 2
            g = VGroup(*[
                core.copy().set_stroke(color="#3d9bff", width=w,
                                       opacity=a * pulse)
                for w, a in zip(WIDTHS, ALPHAS)
            ])
            return g

        glow = always_redraw(make_glow)
        self.add(glow, core)

        lab = Text("pulse = 0.2 + 0.8 × (sin(t) + 1) / 2", font=MONO,
                   font_size=17, color=MINT).move_to([0, -1.35, 0])
        self.add(lab)

        self.play(tracker.animate.set_value(6.0), run_time=5.0,
                  rate_func=linear)
        self.play(FadeIn(foot("t 由 ValueTracker 推动，每帧重建光晕层")),
                  run_time=0.4)
        self.wait(0.8)
