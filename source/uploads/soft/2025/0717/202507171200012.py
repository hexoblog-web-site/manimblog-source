# -*- coding: utf-8 -*-
"""159-3 TransformFromCopy：原对象留着，副本从它身上长出来。"""
from manim import *


class FromCopyDemo(Scene):
    def construct(self):
        sq = Square(side_length=1.8, color=BLUE, stroke_width=7)
        sq.move_to([-3.4, 0, 0])
        ci = Circle(radius=1.05, color=YELLOW, stroke_width=7)
        ci.move_to([2.6, 0, 0])

        self.add(sq)
        sq.save_state()
        t1 = Text("只有方块在场景里", font_size=26, color=BLUE)
        t1.to_edge(UP, buff=0.5)
        self.play(FadeIn(t1), run_time=0.6)
        self.wait(0.8)

        t2 = Text("TransformFromCopy(方块, 圆)", font_size=26, color=GREY_A)
        t2.to_edge(DOWN, buff=0.55)
        self.play(FadeIn(t2), run_time=0.5)
        self.play(TransformFromCopy(sq, ci), run_time=2.0)
        t1b = Text("方块留着，圆也进了场景", font_size=26, color=YELLOW)
        t1b.to_edge(UP, buff=0.5)
        self.play(Transform(t1, t1b), run_time=0.5)
        self.wait(1.2)

        note = Text("方块原地不动，圆从方块的位置长出来", font_size=24,
                    color=GREEN)
        note.to_edge(DOWN, buff=0.55)
        self.play(Transform(t2, note), run_time=0.5)
        self.wait(1.5)

        # 再来一层：从圆再复制出一个三角
        tr = Triangle(color=RED, stroke_width=7).scale(1.1)
        tr.move_to([-0.4, 2.0, 0])
        t3 = Text("还能接着复制：圆 → 三角", font_size=24, color=RED)
        t3.to_edge(DOWN, buff=0.55)
        self.play(Transform(t2, t3), run_time=0.4)
        self.play(TransformFromCopy(ci, tr), run_time=1.9)
        t4 = Text("三个对象都在场景里了", font_size=24, color=GREY_A)
        t4.to_edge(UP, buff=0.5)
        self.play(Transform(t1, t4), run_time=0.4)
        self.wait(1.3)
