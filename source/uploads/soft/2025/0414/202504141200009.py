# -*- coding: utf-8 -*-
"""Dodecahedron：12 个正五边形面，内置顶点表，只需给边长。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


class Dodeca(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=32 * DEGREES)
        title = cn("Dodecahedron：12 个正五边形", 27).to_edge(UP, buff=0.3)
        sub = Text("Dodecahedron(edge_length=2.4)", font="Consolas",
                   font_size=16, color=GREY_B).next_to(title, DOWN, buff=0.12)
        self.add_fixed_in_frame_mobjects(title, sub)

        d = Dodecahedron(edge_length=2.4,
                 graph_config={"vertex_config": {
                     "color": YELLOW, "radius": 0.06}})
        d.faces.set_color(BLUE_D)

        tip = cn("每一面都是正五边形，20 个顶点、30 条棱", 18, YELLOW)
        tip.to_edge(DOWN, buff=0.35)
        self.add_fixed_in_frame_mobjects(tip)
        self.play(FadeIn(tip), run_time=0.4)
        self.play(FadeIn(d, scale=0.85), run_time=1.8)
        self.wait(1.0)

        tip2 = cn("顶点表写在类里，不用手填坐标", 18, YELLOW)
        tip2.to_edge(DOWN, buff=0.35)
        self.add_fixed_in_frame_mobjects(tip2)
        self.play(FadeOut(tip), run_time=0.25)
        self.play(FadeIn(tip2), run_time=0.25)
        self.play(Rotate(d, axis=UP, angle=TAU * 0.55), run_time=3.6)
        self.wait(0.8)

        tip3 = cn("换成侧面平视，五边形的轮廓最清楚", 18, YELLOW)
        tip3.to_edge(DOWN, buff=0.35)
        self.add_fixed_in_frame_mobjects(tip3)
        self.play(FadeOut(tip2), run_time=0.25)
        self.play(FadeIn(tip3), run_time=0.25)
        self.move_camera(phi=88 * DEGREES, theta=-10 * DEGREES, run_time=2.4)
        self.wait(0.8)
