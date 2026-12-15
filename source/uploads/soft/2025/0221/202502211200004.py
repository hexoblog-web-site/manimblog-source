# -*- coding: utf-8 -*-
"""缩放窗位置：zoomed_display_center 明确给点，对比默认贴角。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class DisplayPlace(ZoomedScene):
    def __init__(self, **kwargs):
        super().__init__(zoomed_display_height=2.0,
                         zoomed_display_width=3.4,
                         zoomed_display_center=RIGHT * 3.4 + DOWN * 2.2,
                         zoom_factor=0.28, **kwargs)

    def construct(self):
        title = cn("显示窗放哪：给中心，还是贴角", 26).to_edge(
            UP, buff=0.26).shift(LEFT * 1.8)
        self.play(FadeIn(title), run_time=0.6)

        board = RoundedRectangle(
            width=6.4, height=3.2, corner_radius=0.1,
            color=BLUE_C, stroke_width=1.4
        ).shift(LEFT * 2.0 + UP * 0.2)
        dots = VGroup(*[Dot(p, color=c, radius=0.09)
                        for p, c in [(LEFT * 3.6 + UP * 0.9, RED),
                                     (LEFT * 1.9 + DOWN * 0.5, GREEN)]])
        self.play(Create(board), FadeIn(dots), run_time=1.0)
        self.activate_zooming(animate=False)

        c0 = cap("zoomed_display_center = [x, y, 0]",
                 "给了中心就不再走 corner，窗口落到指定点", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.4)
        self.play(FadeOut(c0), run_time=0.3)

        self.play(self.zoomed_display.animate.move_to(
            RIGHT * 3.4 + UP * 2.2), run_time=1.2)
        c1 = cap("zoomed_display.animate.move_to(...)",
                 "窗口本身也是 mobject，之后还能移动", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.5)

        self.play(self.zoomed_camera.frame.animate.move_to(dots[0]),
                  run_time=0.9)
        self.play(self.zoomed_camera.frame.animate.move_to(dots[1]),
                  run_time=0.9)
        c2 = cap("frame / display",
                 "一个决定看哪里，一个决定画在哪", ORANGE)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(1.4)
