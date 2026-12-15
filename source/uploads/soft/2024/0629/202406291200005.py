# -*- coding: utf-8 -*-
"""070 支0: 四个类的真实继承关系与签名 —— 不是并列，是三层继承链。"""
from manim import *


class ClassHierarchy(Scene):
    def construct(self):
        kw = dict(font="STLiti")
        title = Text("四个类不是并列，是一条继承链", font_size=38, color=RED, **kw).to_edge(UP, buff=0.35)
        rule = Line(LEFT * 6.8, RIGHT * 6.8, color=BLUE_B, stroke_width=3).next_to(title, DOWN, buff=0.18)
        self.play(FadeIn(title), FadeIn(rule), run_time=0.7)

        # 左：Polygram 家族；右：Regular 家族；底部共同祖先
        def box(text, color, fs=26):
            t = Text(text, font_size=fs, color=color, font="Consolas")
            return SurroundingRectangle(t, color=color, buff=0.18).set_fill(color, opacity=0.12), t

        b1, t1 = box("Polygon", BLUE)
        b2, t2 = box("RegularPolygon", YELLOW)
        g1 = VGroup(b1, t1).shift(UP * 1.9 + LEFT * 3.2)
        g2 = VGroup(b2, t2).shift(UP * 1.9 + RIGHT * 3.2)

        b3, t3 = box("Polygram", GREEN)
        b4, t4 = box("RegularPolygram", ORANGE)
        g3 = VGroup(b3, t3).shift(UP * 0.2 + LEFT * 3.2)
        g4 = VGroup(b4, t4).shift(UP * 0.2 + RIGHT * 3.2)

        b5, t5 = box("VMobject", GREY_A)
        g5 = VGroup(b5, t5).shift(DOWN * 1.8)

        a1 = Arrow(g1.get_bottom(), g3.get_top(), buff=0.08, color=BLUE, stroke_width=3)
        a2 = Arrow(g2.get_bottom(), g4.get_top(), buff=0.08, color=YELLOW, stroke_width=3)
        a3 = Arrow(g3.get_bottom(), g5.get_top() + LEFT * 1.6, buff=0.08, color=GREEN, stroke_width=3)
        a4 = Arrow(g4.get_bottom(), g5.get_top() + RIGHT * 1.6, buff=0.08, color=ORANGE, stroke_width=3)

        self.play(FadeIn(g3, shift=RIGHT * 0.2), FadeIn(g4, shift=LEFT * 0.2), run_time=0.6)
        self.play(FadeIn(a3), FadeIn(a4), FadeIn(g5), run_time=0.6)
        self.play(FadeIn(g1, shift=DOWN * 0.2), FadeIn(g2, shift=DOWN * 0.2), run_time=0.6)
        self.play(FadeIn(a1), FadeIn(a2), run_time=0.5)
        self.wait(0.4)

        note = Text("Polygon 就是 Polygram 的子类；RegularPolygon 继承 RegularPolygram",
                    font_size=20, color=TEAL, **kw).to_edge(DOWN, buff=0.28)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(2.0)
