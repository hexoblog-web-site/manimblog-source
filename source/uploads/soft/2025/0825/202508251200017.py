# -*- coding: utf-8 -*-
"""颜色、层数、脉冲速度三个参数各自改变光晕。"""
from manim import *
import numpy as np

CN = "STLiti"
MONO = "Consolas"
CYAN = "#4aa8ff"
MINT = "#5ee0b0"
AMBER = "#ffc857"
DIM = "#8a93b0"
BG = "#0d1018"

WIDTHS5 = [8, 16, 26, 40, 56]
ALPHAS5 = [0.75, 0.38, 0.18, 0.08, 0.03]


def head(cn, en):
    t = Text(cn, font=CN, font_size=26).to_edge(UP, buff=0.35)
    s = Text(en, font=MONO, font_size=16, color=CYAN)
    s.next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font=CN, font_size=19, color=AMBER).to_edge(DOWN)


class GlowKnobs(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(head("三个旋钮：颜色、层数、脉冲速度",
                      "color · layer count · pulse speed"))

        rows = [
            (2.25, "#3d9bff", 5, 2.2, "blue · 5 layers · slow"),
            (0.40, "#ff8a5c", 5, 2.2, "orange · 5 layers · slow"),
            (-1.45, "#5ee0b0", 3, 5.5, "mint · 3 layers · fast"),
        ]
        tracker = ValueTracker(0.0)
        items = []
        for y, color, n, speed, lab in rows:
            core = Line([-3.4, y, 0], [3.4, y, 0])
            core.set_stroke(color="#ffffff", width=3.2, opacity=1.0)

            def make_glow(y=y, color=color, n=n, speed=speed):
                pulse = 0.20 + 0.80 * (
                    np.sin(tracker.get_value() * speed) + 1) / 2
                ws = np.linspace(8, 56, n)
                asc = np.linspace(0.75, 0.03, n)
                return VGroup(*[
                    Line([-3.4, y, 0], [3.4, y, 0]).set_stroke(
                        color=color, width=w, opacity=a * pulse)
                    for w, a in zip(ws, asc)
                ])

            glow = always_redraw(make_glow)
            self.add(glow, core)
            txt = Text(lab, font=MONO, font_size=14, color=DIM)
            txt.move_to([0, y - 0.60, 0])
            self.add(txt)
            items.append((glow, core))

        self.play(tracker.animate.set_value(6.0), run_time=5.0,
                  rate_func=linear)
        self.play(FadeIn(foot("颜色换 hue，层数换柔和度，速度换呼吸节奏")),
                  run_time=0.4)
        self.wait(0.8)
