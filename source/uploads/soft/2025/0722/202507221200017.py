# -*- coding: utf-8 -*-
"""160-5 use_z_index=False：彻底退回 add 顺序。"""
from manim import *


def trio():
    ci = Circle(radius=1.45, fill_opacity=1).set_fill(BLUE, 1)
    ci.set_stroke(width=0).move_to([-0.55, 0.25, 0])
    sq = Square(side_length=2.1, fill_opacity=1).set_fill(YELLOW, 1)
    sq.set_stroke(width=0).move_to([0.35, -0.25, 0])
    tr = Triangle(fill_opacity=1).set_fill(RED, 1)
    tr.set_stroke(width=0).scale(1.85).move_to([0.55, 0.75, 0])
    return ci, sq, tr


class UseZIndexDemo(Scene):
    def construct(self):
        ci, sq, tr = trio()
        # z 故意反着设：最早 add 的圆 z 最大
        ci.set_z_index(3)
        sq.set_z_index(2)
        tr.set_z_index(1)
        VGroup(ci, sq, tr).move_to([1.7, -0.2, 0])
        self.add(ci, sq, tr)

        t1 = Text("use_z_index = True", font_size=28, color=GREEN)
        t1.move_to([-4.15, 1.6, 0])
        t2 = Text("圆的 z 最大，压在最上面", font_size=22, color=GREY_A)
        t2.next_to(t1, DOWN, buff=0.25)
        self.play(FadeIn(t1), FadeIn(t2), run_time=0.7)
        self.wait(1.7)

        # 关掉 z 排序：完全按 add 的顺序
        self.camera.use_z_index = False
        t3 = Text("use_z_index = False", font_size=28, color=RED)
        t3.move_to([-4.15, 1.6, 0])
        t4 = Text("z 不再参与排序，三角回到最上面", font_size=22, color=GREY_B)
        t4.next_to(t3, DOWN, buff=0.25)
        self.play(Transform(t1, t3), Transform(t2, t4), run_time=0.6)
        self.wait(2.0)
