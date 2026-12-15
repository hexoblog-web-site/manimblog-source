# -*- coding: utf-8 -*-
"""160-2 z_index 压过 add 顺序：先加的也能在最上面。"""
from manim import *


def trio():
    ci = Circle(radius=1.45, fill_opacity=1).set_fill(BLUE, 1)
    ci.set_stroke(width=0).move_to([-0.55, 0.25, 0])
    sq = Square(side_length=2.1, fill_opacity=1).set_fill(YELLOW, 1)
    sq.set_stroke(width=0).move_to([0.35, -0.25, 0])
    tr = Triangle(fill_opacity=1).set_fill(RED, 1)
    tr.set_stroke(width=0).scale(1.85).move_to([0.55, 0.75, 0])
    return ci, sq, tr


class ZIndexDemo(Scene):
    def construct(self):
        ci, sq, tr = trio()
        VGroup(ci, sq, tr).move_to([1.9, -0.2, 0])

        head = Text("z_index 不再是 0", font_size=30, color=GREY_A)
        head.move_to([-4.3, 2.6, 0])
        self.play(FadeIn(head), run_time=0.6)

        # 还是按 圆 → 方 → 三角 的顺序 add
        self.play(FadeIn(ci), run_time=0.6)
        self.play(FadeIn(sq), run_time=0.6)
        self.play(FadeIn(tr), run_time=0.6)
        self.wait(0.5)

        # 给三个对象设 z：圆最高
        zs = [(ci, 3, BLUE, "圆  z=3"), (sq, 2, YELLOW, "方  z=2"),
              (tr, 1, RED, "三角 z=1")]
        lines = []
        for i, (obj, z, col, name) in enumerate(zs):
            obj.set_z_index(z)
            t = Text(name, font_size=24, color=col)
            t.move_to([-4.35, 1.4 - i * 1.0, 0])
            lines.append(t)
            self.play(FadeIn(t), run_time=0.45)
        self.wait(0.7)

        tip = Text("z 大的后画，压在 z 小的上面", font_size=25, color=GREEN)
        tip.move_to([-4.3, -2.5, 0])
        self.play(FadeIn(tip), run_time=0.6)
        self.wait(0.6)

        # 反证：把圆的 z 调到最小
        note = Text("把三角的 z 调到 5 试试", font_size=24, color=GREY_A)
        note.move_to([-4.3, -2.5, 0])
        self.play(Transform(tip, note), run_time=0.5)
        tr.set_z_index(5)
        self.wait(1.4)
