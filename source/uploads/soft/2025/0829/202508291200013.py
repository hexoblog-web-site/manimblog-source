# -*- coding: utf-8 -*-
"""取景框跟随移动的点，放大窗口始终显示该点。"""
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


class ZoomFollow(ZoomedScene):
    def __init__(self):
        super().__init__(
            zoom_factor=0.28,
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
        self.add(head("取景框跟着运动物体走",
                      "frame.animate.move_to(dot)  # track the dot"))

        track = DashedVMobject(
            Line([-3.8, 0.4, 0], [3.8, 0.4, 0], stroke_width=2,
                 color="#39415c"), num_dashes=40)
        self.add(track)
        dot = Dot(radius=0.14, color=BLUE2).move_to([-3.4, 0.4, 0])
        halo = Circle(radius=0.34, stroke_width=1.6, color=MINT)
        halo.set_stroke(opacity=0.5)
        halo.move_to(dot.get_center())
        self.add(halo, dot)

        frame = self.zoomed_camera.frame
        frame.set_stroke(AMBER, 2.6).move_to(dot.get_center())
        self.add(frame)

        self.wait(0.4)
        self.activate_zooming()
        self.play(self.get_zoomed_display_pop_out_animation(), run_time=0.9)
        self.wait(0.5)

        # 点和框一起动，窗口里始终是那个点
        for x in (-1.4, 0.6, 2.6, 3.4):
            self.play(
                dot.animate.move_to([x, 0.4, 0]),
                frame.animate.move_to([x, 0.4, 0]),
                halo.animate.move_to([x, 0.4, 0]),
                run_time=0.9,
            )
        self.wait(0.5)
        self.play(FadeIn(foot("框与物体同步移动，窗口里始终是同一目标")),
                  run_time=0.4)
        self.wait(1.2)
