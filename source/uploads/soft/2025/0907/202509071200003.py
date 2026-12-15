# -*- coding: utf-8 -*-
"""同一段位移，三种 run_time 并排跑，看节奏差异。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"
AMBER = "#ffb02e"
MINT = "#5ee0b0"
DIM = "#8a93b0"
BG = "#0d1018"


def head(cn, en):
    t = Text(cn, font=CN, font_size=27).to_edge(UP)
    s = Text(en, font=MONO, font_size=19, color=AMBER)
    s.next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font=CN, font_size=20, color=AMBER).to_edge(DOWN)


class RunTimeCompare(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(head("同一段位移，三种节奏",
                      "run_time = 0.5s / 1.5s / 3.0s"))

        rows = [(1.90, 0.5), (0.15, 1.5), (-1.60, 3.0)]
        x0, x1 = -3.75, 4.10
        x_end = x1 - 0.46
        movers = []
        for y, rt in rows:
            track = DashedVMobject(
                Line([x0, y, 0], [x1, y, 0], stroke_width=2, color="#39415c"),
                num_dashes=44)
            track.set_stroke(opacity=0.55)
            start = Line([x0, y - 0.30, 0], [x0, y + 0.30, 0])
            start.set_stroke(DIM, 2.0, opacity=0.5)
            flag = Line([x1, y - 0.30, 0], [x1, y + 0.30, 0])
            flag.set_stroke(MINT, 2.6)
            tip = Triangle(fill_color=MINT, fill_opacity=0.9, stroke_width=0)
            tip.scale(0.11).rotate(-PI / 2).move_to([x1 + 0.18, y, 0])
            box = Square(0.60, fill_color=AMBER, fill_opacity=0.92,
                         stroke_width=0)
            box.move_to([x0, y, 0])
            lab = Text("run_time = %.1fs" % rt, font=MONO, font_size=17,
                       color=AMBER)
            lab.move_to([-5.50, y, 0])
            self.add(track, start, flag, tip, lab, box)
            movers.append((box, rt))

        # 三行同时起跑，各按自己的 run_time 走完同样长的路
        self.play(*[box.animate(run_time=rt, rate_func=linear)
                    .shift(RIGHT * (x_end - x0)) for box, rt in movers])
        self.play(FadeIn(foot("终点是同一个，差别只在这段路花了多久")),
                  run_time=0.4)
        self.wait(1.6)
