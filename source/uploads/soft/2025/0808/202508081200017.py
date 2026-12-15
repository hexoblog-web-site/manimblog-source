# -*- coding: utf-8 -*-
# 对称差 Exclusion
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> ExclusionDemo

from manim import *


class ExclusionDemo(Scene):
    def construct(self):
        title = Text("Exclusion：去掉重叠的对称差", font_size=32).to_edge(UP)
        self.play(Write(title))

        a = Circle(radius=1.8, color=BLUE, fill_opacity=0.5).shift(LEFT * 0.9)
        b = Circle(radius=1.8, color=RED, fill_opacity=0.5).shift(RIGHT * 0.9)
        self.play(FadeIn(a), FadeIn(b))
        self.wait(0.5)

        exc = Exclusion(a, b, color=PINK, fill_opacity=0.8)
        self.play(TransformFromCopy(VGroup(a, b), exc), run_time=1.5)
        self.play(FadeOut(a), FadeOut(b), run_time=0.6)
        self.wait(0.3)

        # 对称差 = 并集 减 交集
        note1 = Text("对称差 = 并集 − 交集", font_size=23,
                     color=YELLOW).to_edge(DOWN)
        note2 = Text("只属于一个图形的区域，重叠部分被挖掉",
                     font_size=19).next_to(note1, UP, buff=0.2)
        self.play(Write(note1), Write(note2), run_time=0.9)
        self.wait(1.0)
