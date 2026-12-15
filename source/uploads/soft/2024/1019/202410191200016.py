# -*- coding: utf-8 -*-
"""invert=True 反转 RGB；3D (h,w,3) 数组直接生成彩色渐变。"""
from manim import *
import numpy as np


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ColorGradient(Scene):
    def construct(self):
        title = cn("invert 反色 + 3D 彩色数组", 26).to_edge(
            UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        n = 256
        gray = np.uint8(
            [[i * 256 / n for i in range(n)] for _ in range(n)]
        )
        normal = ImageMobject(gray).scale(1.4).shift(LEFT * 2.3)
        inverted = ImageMobject(gray, invert=True).scale(1.4).shift(
            RIGHT * 2.3)
        self.play(FadeIn(normal, inverted), run_time=1.2)

        lab_l = cn("invert=False", 18).next_to(normal, UP, buff=0.25)
        lab_r = cn("invert=True", 18).next_to(inverted, UP, buff=0.25)
        self.play(FadeIn(lab_l, lab_r), run_time=0.5)

        c0 = cap("ImageMobject(gray, invert=True)",
                 "RGB 取 max-值：黑变白、白变黑", TEAL_C)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.6)
        self.play(FadeOut(c0), run_time=0.3)
        self.play(FadeOut(normal, inverted, lab_l, lab_r), run_time=0.5)

        g = np.linspace(0, 255, n, dtype=np.uint8)
        rgb = np.zeros((n, n, 3), dtype=np.uint8)
        rgb[:, :, 0] = g[None, :]   # 红随列变化
        rgb[:, :, 1] = g[:, None]   # 绿随行变化
        rgb[:, :, 2] = 96
        color_img = ImageMobject(rgb).scale(2.2)
        self.play(FadeIn(color_img), run_time=1.2)

        c1 = cap("rgb[:,:,0]=col  rgb[:,:,1]=row",
                 "三通道数组 (h,w,3)：直接当彩色图显示", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.6)
