# -*- coding: utf-8 -*-
"""同一组方法换顺序，方块终点不同的对照。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"
BLUE = "#6d8aff"
AMBER = "#ffc857"
MINT = "#5ee0b0"
DIM = "#8a93b0"
BG = "#0d1018"


def head(cn, en):
    t = Text(cn, font=CN, font_size=27).to_edge(UP)
    s = Text(en, font=MONO, font_size=16, color=BLUE)
    s.next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font=CN, font_size=20, color=AMBER).to_edge(DOWN)


class AnimateChainOrder(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(head("链式调用有先后顺序",
                      "rotate → shift   ≠   shift → rotate"))

        pivot = VGroup(
            Line([-0.28, 0, 0], [0.28, 0, 0]).set_stroke(MINT, 2),
            Line([0, -0.28, 0], [0, 0.28, 0]).set_stroke(MINT, 2),
        )
        ptxt = Text("about_point = ORIGIN", font=MONO, font_size=14,
                    color=MINT).move_to([1.50, -0.42, 0])
        ring = Circle(radius=3.0, stroke_width=1.6, color="#39415c")
        ring.set_stroke(opacity=0.65)
        self.add(ring, pivot, ptxt)

        start = LEFT * 3
        sq = Square(0.70, fill_color=BLUE, fill_opacity=0.9,
                    stroke_width=0).move_to(start)
        lab_a = Text("A  rotate → shift", font=MONO, font_size=16,
                     color=AMBER).move_to([2.55, 2.35, 0])
        self.add(lab_a, sq)

        self.play(sq.animate(run_time=1.0)
                  .rotate(PI / 2, about_point=ORIGIN), run_time=1.0)
        self.play(sq.animate(run_time=0.7).shift(RIGHT * 2))
        dot_a = Dot(sq.get_center(), radius=0.09, color=AMBER)
        self.play(FadeIn(dot_a), run_time=0.3)
        self.wait(0.3)

        sq.move_to(start)
        lab_b = Text("B  shift → rotate", font=MONO, font_size=16,
                     color=MINT).move_to([2.55, 2.35, 0])
        self.play(Transform(lab_a, lab_b), run_time=0.3)
        self.play(sq.animate(run_time=0.7).shift(RIGHT * 2))
        self.play(sq.animate(run_time=1.0)
                  .rotate(PI / 2, about_point=ORIGIN), run_time=1.0)
        dot_b = Dot(sq.get_center(), radius=0.09, color=MINT)
        self.play(FadeIn(dot_b), run_time=0.3)

        self.play(FadeIn(foot("同样两个方法，换个顺序终点就变了")),
                  run_time=0.4)
        self.wait(1.3)
