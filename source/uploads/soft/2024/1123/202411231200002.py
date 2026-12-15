# -*- coding: utf-8 -*-
import math
"""104-1 DiGraph 基本：有向边与方向性，顶点移动时箭头跟随。"""
from manim import *

FONT = "STLiti"
V = [0, 1, 2]
E = [(0, 1), (1, 2), (2, 0)]


class DiGraphBasic(Scene):
    def construct(self):
        head = VGroup(
            Text("有向图 ", font=FONT, font_size=30, color=YELLOW),
            Text("DiGraph", font="Consolas", font_size=30, color=YELLOW),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.38)

        und = Graph(V, E, layout="circular", layout_scale=1.35, labels=True)
        dirg = DiGraph(V, E, layout="circular", layout_scale=1.35, labels=True)
        und.move_to(LEFT * 3.3)
        dirg.move_to(RIGHT * 3.3)

        cap1 = Text("Graph：无向，两向等价", font=FONT, font_size=19,
                    color=GREEN).next_to(und, DOWN, buff=0.42)
        cap2 = Text("DiGraph：有向，箭头定方向", font=FONT, font_size=19,
                    color=GREEN).next_to(dirg, DOWN, buff=0.42)

        note = VGroup(
            Text("edges = ", font="Consolas", font_size=19, color=ORANGE),
            Text("[(u, v)] 二元组，u → v；传三元组会 TypeError",
                 font=FONT, font_size=19, color=ORANGE),
        ).arrange(RIGHT, buff=0.1).to_edge(DOWN, buff=0.32)

        self.play(FadeIn(head), run_time=0.5)
        self.play(FadeIn(und), FadeIn(cap1), run_time=0.9)
        self.play(FadeIn(dirg), FadeIn(cap2), run_time=0.9)
        self.play(FadeIn(note), run_time=0.5)
        self.play(
            dirg[1].animate.move_to(dirg[1].get_center() + UP * 0.7),
            run_time=1.1,
        )
        self.wait(1.2)
