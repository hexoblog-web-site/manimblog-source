# -*- coding: utf-8 -*-
"""自定义放大窗口位置，取景框沿点阵移动。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"
BLUE2 = "#5aa9e6"
AMBER = "#ffc857"
MINT = "#5ee0b0"
DIM = "#8a93b0"
BG = "#0d1018"


def head(cn, en):
    t = Text(cn, font=CN, font_size=25, color=WHITE)
    t.to_edge(UP, buff=0.25).to_edge(LEFT, buff=0.45)
    s = Text(en, font=MONO, font_size=15, color=AMBER)
    s.next_to(t, DOWN, buff=0.08, aligned_edge=LEFT)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font=CN, font_size=19, color=AMBER).to_edge(DOWN)


class ZoomCustomDisplay(ZoomedScene):
    def __init__(self):
        super().__init__(
            zoom_factor=0.30,
            zoomed_display_height=2.0,
            zoomed_display_width=4.0,
            zoomed_display_center=[3.0, -1.9, 0],
            zoomed_camera_config={
                "default_frame_stroke_width": 2.6,
                "background_opacity": 1,
            },
            image_frame_stroke_width=2.6,
        )

    def construct(self):
        self.camera.background_color = BG
        self.zoomed_camera.background_color = BG
        self.add(head("放大窗口放哪儿，自己说了算",
                      "zoomed_display_center = [3.0, -1.9, 0]"))

        dots = VGroup(*[Dot(radius=0.09, color=BLUE2) for _ in range(12)])
        dots.arrange_in_grid(rows=3, cols=4, buff=0.85).shift(
            LEFT * 1.6 + UP * 0.4)
        self.add(dots)

        frame = self.zoomed_camera.frame
        frame.set_stroke(AMBER, 2.6).move_to(dots[0])
        self.add(frame)

        self.wait(0.4)
        self.activate_zooming()
        self.play(self.get_zoomed_display_pop_out_animation(), run_time=0.9)
        self.wait(0.4)

        # 沿第一行走，再跳到第三行，最后回到中间
        for idx in (2, 3, 11, 9, 5):
            self.play(frame.animate.move_to(dots[idx]), run_time=0.7)
        self.wait(0.5)
        self.play(FadeIn(foot("默认在右上角；给 center 就能挪到任意位置")),
                  run_time=0.4)
        self.wait(1.2)
