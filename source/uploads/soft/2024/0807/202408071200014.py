# -*- coding: utf-8 -*-
"""Union：三形状并集，VGroup 必须解包，少传对象直接报错。"""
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


class UnionDemo(Scene):
    def construct(self):
        title = head("Union", "并集：合成一块")
        sub = cn("把多个图形合成一个外轮廓，内部接缝全部消失", 21, GREY_A)
        sub.next_to(title, DOWN, buff=0.18)
        self.play(FadeIn(title), run_time=0.7)
        self.play(FadeIn(sub, shift=DOWN * 0.1), run_time=0.5)

        sq = Square(side_length=2.2, color=BLUE, fill_opacity=0.18,
                    stroke_width=4).move_to([-3.7, 0.55, 0])
        ci = Circle(radius=0.95, color=YELLOW, fill_opacity=0.18,
                    stroke_width=4).move_to([-2.5, 1.1, 0])
        tri = Triangle(color=TEAL, fill_opacity=0.18, stroke_width=4)
        tri.scale(0.98).move_to([-3.6, -0.2, 0])
        shapes = VGroup(sq, ci, tri)
        self.play(Create(sq), run_time=0.7)
        self.play(Create(ci), run_time=0.7)
        self.play(Create(tri), run_time=0.7)
        self.wait(0.3)

        res = Union(*shapes, color=BLUE_B, fill_opacity=0.78,
                    stroke_width=5).move_to([2.9, -0.1, 0])
        arrow = Arrow([-1.25, -0.1, 0], [0.75, -0.1, 0], buff=0.12,
                      color=GREY_B, stroke_width=3,
                      max_tip_length_to_length_ratio=0.14)
        self.play(GrowArrow(arrow), run_time=0.6)
        self.play(FadeIn(res), run_time=1.0)

        c0 = cap("Union(*shapes, fill_opacity=0.78)",
                 "三个图形焊成一块，内部的边都不见了")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c0), run_time=0.3)

        try:
            Union(shapes)
            note = "no error"
        except Exception as e:
            note = str(e)
        tips = VGroup(
            mono("Union(shapes)", 17, RED),
            mono(note, 14, RED),
            mono("Union(*shapes)", 17, GREEN),
        ).arrange(DOWN, buff=0.16).next_to(res, DOWN, buff=0.4)
        self.play(FadeIn(tips), run_time=0.6)

        c1 = cap("VGroup 要解包", "整组当参数传进去只算一个对象，会报错", ORANGE)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(2.2)
