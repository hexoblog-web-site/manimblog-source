# -*- coding: utf-8 -*-
"""Polyhedron：顶点坐标给定后，面只是一组顶点下标的 Polygon。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


class PolyhedronCustom(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=32 * DEGREES)
        title = cn("Polyhedron：顶点坐标 + 面索引", 27).to_edge(UP, buff=0.3)
        sub = Text("Polyhedron(vertex_coords, faces_list)", font="Consolas",
                   font_size=16, color=GREY_B).next_to(title, DOWN, buff=0.12)
        self.add_fixed_in_frame_mobjects(title, sub)

        v = [[1, 0, 0], [-1, 0, 0], [0, 1, 0],
             [0, -1, 0], [0, 0, 1], [0, 0, -1]]
        f = [[0, 2, 4], [2, 1, 4], [1, 3, 4], [3, 0, 4],
             [2, 0, 5], [1, 2, 5], [3, 1, 5], [0, 3, 5]]
        p = Polyhedron(v, f,
                       faces_config={"fill_opacity": 0.55},
                       graph_config={"vertex_config": {
                           "color": YELLOW, "radius": 0.07}})
        p.faces.set_color(BLUE_D)
        p.scale(2.4)

        tip = cn("先只有 6 个顶点，面还没出现", 18, YELLOW)
        tip.to_edge(DOWN, buff=0.35)
        self.add_fixed_in_frame_mobjects(tip)
        self.play(FadeIn(p.graph), FadeIn(tip), run_time=1.2)
        self.wait(1.0)

        tip2 = cn("每个面由三个顶点下标围成，共 8 个三角面", 18, YELLOW)
        tip2.to_edge(DOWN, buff=0.35)
        self.add_fixed_in_frame_mobjects(tip2)
        self.play(FadeOut(tip), run_time=0.25)
        self.play(FadeIn(tip2), run_time=0.25)
        self.play(LaggedStart(*[FadeIn(fc) for fc in p.faces],
                              lag_ratio=0.22, run_time=3.4))
        self.wait(0.8)

        tip3 = cn("八面体到手，转一圈看六个顶点", 18, YELLOW)
        tip3.to_edge(DOWN, buff=0.35)
        self.add_fixed_in_frame_mobjects(tip3)
        self.play(FadeOut(tip2), run_time=0.25)
        self.play(FadeIn(tip3), run_time=0.25)
        self.play(Rotate(p, axis=UP, angle=TAU * 0.5), run_time=2.6)
        self.wait(0.5)
