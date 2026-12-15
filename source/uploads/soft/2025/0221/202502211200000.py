# -*- coding: utf-8 -*-
"""默认 ZoomedScene：右上角缩放窗，frame 是 display 乘 zoom_factor。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ZoomDefaults(ZoomedScene):
    def construct(self):
        title = cn("默认配置：右上角一块缩放窗", 26).to_edge(
            UP, buff=0.26).shift(LEFT * 1.6)
        self.play(FadeIn(title), run_time=0.6)

        board = RoundedRectangle(
            width=7.2, height=3.6, corner_radius=0.12,
            color=BLUE_C, stroke_width=1.5
        ).shift(DOWN * 0.3)
        dots = VGroup(*[
            Dot(p, color=c, radius=0.09)
            for p, c in [(LEFT * 2.2 + DOWN * 0.3, RED),
                         (ORIGIN + DOWN * 0.3, GREEN),
                         (RIGHT * 2.2 + DOWN * 0.3, YELLOW)]
        ])
        self.play(Create(board), FadeIn(dots), run_time=1.0)

        self.activate_zooming(animate=False)
        c0 = cap("zoom_factor = 0.15",
                 "frame 边长 = display 边长乘 0.15", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.3)
        self.play(FadeOut(c0), run_time=0.3)

        c1 = cap("zoomed_display_corner = UP + RIGHT",
                 "不指定中心时，窗口贴右上角，留 0.5 边距", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.3)
        self.play(FadeOut(c1), run_time=0.3)

        self.play(self.zoomed_camera.frame.animate.move_to(dots[1]),
                  run_time=1.0)
        c2 = cap("frame.move_to(dot)",
                 "移动取景框，右上角同步显示局部", ORANGE)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(1.6)
