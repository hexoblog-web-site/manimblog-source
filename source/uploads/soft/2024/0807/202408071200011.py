# -*- coding: utf-8 -*-
"""Intersection：三圆求交，内部按两两顺序折叠，少于两个直接报错。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def head(en, zh, size=36, color=BLUE_B):
    return VGroup(mono(en, size, color), cn(zh, size - 3)).arrange(
        RIGHT, buff=0.3).to_edge(UP, buff=0.34)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.22)


class IntersectionDemo(Scene):
    def construct(self):
        title = head("Intersection", "交集：公共区域")
        sub = cn("可以传两个或更多图形，留下所有图形都覆盖的部分", 21, GREY_A)
        sub.next_to(title, DOWN, buff=0.18)
        self.play(FadeIn(title), run_time=0.7)
        self.play(FadeIn(sub, shift=DOWN * 0.1), run_time=0.5)

        c1 = Circle(radius=1.5, color=BLUE, stroke_width=4,
                    fill_opacity=0.1).move_to([-3.5, 0.70, 0])
        c2 = Circle(radius=1.5, color=YELLOW, stroke_width=4,
                    fill_opacity=0.1).move_to([-4.32, -0.72, 0])
        c3 = Circle(radius=1.5, color=TEAL, stroke_width=4,
                    fill_opacity=0.1).move_to([-2.68, -0.72, 0])
        self.play(Create(c1), run_time=0.7)
        self.play(Create(c2), run_time=0.7)
        self.play(Create(c3), run_time=0.7)
        self.wait(0.3)

        res = Intersection(c1, c2, c3, color=GREEN, fill_opacity=0.92,
                           stroke_width=4)
        self.play(FadeIn(res, scale=0.6), run_time=1.0)

        try:
            Intersection(c1)
            err = "no error"
        except Exception as e:
            err = str(e)
        panel = VGroup(
            mono("Intersection(c1)", 19, RED),
            cn("只传一个对象", 19, GREY_A),
            mono("ValueError:", 17, RED),
            mono(err, 15, RED),
            cn("至少两个对象", 19, GREY_A),
        ).arrange(DOWN, buff=0.16).move_to([3.35, -0.1, 0])
        frame = SurroundingRectangle(panel, color=RED, buff=0.28,
                                     stroke_width=2, stroke_opacity=0.6)
        self.play(Create(frame), run_time=0.5)
        self.play(FadeIn(panel), run_time=0.8)

        c0 = cap("Intersection(c1, c2, c3)",
                 "三个圆的公共部分，绿色那块就是交集")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.9)
        self.play(FadeOut(c0), run_time=0.3)
        c1t = cap("> 2 个参数时逐个折叠", "先两两求交，再拿结果与下一个求交", ORANGE)
        self.play(FadeIn(c1t), run_time=0.5)
        self.wait(2.2)
