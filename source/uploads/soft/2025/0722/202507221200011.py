# -*- coding: utf-8 -*-
"""160-3 bring_to_front 靠的是重新 add，改不了 z 的高低。"""
from manim import *


def trio():
    ci = Circle(radius=1.45, fill_opacity=1).set_fill(BLUE, 1)
    ci.set_stroke(width=0).move_to([-0.55, 0.25, 0])
    sq = Square(side_length=2.1, fill_opacity=1).set_fill(YELLOW, 1)
    sq.set_stroke(width=0).move_to([0.35, -0.25, 0])
    tr = Triangle(fill_opacity=1).set_fill(RED, 1)
    tr.set_stroke(width=0).scale(1.85).move_to([0.55, 0.75, 0])
    return ci, sq, tr


class BringToFrontDemo(Scene):
    def construct(self):
        ci, sq, tr = trio()
        VGroup(ci, sq, tr).move_to([1.9, -0.2, 0])
        self.add(ci, sq, tr)

        t1 = Text("三个对象 z 都是 0", font_size=27, color=GREY_A)
        t1.move_to([-4.25, 2.0, 0])
        self.play(FadeIn(t1), run_time=0.6)
        self.wait(0.7)

        # 第一步：z 相同时，重新 add 能把它提到最前
        t2 = Text("bring_to_front(圆)", font_size=25, color=BLUE)
        t2.move_to([-4.25, 1.1, 0])
        self.play(FadeIn(t2), run_time=0.5)
        self.bring_to_front(ci)
        self.wait(1.3)

        t3 = Text("内部就是再 add 一次", font_size=21, color=GREY_B)
        t3.next_to(t2, DOWN, buff=0.16)
        self.play(FadeIn(t3), run_time=0.5)
        self.wait(0.8)

        # 第二步：z 不同时，同一个调用失效
        t4 = Text("把圆的 z 设成 -1，再调一次", font_size=24, color=YELLOW)
        t4.move_to([-4.25, -0.9, 0])
        self.play(FadeIn(t4), run_time=0.5)
        ci.set_z_index(-1)
        self.wait(0.9)
        self.bring_to_front(ci)
        self.wait(1.2)

        t5 = Text("圆还是沉在下面：z 的优先级更高", font_size=22, color=RED)
        t5.move_to([-4.25, -2.3, 0])
        self.play(FadeIn(t5), run_time=0.6)
        self.wait(1.6)
