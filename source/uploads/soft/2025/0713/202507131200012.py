# -*- coding: utf-8 -*-
"""158-3 折线的四个样式参数。"""
from manim import *
import numpy as np


class LineStyles(Scene):
    def construct(self):
        ax = Axes(
            x_range=[0, 10, 2], y_range=[0, 10, 2], x_length=6.0,
            y_length=3.9, tips=False, axis_config={"font_size": 20},
            x_axis_config={"numbers_to_include": [0, 2, 4, 6, 8]},
            y_axis_config={"numbers_to_include": [0, 2, 4, 6, 8]},
        )
        ax.move_to([-1.75, 0.45, 0])
        xs = [0, 2, 4, 6, 8]
        ys = [2, 6, 3, 8, 5]

        def build(**kw):
            g = ax.plot_line_graph(xs, ys, stroke_width=kw.pop("sw", 4), **kw)
            parts = [g["line_graph"]]
            if "vertex_dots" in g.submob_dict:
                parts.append(g["vertex_dots"])
            return VGroup(*parts)

        def card(lines):
            grp = VGroup(*[Text(s, font="Consolas", font_size=18,
                                color=GREY_A) for s in lines])
            grp.arrange(DOWN, aligned_edge=LEFT, buff=0.2)
            grp.move_to([4.15, 0.9, 0])
            return grp

        t = Text("默认样式", font_size=26, color=YELLOW)
        t.to_edge(UP, buff=0.4)
        g0 = build(line_color=YELLOW)
        c0 = card(["line_color=PURE_YELLOW", "stroke_width=4"])
        self.play(Create(ax), run_time=0.9)
        self.play(Create(g0[0]), FadeIn(g0[1]), FadeIn(c0), run_time=1.3)
        self.wait(1.0)

        # 换颜色、加粗
        g1 = build(line_color=BLUE, sw=8)
        c1 = card(["line_color=BLUE", "stroke_width=8"])
        t1 = Text("线色与线宽", font_size=26, color=BLUE)
        t1.to_edge(UP, buff=0.4)
        self.play(FadeOut(g0), Transform(c0, c1), Transform(t, t1),
                  run_time=0.6)
        self.play(Create(g1[0]), FadeIn(g1[1]), run_time=1.2)
        self.wait(0.9)

        # 顶点变大、改填充色
        g2 = build(line_color=BLUE, sw=8, vertex_dot_radius=0.15,
                   vertex_dot_style=dict(fill_color=RED, stroke_color=WHITE,
                                         stroke_width=2))
        c2 = card(["vertex_dot_radius=0.15",
                   "vertex_dot_style=dict(",
                   "    fill_color=RED)"])
        t2 = Text("顶点的半径与填充", font_size=26, color=RED)
        t2.to_edge(UP, buff=0.4)
        self.play(FadeOut(g1), Transform(c0, c2), Transform(t, t2),
                  run_time=0.6)
        self.play(Create(g2[0]), FadeIn(g2[1]), run_time=1.2)
        self.wait(0.9)

        # 去掉顶点
        g3 = build(line_color=GREEN, sw=8, add_vertex_dots=False)
        c3 = card(["add_vertex_dots=False"])
        t3 = Text("只要线，不要点", font_size=26, color=GREEN)
        t3.to_edge(UP, buff=0.4)
        self.play(FadeOut(g2), Transform(c0, c3), Transform(t, t3),
                  run_time=0.6)
        self.play(Create(g3[0]), run_time=1.3)
        self.wait(1.6)
