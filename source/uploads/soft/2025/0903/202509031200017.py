# -*- coding: utf-8 -*-
"""手写 target 与 .animate 简写做同样的事。"""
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
    s = Text(en, font=MONO, font_size=15, color=BLUE)
    s.next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font=CN, font_size=20, color=AMBER).to_edge(DOWN)


class AnimateUnderHood(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(head(".animate 背后就是 MoveToTarget",
                      "generate_target → edit target → Transform(original, target)"))

        lx, rx = -3.10, 3.10
        la = Text("手写 target", font=CN, font_size=19, color=BLUE)
        la.move_to([lx, 2.15, 0])
        lb = Text(".animate 简写", font=CN, font_size=19, color=MINT)
        lb.move_to([rx, 2.15, 0])
        lc = Text("sq.generate_target()\nsq.target.set_fill(MINT)\n"
                  "self.play(MoveToTarget(sq))",
                  font=MONO, font_size=14, color=DIM, line_spacing=1.5)
        lc.move_to([lx, -2.10, 0])
        rc = Text("self.play(\n sq.animate.set_fill(MINT)\n)",
                  font=MONO, font_size=14, color=DIM, line_spacing=1.5)
        rc.move_to([rx, -2.10, 0])
        self.add(la, lb, lc, rc)

        sq1 = Square(1.10, fill_color=BLUE, fill_opacity=0.85,
                     stroke_width=0).move_to([lx, 0.20, 0])
        sq2 = sq1.copy().move_to([rx, 0.20, 0])
        self.add(sq1, sq2)

        sq1.generate_target()
        sq1.target.set_fill(MINT, opacity=0.9).shift(UP * 1.10).scale(1.25)
        self.play(
            MoveToTarget(sq1, run_time=1.4),
            sq2.animate(run_time=1.4).set_fill(MINT, opacity=0.9)
            .shift(UP * 1.10).scale(1.25),
        )
        eq = Text("两侧最终状态完全一致", font=CN, font_size=17,
                  color=MINT).move_to([0, 0.15, 0])
        self.play(FadeIn(eq), run_time=0.4)
        self.play(FadeIn(foot(".animate 只是省掉了手写 target 的步骤")),
                  run_time=0.4)
        self.wait(1.5)
