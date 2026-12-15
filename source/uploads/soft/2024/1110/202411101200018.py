# -*- coding: utf-8 -*-
import math
"""101-5 树状图：root_vertex 换根，以及动态增删点边。"""
import numpy as np

from manim import *

FONT = "STLiti"
V = list(range(9))
E = [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5), (2, 6), (2, 7), (3, 8)]
COL = [YELLOW, RED, GREEN, BLUE, PURPLE, ORANGE, TEAL, MAROON]
ECFG = {e: {"color": COL[i % len(COL)], "stroke_width": 5}
        for i, e in enumerate(E)}
CFG = {"color": WHITE, "radius": 0.28}


def make_tree(root):
    labels = {i: Text(str(i), font="Consolas", font_size=22, color=BLACK) for i in V}
    return Graph(
        V, E, layout="tree", root_vertex=root, layout_scale=2.6,
        labels=labels, vertex_config=CFG, edge_config=ECFG,
    ).scale(1.15)


class TreeAndEdit(Scene):
    def construct(self):
        head = Text("root_vertex = 0", font="Consolas", font_size=28,
                    color=YELLOW).to_corner(UL, buff=0.4)
        g = make_tree(0)
        self.play(FadeIn(head), FadeIn(g), run_time=1.2)
        self.wait(0.6)

        g2 = make_tree(2)
        head2 = Text("root_vertex = 2", font="Consolas", font_size=28,
                     color=YELLOW).to_corner(UL, buff=0.4)
        self.play(ReplacementTransform(g, g2), run_time=1.6)
        self.remove(head)
        self.add(head2)
        g = g2
        self.wait(0.5)

        cap = Text("add_vertices / add_edges / remove_vertices",
                   font="Consolas", font_size=19, color=GREEN_B).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(cap), run_time=0.4)

        g.add_vertices(
            9, positions={9: np.array([2.6, -2.3, 0.0])},
            vertex_config={"color": YELLOW, "radius": 0.28},
        )
        lab9 = Text("9", font="Consolas", font_size=22, color=BLACK)
        lab9.move_to(g.vertices[9].get_center())
        self.play(FadeIn(g.vertices[9]), FadeIn(lab9), run_time=0.6)
        g.add_edges((8, 9), edge_config={(8, 9): {"color": ORANGE, "stroke_width": 5}})
        self.play(Create(g.edges[(8, 9)]), run_time=0.6)
        self.wait(0.6)

        self.play(g.animate.remove_edges((8, 9)), run_time=0.6)
        self.play(g.animate.remove_vertices(3), run_time=0.8)
        done = Text("删掉顶点 3，与它相连的边也一起消失",
                    font=FONT, font_size=19, color=ORANGE).to_edge(DOWN, buff=0.3)
        self.play(FadeOut(cap), FadeIn(done), run_time=0.5)
        self.wait(1.4)
