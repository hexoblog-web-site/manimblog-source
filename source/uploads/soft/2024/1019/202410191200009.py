# -*- coding: utf-8 -*-
"""2D 灰度数组如何被 change_to_rgba_array 补成 RGBA：repeat 3 次 + alpha。"""
from manim import *
import numpy as np


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class GrayToRGBA(Scene):
    def construct(self):
        title = cn("2D 灰度 -> RGBA：补通道的全过程", 26).to_edge(
            UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        vals = np.uint8([[0, 85, 170, 255]] * 4)
        img = ImageMobject(vals)
        img.height = 4.2
        img.set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"])
        self.play(FadeIn(img), run_time=1.0)

        c0 = cap("np.uint8([[0,85,170,255]]*4)",
                 "输入 2D 数组 (4,4)，值 0 到 255")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.5)
        self.play(FadeOut(c0), run_time=0.3)

        c1 = cap("reshape -> (4,4,1) -> repeat(3)",
                 "单通道重复三次，得到 RGB 三通道", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.5)
        self.play(FadeOut(c1), run_time=0.3)

        c2 = cap("append alpha=255 -> (4,4,4)",
                 "再补 alpha 通道，全不透明", TEAL_C)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(1.5)
