# -*- coding: utf-8 -*-
import math
"""101-1 Graph 的基本参数：顶点、边与两种标签写法。"""
from manim import *

FONT = "STLiti"
V = [0, 1, 2]
E = [(0, 1), (1, 2), (2, 0)]


class GraphBasics(Scene):
    def construct(self):
        head = VGroup(
            Text("Graph", font="Consolas", font_size=36, color=YELLOW),
            Text("：顶点 / 边 / 标签", font=FONT, font_size=32, color=YELLOW),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.35)

        g1 = Graph(
            V, E, layout="circular", layout_scale=1.15, labels=True,
            vertex_config={"radius": 0.34, "color": YELLOW},
            edge_config={"color": GREY_B, "stroke_width": 4},
        )
        lab2 = {i: Text(str(i), font="Consolas", font_size=24, color=WHITE) for i in V}
        g2 = Graph(
            V, E, layout="circular", layout_scale=1.15, labels=lab2,
            vertex_config={"radius": 0.34, "color": "#8a5cf6"},
            edge_config={"color": TEAL, "stroke_width": 5},
        )
        g1.shift(LEFT * 2.7)
        g2.shift(RIGHT * 2.7)

        cap1 = Text("labels=True → 默认 MathTex 标签",
                    font=FONT, font_size=19, color=GREY_A).next_to(g1, DOWN, buff=0.45)
        cap2 = Text("labels=dict → 自定义 Text 标签",
                    font=FONT, font_size=19, color=GREY_A).next_to(g2, DOWN, buff=0.45)

        note = Text("vertices / edges 都是 dict：g.vertices[0]、g.edges[(0, 1)]",
                    font=FONT, font_size=18, color=ORANGE).to_edge(DOWN, buff=0.35)

        self.play(FadeIn(head), run_time=0.5)
        self.play(FadeIn(g1), FadeIn(cap1), run_time=1.0)
        self.play(FadeIn(g2), FadeIn(cap2), run_time=1.0)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.8)
