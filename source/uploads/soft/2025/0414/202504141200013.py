# -*- coding: utf-8 -*-
"""Icosahedron：20 个三角面，fill_opacity 与 stroke_width 各管什么。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


class Icosa(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=70 * DEGREES, theta=-90 * DEGREES)
        title = cn("Icosahedron：二十个三角面", 27).to_edge(UP, buff=0.3)
        sub = Text("faces_config={'fill_opacity': ..., 'stroke_width': ...}",
                   font="Consolas", font_size=15, color=GREY_B)
        sub.next_to(title, DOWN, buff=0.12)
        self.add_fixed_in_frame_mobjects(title, sub)

        a = Icosahedron(edge_length=2.3, faces_config={"fill_opacity": 0.95})
        a.faces.set_color(RED)
        a.move_to(LEFT * 3.3 + DOWN * 0.15)
        la = Text("fill_opacity=0.95", font="Consolas", font_size=15,
                  color=RED).move_to(LEFT * 3.3 + DOWN * 2.4)

        b = Icosahedron(edge_length=2.3, faces_config={"fill_opacity": 0.15})
        b.faces.set_color(RED)
        b.move_to(RIGHT * 3.3 + DOWN * 0.15)
        lb = Text("fill_opacity=0.15", font="Consolas", font_size=15,
                  color=ORANGE).move_to(RIGHT * 3.3 + DOWN * 2.4)
        self.add_fixed_in_frame_mobjects(la, lb)

        tip = cn("左边实心挡住背面，右边薄到能看见里面的棱", 18, YELLOW)
        tip.to_edge(DOWN, buff=0.4)
        self.add_fixed_in_frame_mobjects(tip)
        self.play(FadeIn(tip), run_time=0.4)
        self.play(FadeIn(a, scale=0.86), FadeIn(b, scale=0.86), run_time=1.8)
        self.wait(1.0)

        tip2 = cn("两个都转起来，透明度差别更清楚", 18, YELLOW)
        tip2.to_edge(DOWN, buff=0.4)
        self.add_fixed_in_frame_mobjects(tip2)
        self.play(FadeOut(tip), run_time=0.25)
        self.play(FadeIn(tip2), run_time=0.25)
        self.play(*[Rotate(m, axis=UP, angle=TAU * 0.35) for m in (a, b)],
                  run_time=2.4)
        self.wait(0.4)

        self.play(FadeOut(tip2), FadeOut(a), FadeOut(b),
                  FadeOut(la), FadeOut(lb), run_time=0.6)
        c = Icosahedron(edge_length=2.3, faces_config={"fill_opacity": 0.95})
        c.faces.set_color(RED)
        c.move_to(LEFT * 3.3 + DOWN * 0.15)
        lc = Text("stroke_width 默认", font="STLiti", font_size=15,
                  color=TEAL).move_to(LEFT * 3.3 + DOWN * 2.4)
        d = Icosahedron(edge_length=2.3,
                        faces_config={"fill_opacity": 0.95, "stroke_width": 0})
        d.faces.set_color(RED)
        d.move_to(RIGHT * 3.3 + DOWN * 0.15)
        ld = Text("stroke_width=0", font="Consolas", font_size=15,
                  color=PINK).move_to(RIGHT * 3.3 + DOWN * 2.4)
        self.add_fixed_in_frame_mobjects(lc, ld)

        tip3 = cn("棱线是 Polygon 的描边，设成 0 就只剩色块", 18, YELLOW)
        tip3.to_edge(DOWN, buff=0.4)
        self.add_fixed_in_frame_mobjects(tip3)
        self.play(FadeIn(tip3), FadeIn(c, scale=0.86), FadeIn(d, scale=0.86),
                  run_time=2.0)
        self.wait(1.4)
