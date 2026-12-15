# -*- coding: utf-8 -*-
"""面不是独立存的：update_faces 每帧从 graph 顶点重建，顶点动面才动。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


class VertexRebuild(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=70 * DEGREES, theta=-90 * DEGREES)
        title = cn("面跟着顶点走，靠的是每帧重建", 26).to_edge(UP, buff=0.3)
        sub = Text("add_updater(self.update_faces)", font="Consolas",
                   font_size=16, color=GREY_B).next_to(title, DOWN, buff=0.12)
        self.add_fixed_in_frame_mobjects(title, sub)

        left = Tetrahedron(edge_length=2.1)
        left.faces.set_color(TEAL)
        left.clear_updaters()
        left.move_to(LEFT * 3.3 + DOWN * 0.1)

        right = Tetrahedron(edge_length=2.1)
        right.faces.set_color(TEAL)
        right.move_to(RIGHT * 3.3 + DOWN * 0.1)

        lab_l = Text("no updater", font="Consolas", font_size=16,
                     color=PINK).move_to(LEFT * 3.3 + DOWN * 1.85)
        lab_r = Text("updater on", font="Consolas", font_size=16,
                     color=GREEN).move_to(RIGHT * 3.3 + DOWN * 1.85)
        self.add_fixed_in_frame_mobjects(lab_l, lab_r)

        self.add(left, right)
        tip = cn("同一个顶点往外拉，两边各走一步", 18, YELLOW)
        tip.to_edge(DOWN, buff=0.4)
        self.add_fixed_in_frame_mobjects(tip)
        self.play(FadeIn(tip), run_time=0.4)
        self.wait(0.8)

        vl = left.graph.vertices[0]
        vr = right.graph.vertices[0]
        self.play(vl.animate.shift(UP * 2.0 + LEFT * 1.3),
                  vr.animate.shift(UP * 2.0 + LEFT * 1.3), run_time=2.6)
        self.wait(0.6)

        tip2 = cn("左：小球飞走，面留在原地；右：三个面被一起拉长", 17, YELLOW)
        tip2.to_edge(DOWN, buff=0.4)
        self.add_fixed_in_frame_mobjects(tip2)
        self.play(FadeOut(tip), run_time=0.25)
        self.play(FadeIn(tip2), run_time=0.25)
        self.wait(1.4)
