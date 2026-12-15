# -*- coding: utf-8 -*-
"""官方 MobjectPlacement 复现：绝对 / 相对 / 对齐边三种定位，并标出落点。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class PlacementOfficial(Scene):
    def construct(self):
        title = cn("三种定位：绝对 / 相对 / 对齐边", 30).to_edge(UP, buff=0.3)
        self.play(FadeIn(title), run_time=0.4)

        circle = Circle(radius=1, color=RED)
        self.play(Create(circle), run_time=0.5)
        c0 = cap("circle.move_to(LEFT * 2)", "圆心落到 (-2, 0)，参数就是绝对坐标")
        self.play(FadeIn(c0), run_time=0.3)
        self.play(circle.animate.move_to(LEFT * 2), run_time=0.9)
        d0 = Dot(circle.get_center(), color=RED)
        t0 = cn("(-2, 0)", 16, RED).next_to(d0, DOWN, buff=0.1)
        self.play(FadeIn(d0), FadeIn(t0), run_time=0.3)
        self.wait(0.7)
        self.play(FadeOut(c0), run_time=0.3)

        square = Square(side_length=2, color=WHITE).move_to(RIGHT * 3.4)
        self.play(Create(square), run_time=0.5)
        c1 = cap("square.next_to(circle, LEFT)",
                 "贴到圆的左边，默认只留 0.25 的缝")
        self.play(FadeIn(c1), run_time=0.3)
        self.play(square.animate.next_to(circle, LEFT), run_time=0.9)
        d1 = Dot(square.get_center(), color=WHITE)
        t1 = cn("(-4.25, 0)", 16, WHITE).next_to(d1, DOWN, buff=0.1)
        self.play(FadeIn(d1), FadeIn(t1), run_time=0.3)
        self.wait(0.7)
        self.play(FadeOut(c1), run_time=0.3)

        triangle = Triangle(color=TEAL).move_to(RIGHT * 3.2 + UP * 1.7)
        self.play(Create(triangle), run_time=0.5)
        c2 = cap("triangle.align_to(circle, LEFT)",
                 "只把左边界拉平，三角形仍停在圆上方")
        self.play(FadeIn(c2), run_time=0.3)
        self.play(triangle.animate.align_to(circle, LEFT), run_time=1.1)
        line = DashedLine([-3, -1.9, 0], [-3, 2.6, 0], color=YELLOW)
        lab = cn("左边界 x=-3 重合", 16, YELLOW).next_to([-3, -2.1, 0], LEFT,
                                                        buff=0.12)
        self.play(Create(line), FadeIn(lab), run_time=0.5)
        self.wait(0.8)
        self.play(FadeOut(c2), run_time=0.3)

        c3 = cap("align_to  vs  move_to",
                 "align_to 只改 x 轴，三角形中心仍在 y=1.7，悬在圆上方", TEAL_C)
        self.play(FadeIn(c3), run_time=0.4)
        self.play(FadeOut(line), FadeOut(lab), run_time=0.3)
        self.wait(2.2)
