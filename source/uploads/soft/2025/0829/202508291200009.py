# -*- coding: utf-8 -*-
"""activate_zooming 调用前后，放大窗口是否渲染的对照。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"
BLUE2 = "#5aa9e6"
AMBER = "#ffc857"
MINT = "#5ee0b0"
RED = "#ff6b6b"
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


class ZoomActivate(ZoomedScene):
    def __init__(self):
        super().__init__(
            zoom_factor=0.30,
            zoomed_display_height=2.0,
            zoomed_display_width=4.0,
            zoomed_camera_config={
                "default_frame_stroke_width": 2.6,
                "background_opacity": 1,
            },
            image_frame_stroke_width=2.6,
        )

    def construct(self):
        self.camera.background_color = BG
        self.zoomed_camera.background_color = BG
        self.add(head("activate_zooming() 是开关",
                      "before: display empty   /   after: display renders"))

        dots = VGroup(*[Dot(radius=0.09, color=BLUE2) for _ in range(12)])
        dots.arrange_in_grid(rows=3, cols=4, buff=0.85).shift(LEFT * 1.6)
        self.add(dots)
        frame = self.zoomed_camera.frame
        frame.set_stroke(AMBER, 2.6).move_to(dots[5])
        self.add(frame)

        before = Text("调用前：右上角是空的", font=CN, font_size=17,
                      color=RED).move_to([-3.1, -2.25, 0])
        self.add(before)
        self.wait(1.4)

        self.activate_zooming()
        self.play(self.get_zoomed_display_pop_out_animation(), run_time=1.0)
        after = Text("调用后：窗口开始渲染框内内容", font=CN,
                     font_size=17, color=MINT).move_to([-3.1, -2.25, 0])
        self.play(Transform(before, after), run_time=0.3)
        self.wait(1.3)
        self.play(FadeIn(foot("frame 只是框；窗口要 activate 之后才画内容")),
                  run_time=0.4)
        self.wait(1.3)
