# -*- coding: utf-8 -*-
# 并集 Union
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> UnionDemo

from manim import *


class UnionDemo(Scene):
    def construct(self):
        title = Text("Union：合起来的全部区域", font_size=32).to_edge(UP)
        self.play(Write(title))

        a = Circle(radius=1.7, color=BLUE, fill_opacity=0.5).shift(LEFT * 1.3)
        b = Circle(radius=1.7, color=RED, fill_opacity=0.5).shift(RIGHT * 1.3)
        self.play(FadeIn(a), FadeIn(b))
        self.wait(0.5)

        uni = Union(a, b, color=ORANGE, fill_opacity=0.55)
        self.play(TransformFromCopy(VGroup(a, b), uni), run_time=1.5)
        self.wait(0.6)

        # Union 接收可变参数，三个图形也能求并集
        c = Circle(radius=1.1, color=TEAL, fill_opacity=0.5).shift(UP * 1.6)
        self.play(FadeIn(c))
        uni3 = Union(a, b, c, color=YELLOW, fill_opacity=0.5)
        self.play(Transform(uni, uni3), run_time=1.2)
        note = Text("Union(*vmobjects) 支持三个以上图形",
                    font_size=21, color=YELLOW).to_edge(DOWN, buff=0.35)
        self.play(Write(note), run_time=0.8)
        self.wait(1.0)
