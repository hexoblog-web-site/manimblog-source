# -*- coding: utf-8 -*-
# 交集 Intersection
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> IntersectionDemo

from manim import *


class IntersectionDemo(Scene):
    def construct(self):
        title = Text("Intersection：重叠的那部分", font_size=32).to_edge(UP)
        self.play(Write(title))

        a = Circle(radius=1.8, color=BLUE, fill_opacity=0.5).shift(LEFT * 0.9)
        b = Circle(radius=1.8, color=RED, fill_opacity=0.5).shift(RIGHT * 0.9)
        self.play(FadeIn(a), FadeIn(b))
        self.wait(0.5)

        inter = Intersection(a, b, color=GREEN, fill_opacity=0.8)
        self.play(TransformFromCopy(VGroup(a, b), inter), run_time=1.5)
        self.wait(0.6)

        note = Text("结果是一个新的 VMobject，原来的蓝圆红圆没被改动",
                    font_size=21, color=YELLOW).to_edge(DOWN)
        self.play(Write(note), run_time=0.8)
        self.wait(1.2)
