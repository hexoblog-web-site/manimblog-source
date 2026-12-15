# -*- coding: utf-8 -*-
"""070 支3: Polygram 多组顶点 —— 一组顶点画一个连通块，get_vertex_groups 按组取。"""
from manim import *


class MultiGroups(Scene):
    def construct(self):
        kw = dict(font="STLiti")
        title = Text("Polygram：传多组顶点，每组画一个连通块", font_size=34, color=RED, **kw).to_edge(UP, buff=0.35)
        rule = Line(LEFT * 6.8, RIGHT * 6.8, color=BLUE_B, stroke_width=3).next_to(title, DOWN, buff=0.18)
        self.play(FadeIn(title), FadeIn(rule), run_time=0.7)

        g1 = [[-2.5, 0, 0], [-1.5, 1, 0], [-0.5, 0, 0]]
        g2 = [[-2.0, 0, 0], [-2.0, -1.4, 0]]
        g3 = [[-1.0, 0, 0], [-1.0, -1.4, 0]]
        poly = Polygram(g1, g2, g3).scale(0.9).shift(LEFT * 2.6 + DOWN * 0.2)
        poly.set_stroke(YELLOW, width=3)
        self.play(Create(poly), run_time=1.2)

        # 右侧：说明三组
        desc = [
            ("组 1: 3 点 -> 三角", GREEN),
            ("组 2: 2 点 -> 一条线", BLUE),
            ("组 3: 2 点 -> 一条线", ORANGE),
        ]
        v = VGroup()
        for txt, color in desc:
            v.add(Text(txt, font_size=20, color=color, **kw))
        v.arrange(DOWN, buff=0.35, aligned_edge=LEFT).shift(RIGHT * 2.7)
        for t in v:
            self.play(FadeIn(t, shift=RIGHT * 0.2), run_time=0.5)

        note = Text("get_vertex_groups() 按组返回；get_vertices() 摊平所有点",
                    font_size=19, color=TEAL, **kw).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(2.0)
