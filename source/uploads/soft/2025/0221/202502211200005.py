# -*- coding: utf-8 -*-
"""image_frame_stroke_width 与 zoomed_camera_config 管边框和背景。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class FrameConfig(ZoomedScene):
    def __init__(self, **kwargs):
        super().__init__(
            zoomed_display_height=2.4,
            zoomed_display_width=3.8,
            zoomed_display_center=RIGHT * 3.4 + UP * 1.8,
            zoom_factor=0.3,
            image_frame_stroke_width=8,
            zoomed_camera_config={
                "default_frame_stroke_width": 3,
                "background_opacity": 1,
            },
            **kwargs
        )

    def construct(self):
        title = cn("边框粗细，两处分开设", 26).to_edge(
            UP, buff=0.26).shift(LEFT * 2.0)
        self.play(FadeIn(title), run_time=0.6)

        pattern = VGroup(*[
            Square(side_length=0.5, color=c, stroke_width=2)
            for c in [RED, ORANGE, YELLOW, GREEN, TEAL_C, BLUE_C]
        ]).arrange_in_grid(2, 3, buff=0.35).shift(LEFT * 2.2 + DOWN * 0.2)
        self.play(FadeIn(pattern), run_time=1.0)
        self.activate_zooming(animate=False)
        self.play(self.zoomed_camera.frame.animate.move_to(
            pattern[4].get_center()), run_time=1.0)

        c0 = cap("image_frame_stroke_width = 8",
                 "显示窗外框，管用户看到的那圈", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.4)
        self.play(FadeOut(c0), run_time=0.3)

        c1 = cap("default_frame_stroke_width = 3",
                 "取景框自身描边，在 zoomed_camera_config 里", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.4)
        self.play(FadeOut(c1), run_time=0.3)

        self.play(self.zoomed_camera.frame.animate.set_stroke(
            width=0.5, color=WHITE), run_time=0.8)
        self.play(self.zoomed_display.display_frame.animate.set_stroke(
            width=2, color=WHITE), run_time=0.8)
        c2 = cap("frame.set_stroke / display_frame.set_stroke",
                 "建好之后照样能改边框", ORANGE)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(1.5)
