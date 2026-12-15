# -*- coding: utf-8 -*-
"""Circle 默认没有填充：fill_opacity=0，set_fill(0) 只是关掉填充。"""
from manim import *

INK = "#1E293B"
SUB = "#475569"
BG = "#F5F8FD"
BLUE = "#2563EB"
ROSE = "#E11D48"
TEAL = "#0E9F9F"


def cn(txt, size=18, color=INK):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=BLUE):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=BLUE):
    return VGroup(mono(code, 18, color), cn(text, 17, SUB)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.28)


def tag(txt, color=SUB, size=15):
    return Text(txt, font="Consolas", font_size=size, color=color)


class CircleHollow(Scene):
    def construct(self):
        self.camera.background_color = BG
        title = cn("第一步：Circle 默认就是空心圈", 28).to_edge(UP, buff=0.3)
        self.play(FadeIn(title), run_time=0.5)

        left = Circle(radius=1.2, color=BLUE).shift(LEFT * 3.2 + UP * 0.35)
        right = Circle(radius=1.2, color=ROSE, fill_opacity=1).shift(
            RIGHT * 3.2 + UP * 0.35)
        lt = tag("fill_opacity = 0").next_to(left, DOWN, buff=0.35)
        rt = tag("fill_opacity = 1").next_to(right, DOWN, buff=0.35)
        self.play(Create(left), FadeIn(lt), run_time=0.8)
        self.play(FadeIn(right), FadeIn(rt), run_time=0.8)

        c0 = cap("Circle(radius=1.2)",
                 "源码里 fill_opacity 默认 0、stroke_width 默认 4")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.6)
        self.play(FadeOut(c0), run_time=0.3)

        c1 = cap("right.set_fill(opacity=0)",
                 "填充归零，描边宽度一点没变，实心圆退回空心圈")
        self.play(right.animate.set_fill(opacity=0), run_time=1.2)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.6)
        self.play(FadeOut(c1), run_time=0.3)

        c2 = cap("left.set_stroke(width=10)",
                 "环的粗细由描边宽度决定，不是由半径决定", TEAL)
        self.play(left.animate.set_stroke(width=10), run_time=1.2)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(1.8)
