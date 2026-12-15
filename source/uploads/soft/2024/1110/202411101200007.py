# -*- coding: utf-8 -*-
import math
"""101-2 vertex_config / edge_config 的逐元素配置与默认值。"""
from manim import *

FONT = "STLiti"
V = [0, 1, 2]
E = [(0, 1), (1, 2), (2, 0)]


def labels(color):
    return {i: Text(str(i), font="Consolas", font_size=22, color=color) for i in V}


class ConfigDemo(Scene):
    def construct(self):
        head = VGroup(
            Text("vertex_config", font="Consolas", font_size=31, color=YELLOW),
            Text(" / ", font="Consolas", font_size=31, color=WHITE),
            Text("edge_config", font="Consolas", font_size=31, color=YELLOW),
        ).to_edge(UP, buff=0.35)

        g1 = Graph(
            V, E, layout="circular", layout_scale=0.95, labels=labels(WHITE),
            vertex_config={
                0: {"color": RED, "radius": 0.32},
                1: {"color": GREEN, "radius": 0.32},
                2: {"color": BLUE, "radius": 0.32},
            },
            edge_config={"color": GREY_B, "stroke_width": 4},
        )
        g2 = Graph(
            V, E, layout="circular", layout_scale=0.95, labels=labels(BLACK),
            vertex_config={"color": WHITE, "radius": 0.30},
            edge_config={
                (0, 1): {"color": RED, "stroke_width": 10},
                (1, 2): {"color": GREEN, "stroke_width": 6},
                (2, 0): {"color": BLUE, "stroke_width": 2},
            },
        )
        g3 = Graph(
            V, E, layout="circular", layout_scale=0.95,
            vertex_config={"color": WHITE, "radius": 0.28},
            edge_type=DashedLine,
            edge_config={"color": YELLOW, "dash_length": 0.14, "stroke_width": 4},
        )
        g3.clear_updaters()

        row = Group(g1, g2, g3).arrange(RIGHT, buff=1.0).scale(1.05).shift(DOWN * 0.25)
        caps = Group(*[
            Text(s, font=FONT, font_size=20, color=YELLOW_C)
            for s in ("逐点颜色", "逐边颜色 / 粗细", "虚线边（先清 updater）")
        ])
        for i, cap in enumerate(caps):
            cap.next_to(row[i], DOWN, buff=0.45)

        note = Text("逐点/逐边配置整体替换默认值，不做字段合并",
                    font=FONT, font_size=18, color=ORANGE).to_edge(DOWN, buff=0.28)

        self.play(FadeIn(head), run_time=0.5)
        self.play(FadeIn(g1), FadeIn(caps[0]), run_time=0.9)
        self.play(FadeIn(g2), FadeIn(caps[1]), run_time=0.9)
        self.play(FadeIn(g3), FadeIn(caps[2]), run_time=0.9)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.8)
