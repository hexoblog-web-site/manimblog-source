# -*- coding: utf-8 -*-
import math
"""104-3 顶点与边的样式配置：颜色/标签、边颜色/粗细、三种箭头 tip_shape。"""
from manim import *

FONT = "STLiti"
V = [0, 1, 2]
E = [(0, 1), (0, 2), (1, 2)]
LAB = {i: Text(str(i), font=FONT, font_size=22, color=BLACK) for i in V}


class GraphStyles(Scene):
    def construct(self):
        head = VGroup(
            Text("顶点与边的样式配置", font=FONT, font_size=30, color=YELLOW),
        ).to_edge(UP, buff=0.38)

        g1 = DiGraph(
            V, E, layout="circular", layout_scale=0.85, labels=LAB,
            vertex_config={0: {"color": RED}, 1: {"color": GREEN},
                           2: {"color": BLUE}},
        )
        g2 = DiGraph(
            V, E, layout="circular", layout_scale=0.85,
            vertex_config={"color": WHITE, "radius": 0.2},
            edge_config={(0, 1): {"color": RED, "stroke_width": 2},
                         (0, 2): {"color": GREEN, "stroke_width": 6},
                         (1, 2): {"color": BLUE, "stroke_width": 11}},
        )
        g3 = DiGraph(
            V, E, layout="circular", layout_scale=0.85,
            vertex_config={"color": WHITE, "radius": 0.2},
            edge_config={
                "tip_config": {"tip_shape": ArrowCircleTip},
                (0, 2): {"tip_config": {"tip_shape": ArrowTriangleTip}},
                (1, 2): {"tip_config": {"tip_shape": ArrowSquareTip}},
            },
        )

        row = Group(g1, g2, g3).arrange(RIGHT, buff=0.95).move_to(UP * 0.35)
        caps = [Text(s, font=FONT, font_size=19, color=YELLOW_C) for s in
                ("顶点颜色 + 标签", "边颜色 + 粗细", "三种箭头形状")]
        for cap, graph in zip(caps, row):
            cap.next_to(graph, DOWN, buff=0.38)

        self.play(FadeIn(head), run_time=0.5)
        for graph, cap in zip(row, caps):
            self.play(FadeIn(graph), FadeIn(cap), run_time=0.85)
        self.wait(1.4)
