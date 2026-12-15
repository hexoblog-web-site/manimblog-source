# -*- coding: utf-8 -*-
"""160-1 默认层级：z_index 全是 0 时，按 add 的顺序画。"""
from manim import *


def trio():
    ci = Circle(radius=1.45, fill_opacity=1).set_fill(BLUE, 1)
    ci.set_stroke(width=0).move_to([-0.55, 0.25, 0])
    sq = Square(side_length=2.1, fill_opacity=1).set_fill(YELLOW, 1)
    sq.set_stroke(width=0).move_to([0.35, -0.25, 0])
    tr = Triangle(fill_opacity=1).set_fill(RED, 1)
    tr.set_stroke(width=0).scale(1.85).move_to([0.55, 0.75, 0])
    return ci, sq, tr


class AddOrderDemo(Scene):
    def construct(self):
        ci, sq, tr = trio()
        world = VGroup(ci, sq, tr).move_to([1.9, -0.2, 0])

        head = Text("z_index 全是 0", font_size=30, color=GREY_A)
        head.move_to([-4.3, 2.6, 0])
        self.play(FadeIn(head), run_time=0.6)

        rows = [
            ("1  add(圆)", "第一层，最下面", BLUE),
            ("2  add(方)", "压在圆上面", YELLOW),
            ("3  add(三角)", "最后一层，最上面", RED),
        ]
        objs = [ci, sq, tr]
        texts = []
        for i, (t1, t2, col) in enumerate(rows):
            t = Text(t1, font_size=26, color=col)
            t.move_to([-4.35, 1.5 - i * 1.1, 0])
            sub = Text(t2, font_size=19, color=GREY_B)
            sub.next_to(t, DOWN, buff=0.16, aligned_edge=LEFT)
            grp = VGroup(t, sub)
            texts.append(grp)
            self.play(FadeIn(objs[i], scale=0.9), FadeIn(grp), run_time=0.9)
            self.wait(0.4)

        tip = Text("后 add 的盖住先 add 的", font_size=26, color=YELLOW)
        tip.move_to([-4.3, -2.4, 0])
        self.play(FadeIn(tip), run_time=0.6)
        self.wait(2.0)
