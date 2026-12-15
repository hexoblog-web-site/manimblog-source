# -*- coding: utf-8 -*-
import math
"""104-4 内置 layout 对照：八种布局同图同边，并排比较。"""
from manim import *

FONT = "STLiti"
V = [1, 2, 3, 4, 5, 6]
E = [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 1), (5, 1), (1, 3), (3, 5)]
NAMES = ["spring", "circular", "kamada_kawai", "planar",
         "random", "shell", "spectral", "spiral"]


class LayoutGallery(Scene):
    def construct(self):
        head = VGroup(
            Text("DiGraph ", font="Consolas", font_size=30, color=YELLOW),
            Text("内置的八种布局", font=FONT, font_size=30, color=YELLOW),
        ).arrange(RIGHT, buff=0.1).to_edge(UP, buff=0.36)

        cards = []
        for n in NAMES:
            g = DiGraph(
                V, E, layout=n, layout_scale=0.72,
                vertex_config={"radius": 0.13},
                edge_config={"tip_config": {"tip_length": 0.1, "tip_width": 0.1}},
            )
            cap = Text(n, font="Consolas", font_size=17, color=GREEN).next_to(
                g, DOWN, buff=0.1)
            cards.append(VGroup(g, cap))

        grid = Group(*cards).arrange_in_grid(rows=2, cols=4, buff=(0.85, 0.7))
        grid.scale(1.12).move_to(DOWN * 0.15)

        self.play(FadeIn(head), run_time=0.5)
        for c in cards:
            self.play(FadeIn(c), run_time=0.38)
        self.wait(1.3)
