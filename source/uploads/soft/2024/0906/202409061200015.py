# -*- coding: utf-8 -*-
"""align_to 只改一个轴；想中心对齐得用 move_to；省略方向等于空操作。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class AlignToEdge(Scene):
    def construct(self):
        title = cn("align_to 只对齐一条边", 28).to_edge(UP, buff=0.28)
        self.play(FadeIn(title), run_time=0.4)

        c1 = Circle(radius=1, color=RED).move_to([-3.4, 1.2, 0])
        t1 = Triangle(color=TEAL).move_to([0.6, -2.2, 0])
        self.play(FadeIn(c1), FadeIn(t1), run_time=0.6)

        c0 = cap("t1.align_to(c1, LEFT)", "只把左边的 x 拉平，上下位置不动")
        self.play(FadeIn(c0), run_time=0.3)
        self.play(t1.animate.align_to(c1, LEFT), run_time=1.1)
        line = DashedLine([-4.4, -2.8, 0], [-4.4, 2.4, 0], color=YELLOW)
        lab = cn("左边界 x=-4.4", 16, YELLOW).move_to([-3.3, 2.75, 0])
        self.play(Create(line), FadeIn(lab), run_time=0.5)
        self.wait(1.3)
        self.play(FadeOut(line), FadeOut(lab), run_time=0.3)

        c2 = Circle(radius=1, color=RED).move_to([3.4, 1.2, 0])
        t2 = Triangle(color=ORANGE)
        self.play(FadeIn(c2), FadeIn(t2), run_time=0.5)
        c1n = cap("t2.move_to(c2.get_center())",
                 "对齐包围盒中心：三角与圆同心，三个角探出圆外", ORANGE)
        self.play(Transform(c0, c1n), run_time=0.3)
        self.play(t2.animate.move_to(c2.get_center()), run_time=1.0)
        self.wait(1.4)
        self.play(FadeOut(c0), run_time=0.3)

        c2n = cap("t2.align_to(c2)", "省略方向 = ORIGIN，一个坐标轴都不改", PINK)
        self.play(FadeIn(c2n), run_time=0.3)
        t2.align_to(c2)
        note = cn("调用了，但位置没变", 18, PINK).next_to(c2, DOWN, buff=0.4)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(1.6)
        self.play(FadeOut(c2n), run_time=0.3)

        c3 = cap("align_to(ref, direction)",
                 "左右对齐用 LEFT/RIGHT，上下用 UP/DOWN；省略方向等于空操作", TEAL_C)
        self.play(FadeIn(c3), run_time=0.4)
        self.wait(2.2)
