# -*- coding: utf-8 -*-
"""scale_to_resolution 定尺寸；NEAREST 与默认 BICUBIC 重采样对比。"""
from manim import *
import numpy as np


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ScaleAndPixels(Scene):
    def construct(self):
        title = cn("放大看像素：重采样与尺寸", 26).to_edge(
            UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        arr = np.uint8([[j * 255 / 8 for j in range(8)] for _ in range(8)])
        near = ImageMobject(arr)
        near.height = 3.6
        near.shift(LEFT * 2.3)
        near.set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"])
        smooth = ImageMobject(arr)
        smooth.height = 3.6
        smooth.shift(RIGHT * 2.3)
        self.play(FadeIn(near, smooth), run_time=1.2)

        lab_l = cn("nearest：像素方块", 18).next_to(near, UP, buff=0.25)
        lab_r = cn("bicubic：平滑过渡", 18).next_to(smooth, UP, buff=0.25)
        self.play(FadeIn(lab_l, lab_r), run_time=0.5)

        c0 = cap("set_resampling_algorithm('nearest')",
                 "放大时按最近邻取色，看到一个个方块", TEAL_C)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.6)
        self.play(FadeOut(c0), run_time=0.3)

        c1 = cap("h/1080*frame_height",
                 "默认尺寸由 scale_to_resolution=1080 决定", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.5)
        self.play(FadeOut(c1), run_time=0.3)

        c2 = cap("scale_to_resolution=270",
                 "该值越小，同样像素在屏幕上铺得越大", TEAL_C)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(1.5)
