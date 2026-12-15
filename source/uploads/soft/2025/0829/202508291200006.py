# -*- coding: utf-8 -*-
"""zoom_factor 从 0.50 缩到 0.15，放大倍数随之变大。"""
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


class ZoomFactorCompare(ZoomedScene):
    def __init__(self):
        super().__init__(
            zoom_factor=0.50,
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
        self.add(head("框越小，放大越大",
                      "zoom_factor = frame height / display height"))

        dots = VGroup(*[Dot(radius=0.075, color=BLUE2) for _ in range(12)])
        dots.arrange_in_grid(rows=3, cols=4, buff=0.85).shift(LEFT * 1.6)
        self.add(dots)

        frame = self.zoomed_camera.frame
        frame.set_stroke(AMBER, 2.6)
        frame.move_to(dots[5])
        self.add(frame)

        lab = Text("zoom_factor = 0.50  =>  x2 magnified", font=MONO,
                   font_size=17, color=AMBER)
        lab.move_to([-3.1, -2.30, 0])
        self.add(lab)

        self.wait(0.4)
        self.activate_zooming()
        self.play(self.get_zoomed_display_pop_out_animation(), run_time=0.9)
        self.wait(1.0)

        # 把框缩小到 0.15：同一显示窗里只看到更少的点，但每个点更大
        lab2 = Text("zoom_factor = 0.15  =>  x6.7 magnified", font=MONO,
                    font_size=17, color=MINT)
        lab2.move_to([-3.1, -2.30, 0])
        self.play(Transform(lab, lab2), run_time=0.3)
        self.play(frame.animate.scale(0.15 / 0.50), run_time=1.2)
        self.wait(1.0)
        self.play(FadeIn(foot("框缩到原来的三成，窗里的点就大了三倍多")),
                  run_time=0.4)
        self.wait(1.3)
