# -*- coding: utf-8 -*-
"""move_to 认坐标 vs shift 认位移：同一串调用，落点完全不同。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


def show(old, value, color=YELLOW):
    new = mono("x = %.2f" % value, 21, color).move_to(old)
    return Transform(old, new)


class MoveToVsShift(Scene):
    def construct(self):
        title = cn("move_to 认坐标，shift 认位移", 28).to_edge(UP, buff=0.28)
        self.play(FadeIn(title), run_time=0.4)

        a = Circle(radius=0.9, color=BLUE).move_to([0, 1.8, 0])
        va = mono("x = 0.00", 22, BLUE).move_to([4.4, 1.8, 0])
        la = mono("move_to", 20, BLUE).move_to([6.05, 1.8, 0])
        self.play(Create(a), FadeIn(va), FadeIn(la), run_time=0.6)

        c0 = cap("a.move_to(LEFT * 2)", "绝对：圆心直接去 x=-2，和当前在哪无关", BLUE)
        self.play(FadeIn(c0), run_time=0.3)
        self.play(a.animate.move_to(LEFT * 2), run_time=0.9)
        self.play(show(va, a.get_center()[0], BLUE), run_time=0.2)
        self.wait(0.5)

        c1 = cap("a.move_to(LEFT * 4)", "换个数就换落点，每次都是重新指定", BLUE)
        self.play(Transform(c0, c1), run_time=0.3)
        self.play(a.animate.move_to(LEFT * 4), run_time=0.8)
        self.play(show(va, a.get_center()[0], BLUE), run_time=0.2)
        self.wait(0.5)

        c2 = cap("a.move_to(LEFT * 2)", "回到同一个参数，就回到同一个位置", BLUE)
        self.play(Transform(c0, c2), run_time=0.3)
        self.play(a.animate.move_to(LEFT * 2), run_time=0.8)
        self.play(show(va, a.get_center()[0], BLUE), run_time=0.2)
        self.wait(0.6)
        self.play(FadeOut(c0), run_time=0.3)

        b = Square(side_length=1.6, color=GREEN).move_to([0, -1.6, 0])
        vb = mono("x = 0.00", 22, GREEN).move_to([4.4, -1.6, 0])
        lb = mono("shift", 20, GREEN).move_to([6.05, -1.6, 0])
        self.play(Create(b), FadeIn(vb), FadeIn(lb), run_time=0.6)

        c3 = cap("b.shift(LEFT * 2)", "相对：从当前位置再往左挪 2，不是跳过去", GREEN)
        self.play(FadeIn(c3), run_time=0.3)
        self.play(b.animate.shift(LEFT * 2), run_time=0.8)
        self.play(show(vb, b.get_center()[0], GREEN), run_time=0.2)
        self.wait(0.5)

        c4 = cap("b.shift(LEFT * 2)", "再调一次就再挪 2，位移会累加", GREEN)
        self.play(Transform(c3, c4), run_time=0.3)
        self.play(b.animate.shift(LEFT * 2), run_time=0.8)
        self.play(show(vb, b.get_center()[0], GREEN), run_time=0.2)
        self.wait(0.6)
        self.play(FadeOut(c3), run_time=0.3)

        c5 = cap("move_to = absolute   shift = delta",
                 "同样两次 LEFT*2：move_to 停在 -2，shift 停在 -4", TEAL_C)
        self.play(FadeIn(c5), run_time=0.4)
        self.wait(2.0)
