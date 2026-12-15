# -*- coding: utf-8 -*-
"""核心示例：256×256 uint8 灰度渐变数组 -> ImageMobject -> 绿框。"""
from manim import *
import numpy as np


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ArrayToImage(Scene):
    def construct(self):
        title = cn("数组直接变图像：256×256 灰度渐变", 26).to_edge(
            UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        n = 256
        arr = np.uint8(
            [[i * 256 / n for i in range(n)] for _ in range(n)]
        )
        image = ImageMobject(arr).scale(2)
        frame = SurroundingRectangle(image, color=GREEN)
        self.play(FadeIn(image), run_time=1.4)
        self.play(Create(frame), run_time=0.8)

        c0 = cap("np.uint8([[i*256/n ...]])",
                 "每行 256 个像素：i 是列号，左黑右白")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.6)
        self.play(FadeOut(c0), run_time=0.3)

        c1 = cap("ImageMobject(arr).scale(2)",
                 "2D 灰度自动补成 RGBA；scale(2) 只是放大", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.5)
        self.play(FadeOut(c1), run_time=0.3)

        c2 = cap("SurroundingRectangle(image, color=GREEN)",
                 "按包围盒加框，buff 默认 0.1 向外扩", TEAL_C)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(1.5)
