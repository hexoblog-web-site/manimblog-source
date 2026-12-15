# -*- coding: utf-8 -*-
"""同样 4.6 秒，五条 rate_func 曲线并排走一遍。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"
AMBER = "#ffb02e"
MINT = "#5ee0b0"
BLUE2 = "#4aa8ff"
CORAL = "#ff7a5c"
VIOLET = "#b48cff"
GREY = "#3a4260"
BG = "#0d1018"


def head(cn, en):
    t = Text(cn, font=CN, font_size=27).to_edge(UP)
    s = Text(en, font=MONO, font_size=19, color=AMBER)
    s.next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font=CN, font_size=20, color=AMBER).to_edge(DOWN)


class RateFuncCurves(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(head("同样 4.6 秒，五种走法",
                      "rate_func: linear / smooth / rush_into / rush_from"))

        rows = [
            (2.24, linear, "linear", "匀速", BLUE2),
            (1.10, smooth, "smooth", "两头慢", AMBER),
            (-0.04, rush_into, "rush_into", "先慢后快", MINT),
            (-1.18, rush_from, "rush_from", "先快后慢", CORAL),
            (-2.32, there_and_back, "there_and_back", "去而复返", VIOLET),
        ]
        px, pw, ph = -4.50, 1.40, 0.90
        tx0, tx1 = -2.35, 4.25

        curves, riders, tracks = [], [], []
        for y, func, name, gloss, color in rows:
            py = y - 0.40
            axes = VGroup(
                Line([px, py, 0], [px + pw, py, 0]),
                Line([px, py, 0], [px, py + ph, 0]),
            )
            axes.set_stroke(GREY, 1.8)
            curve = ParametricFunction(
                lambda t, f=func: np.array([px + t * pw, py + f(t) * ph, 0]),
                t_range=[0, 1, 0.004], color=color, stroke_width=3.4)
            curves.append(curve)

            track = Line([tx0, y, 0], [tx1, y, 0])
            track.set_stroke(GREY, 2.0)
            ticks = VGroup(*[
                Line([tx0 + k * (tx1 - tx0) / 2, y - 0.10, 0],
                     [tx0 + k * (tx1 - tx0) / 2, y + 0.10, 0])
                for k in range(3)])
            ticks.set_stroke("#5a6382", 1.6, opacity=0.7)
            tracks += [track, ticks]

            lab = Text(name, font=MONO, font_size=16, color=color)
            lab.move_to([-5.92, y + 0.20, 0])
            sub = Text(gloss, font=CN, font_size=15, color="#9aa3c6")
            sub.move_to([-5.92, y - 0.22, 0])
            self.add(axes, track, ticks, lab, sub)

        self.play(*[Create(c) for c in curves], run_time=1.4)
        self.wait(0.3)

        alpha = ValueTracker(0.0)
        for y, func, name, gloss, color in rows:
            py = y - 0.42
            cdot = always_redraw(
                lambda f=func, py=py, c=color: Dot(
                    [px + alpha.get_value() * pw,
                     py + f(alpha.get_value()) * ph, 0],
                    radius=0.075, color=WHITE))
            rdot = always_redraw(
                lambda f=func, y=y, c=color: Dot(
                    [tx0 + f(alpha.get_value()) * (tx1 - tx0), y, 0],
                    radius=0.125, color=c))
            riders += [cdot, rdot]
        self.add(*riders)

        # 五条曲线共用一条 0 → 1 的进度轴，快慢差别全部来自 rate_func
        self.play(alpha.animate.set_value(1.0), run_time=4.6,
                  rate_func=linear)
        self.play(FadeIn(foot("run_time 全一样，走到哪一格由曲线说了算")),
                  run_time=0.4)
        self.wait(1.4)
