# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> WaveBasic

from manim import *
import numpy as np
import sympy as sp
def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)
def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)
def bg_image(h=60, w=100, mode=0):
    a = np.zeros((h, w, 4), dtype=np.uint8)
    a[:, :, 3] = 255
    if mode == 0:
        a[:, :, 0] = np.linspace(10, 90, w, dtype=np.uint8)[None, :]
        a[:, :, 2] = np.linspace(60, 160, w, dtype=np.uint8)[None, :]
    elif mode == 1:
        a[:, :, 1] = np.linspace(20, 110, h, dtype=np.uint8)[:, None]
        a[:, :, 2] = np.linspace(40, 130, h, dtype=np.uint8)[:, None]
    else:
        a[:, :, 0] = 120
        a[:, :, 1] = 70
        a[:, :, 2] = np.linspace(30, 140, w, dtype=np.uint8)[None, :]
    return ImageMobject(a)
class WaveText(Animation):
    def __init__(self, mobject, amplitude=0.45, frequency=2.0, phase_step=0.55, **kwargs):
        super().__init__(mobject, **kwargs)
        self.amplitude = amplitude
        self.frequency = frequency
        self.phase_step = phase_step
        self.base = [c.get_center().copy() for c in mobject]
    def interpolate_mobject(self, alpha):
        for i, c in enumerate(self.mobject):
            off = self.amplitude * np.sin(TAU * self.frequency * alpha - i * self.phase_step)
            c.move_to(self.base[i] + UP * off)
class WaveBasic(Scene):
    def construct(self):
        self.add(head("文字波浪：逐字符相位偏移", "WaveText / interpolate_mobject"))
        txt = Text("MANIM WAVE", font="Consolas", font_size=58, color=BLUE)
        self.add(txt)
        self.play(WaveText(txt, amplitude=0.36, frequency=2.0, phase_step=0.32, run_time=4.6))
        self.play(FadeIn(foot("每个字符用同一个正弦函数，只错开相位")), run_time=0.4)
        self.wait(1.2)
