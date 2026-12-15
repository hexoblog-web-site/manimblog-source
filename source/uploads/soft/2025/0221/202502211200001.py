# -*- coding: utf-8 -*-
"""zoom_factor 是构造参数，get_zoom_factor 是运行时按框高实时算。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ZoomFactor(ZoomedScene):
    def __init__(self, **kwargs):
        super().__init__(zoomed_display_height=2.4,
                         zoomed_display_width=4.0,
                         zoomed_display_center=RIGHT * 3.4 + UP * 1.9,
                         zoom_factor=0.3, **kwargs)

    def construct(self):
        title = cn("两个数字，别混为一谈", 26).to_edge(
            UP, buff=0.26).shift(LEFT * 2.0)
        self.play(FadeIn(title), run_time=0.6)

        grid = NumberPlane(x_range=[-3, 3, 1], y_range=[-2, 2, 1],
                           x_length=6, y_length=4,
                           background_line_style={"stroke_opacity": 0.4}
                           ).shift(LEFT * 2.2 + DOWN * 0.2)
        self.play(Create(grid), run_time=1.0)

        self.activate_zooming(animate=False)
        c0 = cap("zoom_factor = 0.3",
                 "构造参数：display 2.4 高，取景框 = 2.4 乘 0.3", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.3)
        self.play(FadeOut(c0), run_time=0.3)

        readout = VGroup(
            mono("frame.height / display.height", 18, TEAL_C),
            cn("取景框 0.72 / 显示窗 2.4 = 0.3", 16, TEAL_C),
        ).arrange(DOWN, buff=0.08).to_edge(DOWN, buff=0.26)
        self.play(FadeIn(readout), run_time=0.5)
        self.wait(1.2)

        self.play(self.zoomed_camera.frame.animate.scale(2.0), run_time=1.3)
        c1 = cap("frame.scale(2)",
                 "框放大一倍，get_zoom_factor 跟着变成 0.6", ORANGE)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.6)
