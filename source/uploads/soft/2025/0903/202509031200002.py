# -*- coding: utf-8 -*-
"""方块淡入、变色，再链式同时上移并旋转。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"
BLUE = "#6d8aff"
MINT = "#5ee0b0"
AMBER = "#ffc857"
DIM = "#8a93b0"
BG = "#0d1018"


def head(cn, en):
    t = Text(cn, font=CN, font_size=27).to_edge(UP)
    s = Text(en, font=MONO, font_size=18, color=BLUE)
    s.next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font=CN, font_size=20, color=AMBER).to_edge(DOWN)


class AnimateBasics(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(head("改属性本身，也能做成动画",
                      "square.animate.set_fill(YELLOW)"))

        s1 = Text("① 淡入方块", font=CN, font_size=18, color=DIM)
        s2 = Text("② 改填充色", font=CN, font_size=18, color=DIM)
        s2e = Text(".animate.set_fill(YELLOW)", font=MONO,
                   font_size=15, color=BLUE)
        s3 = Text("③ 上移并旋转", font=CN, font_size=18, color=DIM)
        s3e = Text(".animate.shift(UP).rotate(PI/4)", font=MONO,
                   font_size=14, color=BLUE)
        col = VGroup(
            VGroup(s1),
            VGroup(s2, s2e).arrange(RIGHT, buff=0.30),
            VGroup(s3, s3e).arrange(RIGHT, buff=0.30),
        ).arrange(DOWN, buff=0.48, aligned_edge=LEFT)
        col.to_edge(LEFT, buff=0.55).shift(DOWN * 0.15)
        self.add(col)

        sq = Square(1.25, fill_color=BLUE, fill_opacity=0.85,
                    stroke_width=0)
        sq.move_to([2.60, -0.15, 0])
        ghost = sq.copy().set_fill(opacity=0)
        ghost.set_stroke(MINT, width=2.2, opacity=0.55)
        ghost.shift(UP * 1.25).rotate(PI / 4)

        self.play(FadeIn(sq), run_time=0.6)
        self.wait(0.4)
        self.play(sq.animate.set_fill(AMBER), run_time=0.9)
        self.wait(0.4)
        self.play(FadeIn(ghost), run_time=0.3)
        self.play(sq.animate(run_time=1.2).shift(UP * 1.25)
                  .rotate(PI / 4))
        self.remove(ghost)
        self.play(FadeIn(foot("链式调用：目标副本按顺序改，再一次性插值过去")),
                  run_time=0.4)
        self.wait(1.2)
