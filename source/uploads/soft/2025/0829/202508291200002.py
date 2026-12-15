# -*- coding: utf-8 -*-
"""3 行 4 列蓝点阵，黄色取景框从第一个点移到第八个点。"""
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


class ZoomBasic(ZoomedScene):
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
        self.add(head("取景框走到哪，放大窗就显示哪",
                      "ZoomedScene · zoom_factor=0.30"))

        dots = VGroup(*[
            Dot(radius=0.10, color=BLUE2)
            for _ in range(12)
        ])
        dots.arrange_in_grid(rows=3, cols=4, buff=0.85).shift(LEFT * 1.6)
        self.add(dots)

        frame = self.zoomed_camera.frame
        frame.set_stroke(AMBER, 2.6)
        frame.move_to(dots[0])
        self.add(frame)
        lab = Text("取景框：第 1 个点", font=CN, font_size=17,
                   color=AMBER).move_to([-3.1, -2.25, 0])
        self.add(lab)

        self.wait(0.5)
        self.activate_zooming()
        self.play(self.get_zoomed_display_pop_out_animation(), run_time=1.0)
        cap = Text("右上：放大窗口", font=CN, font_size=16,
                   color=MINT).move_to([3.0, -1.65, 0])
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(0.6)

        lab2 = Text("取景框：第 8 个点", font=CN, font_size=17,
                    color=AMBER).move_to([-3.1, -2.25, 0])
        self.play(Transform(lab, lab2), run_time=0.3)
        self.play(frame.animate.move_to(dots[7]), run_time=2.0)
        self.wait(0.7)
        self.play(FadeIn(foot("框内内容实时传到右上角的小窗")), run_time=0.4)
        self.wait(1.2)
