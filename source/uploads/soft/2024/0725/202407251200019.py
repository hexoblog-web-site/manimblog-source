# -*- coding: utf-8 -*-
"""支4：Cutout 是对称差——孔洞超出主体的部分会被"加"回来（源码 docstring 警告）。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class CutoutSymmetricDiff(Scene):
    def construct(self):
        title = cn("Cutout 是对称差，不是简单挖洞", 26).to_edge(UP, buff=0.26)
        main = Square(side_length=3.2, color=BLUE_C)
        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(main), run_time=1.0)
        c0 = cap("main = Square(side_length=3.2)",
                 "主体是一个 3.2 边长的正方形", YELLOW_C)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.2)

        # 孔洞完全在内部：正常挖洞
        inside = Circle(radius=0.8, color=GREEN_C).shift(UP * 0.7)
        cut1 = Cutout(main, inside, fill_opacity=1, color=BLUE_D)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("Cutout(main, inside)",
                 "孔洞完全在内部 → 正常挖出圆洞", GREEN_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.play(Transform(main, cut1), run_time=1.2)
        self.wait(1.4)
        self.play(FadeOut(c1), run_time=0.3)

        # 孔洞超出主体：超出部分被加回来
        outside = Circle(radius=1.1).shift(RIGHT * 2.4)
        cut2 = Cutout(Square(side_length=3.2), outside,
                      fill_opacity=1, color=BLUE_D)
        outline = Square(side_length=3.2, color=GREY_B, stroke_width=2)
        self.play(Transform(main, cut2), FadeIn(outline), run_time=1.2)
        c2 = cap("Cutout(main, outside)",
                 "孔洞越界 → 超出部分被加上去（对称差）", RED_C)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(1.8)
