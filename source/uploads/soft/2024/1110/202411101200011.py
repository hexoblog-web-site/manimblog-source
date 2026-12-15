# -*- coding: utf-8 -*-
import math
"""101-3 内置 layout：八种自动布局对照。"""
from manim import *

FONT = "STLiti"
V = [1, 2, 3, 4, 5, 6]
E = [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6),
     (6, 1), (5, 1), (1, 3), (3, 5)]
NAMES = [
    "spring", "circular", "kamada_kawai", "planar",
    "random", "shell", "spectral", "spiral",
]


class LayoutGallery(Scene):
    def construct(self):
        head = VGroup(
            Text("Graph", font="Consolas", font_size=34, color=YELLOW),
            Text(" 内置的八种布局", font=FONT, font_size=30, color=YELLOW),
        ).arrange(RIGHT, buff=0.1).to_edge(UP, buff=0.32)

        cards = []
        for n in NAMES:
            g = Graph(
                V, E, layout=n, layout_scale=0.55,
                vertex_config={"radius": 0.085, "color": BLUE_B},
                edge_config={"color": GREY_B, "stroke_width": 2},
            )
            cap = Text(n, font="Consolas", font_size=17, color=GREEN_B)
            cap.next_to(g, DOWN, buff=0.08)
            cards.append(VGroup(g, cap))

        grid = Group(*cards).arrange_in_grid(rows=2, cols=4, buff=(0.55, 0.75))
        grid.scale(1.15).shift(DOWN * 0.15)

        note = Text("layout 传布局名；layout_scale 控制坐标落在 [-scale, scale]",
                    font=FONT, font_size=18, color=ORANGE).to_edge(DOWN, buff=0.28)

        self.play(FadeIn(head), run_time=0.5)
        self.play(FadeIn(grid), run_time=1.4)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(2.0)
