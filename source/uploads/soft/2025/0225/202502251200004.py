# -*- coding: utf-8 -*-
"""fill_opacity 分两层：整体不透明度与面片之间能否透视。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class OpacityLayers(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs

    def construct(self):
        self.set_camera_orientation(phi=66 * DEGREES, theta=-60 * DEGREES)
        title = cn("透明度让里面的结构露出来", 26).to_edge(UP, buff=0.26)
        self.hud(title)
        specs = [(0.25, [-2.6, 0, 0], BLUE_C), (0.6, [0, 0, 0], TEAL_C),
                 (1.0, [2.6, 0, 0], ORANGE)]
        spheres = VGroup()
        for op, center, col in specs:
            s = Sphere(radius=1.15, center=center, resolution=(16, 8),
                       checkerboard_colors=False, stroke_width=0.6,
                       stroke_color=WHITE, fill_color=col,
                       fill_opacity=op)
            spheres.add(s)
        self.add(*spheres)
        self.play(FadeIn(title), run_time=0.7)
        c0 = cap("fill_opacity = 0.25 / 0.6 / 1.0",
                 "越透明越能看见背面的网格线", YELLOW)
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("stroke_width=0.6, stroke_color=WHITE",
                 "描边跟上色分开设，网格才看得清", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c1), FadeOut(title), run_time=0.5)
