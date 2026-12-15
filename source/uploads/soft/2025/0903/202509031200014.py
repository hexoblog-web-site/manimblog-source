# -*- coding: utf-8 -*-
"""同一对象的两个 .animate 抢 target 的对照。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"
BLUE = "#6d8aff"
RED = "#ff6b6b"
MINT = "#5ee0b0"
AMBER = "#ffc857"
DIM = "#8a93b0"
BG = "#0d1018"


def head(cn, en):
    t = Text(cn, font=CN, font_size=27).to_edge(UP)
    s = Text(en, font=MONO, font_size=14, color=BLUE)
    s.next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font=CN, font_size=20, color=AMBER).to_edge(DOWN)


class AnimateSharedTarget(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(head("两个 .animate 会抢同一个 target",
                      "build() reads mobject.target, not the builder's"))

        lx, rx = -3.30, 3.30
        for x, color in ((lx, RED), (rx, MINT)):
            tr = DashedVMobject(
                Line([x, -1.85, 0], [x, 1.85, 0], stroke_width=2,
                     color="#39415c"), num_dashes=26)
            self.add(tr)
        la = Text("先建好，再依次播放", font=CN, font_size=19,
                  color=RED).move_to([lx, 2.25, 0])
        lb = Text("用之前才写 .animate", font=CN, font_size=19,
                  color=MINT).move_to([rx, 2.25, 0])
        self.add(la, lb)

        sq_l = Square(0.72, fill_color=BLUE, fill_opacity=0.9,
                      stroke_width=0).move_to([lx, 0, 0])
        sq_r = sq_l.copy().move_to([rx, 0, 0])
        self.add(sq_l, sq_r)

        # 左边：两个 builder 都作用于 sq_l，后一个覆盖 target
        p_up = sq_l.animate(run_time=0.9).shift(UP * 1.45).build()
        p_down = sq_l.animate(run_time=0.9).shift(DOWN * 1.45).build()
        want = Square(0.72, stroke_width=2, color=AMBER)
        want.set_stroke(opacity=0.6).move_to([lx, 1.45, 0])
        self.play(FadeIn(want), run_time=0.3)
        wt = Text("期望向上", font=CN, font_size=15, color=AMBER)
        wt.move_to([lx + 0.95, 1.45, 0])
        self.play(FadeIn(wt), run_time=0.3)

        self.play(p_up)
        self.play(p_down)
        self.wait(0.3)

        self.play(sq_r.animate(run_time=0.9).shift(UP * 1.45))
        self.play(sq_r.animate(run_time=0.9).shift(DOWN * 1.45))
        self.play(FadeIn(foot("要连续做两段，就在每次播放前重新写 .animate")),
                  run_time=0.4)
        self.wait(1.4)
