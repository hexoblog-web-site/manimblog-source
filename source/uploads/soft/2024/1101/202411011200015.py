# -*- coding: utf-8 -*-
"""099-4 aligned_edge 是 kwargs 透传给 next_to：不等尺寸时对齐哪条边。"""
from manim import *


class AlignEdge(Scene):
    def construct(self):
        title = Text("aligned_edge 经 **kwargs 透传给 next_to", font="STLiti",
                     font_size=28, color=WHITE).to_edge(UP, buff=0.42)

        specs = [
            ("ORIGIN", ORIGIN, TEAL),
            ("LEFT", LEFT, ORANGE),
            ("UP", UP, BLUE),
        ]
        rows = VGroup()
        for code, edge, color in specs:
            g = VGroup(
                Square(side_length=1.4, color=color).set_fill(color, opacity=0.4),
                Square(side_length=0.6, color=color).set_fill(color, opacity=0.4),
            )
            g.arrange(RIGHT, buff=0.3, aligned_edge=edge)
            lab = Text("edge=%s" % code, font="Consolas", font_size=16,
                       color=color).next_to(g, LEFT, buff=0.3)
            rows.add(VGroup(lab, g))
        rows.arrange(DOWN, buff=0.55).shift(DOWN * 0.15)

        note = Text("arrange 签名只有 direction/buff/center；aligned_edge 走 **kwargs",
                    font="STLiti", font_size=17, color=GREY_A
                    ).to_edge(DOWN, buff=0.42)

        self.play(FadeIn(title), run_time=0.5)
        for row in rows:
            self.play(FadeIn(row), run_time=0.5)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.3)
