# -*- coding: utf-8 -*-
import math
"""104-5 层状图与树状图：partitions 四层 + tree 换根。"""
from manim import *

FONT = "STLiti"
V = list(range(9))
E_LAYER = [(0, 2), (0, 3), (0, 4), (1, 3), (1, 4), (2, 5), (2, 6), (3, 5),
           (3, 6), (3, 7), (4, 6), (4, 8), (5, 7), (5, 8), (6, 7), (6, 8)]
PARTS = [[0, 1], [2, 3, 4], [5, 6], [7, 8]]
COL = [RED, GREEN, BLUE, YELLOW, PURPLE, ORANGE]
V_TREE = [0, 1, 2, 3, 4, 5, 6, 7, 8]
E_TREE1 = [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5), (2, 6), (2, 7), (3, 8)]
V_TREE2 = [2, 7, 6, 0, 3, 1, 8, 5, 4]
E_TREE2 = [(2, 7), (2, 6), (2, 0), (0, 3), (0, 1), (3, 8), (1, 5), (1, 4)]
VCFG = {"color": WHITE, "radius": 0.24}


class LayerAndTree(Scene):
    def construct(self):
        # ---- 层状图 ----
        labs = {i: Text(str(i), font=FONT, font_size=22, color=BLACK) for i in V}
        ecfg = {e: {"color": COL[i % len(COL)], "stroke_width": 4}
                for i, e in enumerate(E_LAYER)}
        gl = DiGraph(V, E_LAYER, layout="partite", partitions=PARTS,
                     layout_scale=2.5, labels=labs, vertex_config=VCFG,
                     edge_config=ecfg)
        hl = VGroup(
            Text("层状图 ", font=FONT, font_size=29, color=YELLOW),
            Text("partitions", font="Consolas", font_size=27, color=YELLOW),
            Text(" 四层", font=FONT, font_size=29, color=YELLOW),
        ).arrange(RIGHT, buff=0.08).to_edge(UP, buff=0.34)

        self.play(FadeIn(hl), run_time=0.5)
        self.play(FadeIn(VGroup(*gl.vertices.values())), run_time=0.9)
        self.play(Create(VGroup(*gl.edges.values())), run_time=1.2)
        self.wait(1.0)
        self.play(FadeOut(hl), FadeOut(gl), run_time=0.5)

        # ---- 树状图 root 0 ----
        lab1 = {i: Text(str(i), font=FONT, font_size=22, color=BLACK)
                for i in V_TREE}
        ec1 = {e: {"color": COL[i % len(COL)], "stroke_width": 4}
               for i, e in enumerate(E_TREE1)}
        g1 = DiGraph(V_TREE, E_TREE1, layout="tree", root_vertex=0,
                     layout_scale=2.5, labels=lab1, vertex_config=VCFG,
                     edge_config=ec1)
        h1 = VGroup(
            Text("树状图 ", font=FONT, font_size=29, color=YELLOW),
            Text("root_vertex = 0", font="Consolas", font_size=26, color=YELLOW),
        ).arrange(RIGHT, buff=0.1).to_edge(UP, buff=0.34)
        self.play(FadeIn(h1), FadeIn(g1), run_time=1.0)
        self.wait(1.0)
        self.play(FadeOut(h1), FadeOut(g1), run_time=0.5)

        # ---- 树状图 root 2（须重排顶点顺序）----
        lab2 = {i: Text(str(i), font=FONT, font_size=22, color=BLACK)
                for i in V_TREE2}
        ec2 = {e: {"color": COL[i % len(COL)], "stroke_width": 4}
               for i, e in enumerate(E_TREE2)}
        g2 = DiGraph(V_TREE2, E_TREE2, layout="tree", root_vertex=2,
                     layout_scale=2.5, labels=lab2, vertex_config=VCFG,
                     edge_config=ec2)
        h2 = VGroup(
            Text("树状图 ", font=FONT, font_size=29, color=YELLOW),
            Text("root_vertex = 2", font="Consolas", font_size=26, color=YELLOW),
        ).arrange(RIGHT, buff=0.1).to_edge(UP, buff=0.34)
        self.play(FadeIn(h2), FadeIn(g2), run_time=1.0)
        self.wait(1.2)
