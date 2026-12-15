# -*- coding: utf-8 -*-
"""行序：数组第 0 行就是画面顶行；对比水平渐变与垂直渐变。"""
from manim import *
import numpy as np


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class RowOrder(Scene):
    def construct(self):
        title = cn("数组行序：第 0 行在画面顶部", 26).to_edge(
            UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        n = 256
        # i 沿列变化：每行相同，左黑右白（原稿写法）
        horiz = np.uint8(
            [[i * 256 / n for i in range(n)] for _ in range(n)]
        )
        # 每行恒定、行号递增：上黑下白
        vert = np.uint8(
            [[row * 256 / n for _ in range(n)] for row in range(n)]
        )
        im_l = ImageMobject(horiz).scale(1.4).shift(LEFT * 2.3)
        im_r = ImageMobject(vert).scale(1.4).shift(RIGHT * 2.3)
        self.play(FadeIn(im_l, im_r), run_time=1.2)

        lab_l = cn("i 是列号：左黑右白", 18).next_to(im_l, UP, buff=0.25)
        lab_r = cn("row 是行号：上黑下白", 18).next_to(im_r, UP, buff=0.25)
        self.play(FadeIn(lab_l, lab_r), run_time=0.5)

        c0 = cap("arr[0] -> image top",
                 "数组第 0 行是顶行，不是数学 y=0 的方向", TEAL_C)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c0), run_time=0.3)

        c1 = cap("arr.shape = (rows, cols)",
                 "第一维是行、第二维是列，别和坐标 y 混", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.5)
