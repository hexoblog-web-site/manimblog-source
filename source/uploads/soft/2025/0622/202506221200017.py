# -*- coding: utf-8 -*-
"""153-5 实证：about_point / about_edge 决定从哪个点放大。"""
from manim import *


class ScaleAnchors(Scene):
    def construct(self):
        title = Text("放大时锚在哪一点？", font_size=32, color=WHITE)
        title.to_edge(UP, buff=0.38)

        specs = [
            (-4.1, "默认：自身中心", BLUE, None),
            (0.0, "about_edge=LEFT", ORANGE, "edge"),
            (4.1, "about_point=右上角", GREEN_B, "point"),
        ]
        items = []
        for x, label, color, kind in specs:
            sq = Square(side_length=1.1, color=color, stroke_width=5,
                        fill_color=color, fill_opacity=0.22).move_to([x, 0.9, 0])
            cap = Text(label, font_size=18, color=color)
            cap.move_to([x, -1.75, 0])
            if kind == "edge":
                anchor = Dot(radius=0.07, color=YELLOW).move_to(sq.get_left())
                args = {"about_edge": LEFT}
            elif kind == "point":
                anchor = Dot(radius=0.07, color=YELLOW).move_to(
                    sq.get_corner(UR))
                args = {"about_point": sq.get_corner(UR)}
            else:
                anchor = Dot(radius=0.07, color=YELLOW).move_to(sq.get_center())
                args = {}
            items.append((sq, cap, anchor, args))

        note = Text("黄点是缩放锚点；它不动，其余点围着它展开",
                    font_size=20, color=YELLOW)
        note.move_to([0, -2.60, 0])

        self.play(FadeIn(title), run_time=0.5)
        for sq, cap, anchor, _ in items:
            self.play(FadeIn(sq), FadeIn(cap), FadeIn(anchor), run_time=0.6)
        self.wait(0.4)

        self.play(*[
            ApplyMethod(sq.scale, 2.0, args)
            for sq, _, _, args in items
        ], run_time=2.0)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.0)
