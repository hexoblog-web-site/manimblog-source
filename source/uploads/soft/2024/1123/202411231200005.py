# -*- coding: utf-8 -*-
import math
"""104-2 边的权重：DiGraph 没有 weight 参数，用 edge_config + 边中点标签自绘。"""
from manim import *

FONT = "STLiti"
V = [0, 1, 2, 3]
E = [(0, 1), (0, 2), (1, 3), (2, 3)]
W = {(0, 1): "5", (0, 2): "9", (1, 3): "3", (2, 3): "7"}
SW = {"5": 2.5, "9": 6.0, "3": 1.5, "7": 4.0}


class EdgeWeight(Scene):
    def construct(self):
        head = VGroup(
            Text("边的权重怎么画？", font=FONT, font_size=30, color=YELLOW),
        ).to_edge(UP, buff=0.38)

        warn = VGroup(
            Text("edges=[(u,v)]", font="Consolas", font_size=20, color=RED),
            Text("  只收二元组，没有内置 weight 字段",
                 font=FONT, font_size=20, color=RED),
        ).arrange(RIGHT, buff=0.12).next_to(head, DOWN, buff=0.32)

        cfg = {e: {"stroke_width": SW[W[e]], "color": BLUE_C} for e in E}
        g = DiGraph(V, E, layout="circular", layout_scale=1.9,
                    vertex_config={"color": WHITE, "radius": 0.22},
                    edge_config=cfg).move_to(DOWN * 0.25)

        tags = []
        for e in E:
            u, v = e
            mid = Line(g[u].get_center(), g[v].get_center()).get_center()
            t = MathTex(W[e], font_size=30, color=YELLOW).move_to(mid)
            tags.append(t)

        foot = Text("粗细表示容量，边中点挂 MathTex 标签——权重靠样式自绘",
                    font=FONT, font_size=18, color=GREEN).to_edge(DOWN, buff=0.3)

        self.play(FadeIn(head), FadeIn(warn), run_time=0.6)
        self.play(FadeIn(g), run_time=1.0)
        for t in tags:
            self.play(FadeIn(t), run_time=0.28)
        self.play(FadeIn(foot), run_time=0.5)
        self.wait(1.3)
