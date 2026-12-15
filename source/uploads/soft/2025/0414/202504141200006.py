# -*- coding: utf-8 -*-
"""edge_length 是唯一参数：内部按 √2/4 之类的系数换算出顶点坐标。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


class EdgeLength(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=70 * DEGREES, theta=-90 * DEGREES)
        title = cn("edge_length 只有一档参数，改的是整体尺寸", 26)
        title.to_edge(UP, buff=0.3)
        sub = Text("unit = edge_length * sqrt(2) / 4", font="Consolas",
                   font_size=16, color=GREY_B).next_to(title, DOWN, buff=0.12)
        self.add_fixed_in_frame_mobjects(title, sub)

        specs = [(1.6, -3.6), (2.4, 0.0), (3.2, 3.6)]
        shapes, tags = VGroup(), VGroup()
        for e, x in specs:
            t = Tetrahedron(edge_length=e)
            t.faces.set_color(TEAL)
            t.move_to(RIGHT * x + DOWN * 0.2)
            shapes.add(t)
            tg = Text("edge_length=%.1f" % e, font="Consolas", font_size=16,
                      color=YELLOW).move_to(RIGHT * x + DOWN * 2.5)
            tags.add(tg)
        self.add_fixed_in_frame_mobjects(tags)

        tip = cn("四面体四个面、六条棱，边长就是 edge_length", 18, YELLOW)
        tip.to_edge(DOWN, buff=0.35)
        self.add_fixed_in_frame_mobjects(tip)
        self.play(FadeIn(tip), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(s) for s in shapes],
                              lag_ratio=0.3, run_time=2.6))
        self.wait(0.8)

        tip2 = cn("坐标是算出来的：unit 乘上固定系数，再翻转符号", 18, YELLOW)
        tip2.to_edge(DOWN, buff=0.35)
        self.add_fixed_in_frame_mobjects(tip2)
        self.play(FadeOut(tip), run_time=0.25)
        self.play(FadeIn(tip2), run_time=0.25)
        self.play(*[Rotate(s, axis=UP, angle=TAU * 0.4) for s in shapes],
                  run_time=3.0)
        self.wait(0.6)
