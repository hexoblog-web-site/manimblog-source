# -*- coding: utf-8 -*-
"""五个点、三种 lag_ratio，看总时长怎么变。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"
AMBER = "#ffb02e"
MINT = "#5ee0b0"
BLUE2 = "#4aa8ff"
GREY = "#3a4260"
DIM = "#8a93c6"
BG = "#0d1018"


def head(cn, en):
    t = Text(cn, font=CN, font_size=27).to_edge(UP)
    s = Text(en, font=MONO, font_size=19, color=AMBER)
    s.next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font=CN, font_size=20, color=AMBER).to_edge(DOWN)


class LagRatioStagger(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(head("五个点，三种错峰",
                      "lag_ratio = 0.0 / 0.5 / 1.0"))

        rows = [(1.85, 0.0, 0.8, AMBER), (0.15, 0.5, 2.4, MINT),
                (-1.55, 1.0, 4.0, BLUE2)]
        groups = []
        for y, lag, total, color in rows:
            dots = VGroup(*[
                Dot([-2.05 + 0.86 * i, y, 0], radius=0.17, color=color)
                for i in range(5)])
            base = Line([-2.42, y - 0.44, 0], [1.86, y - 0.44, 0])
            base.set_stroke(GREY, 1.4, opacity=0.7)

            lab = Text("lag_ratio = %.1f" % lag, font=MONO, font_size=16,
                       color=color)
            lab.move_to([-5.55, y + 0.16, 0])
            cn = Text("总时长", font=CN, font_size=14, color=DIM)
            en = Text("%.1fs" % total, font=MONO, font_size=14, color=DIM)
            dur = VGroup(cn, en).arrange(RIGHT, buff=0.10, aligned_edge=DOWN)
            dur.move_to([-5.55, y - 0.22, 0])

            self.add(base, dots, lab, dur)
            groups.append(AnimationGroup(
                *[FadeIn(d, shift=UP * 0.45, run_time=0.8) for d in dots],
                lag_ratio=lag))

        # 三行同时开始；行内错峰越厉害，这一行收得越晚
        self.play(*groups)
        self.play(FadeIn(foot("错峰只改变谁先谁后，不改变每一下的 0.8 秒")),
                  run_time=0.4)
        self.wait(1.4)
