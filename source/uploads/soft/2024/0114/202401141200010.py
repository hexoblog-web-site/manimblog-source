# -*- coding: utf-8 -*-
"""031 场景2：鹰眼效果——ZoomedScene 双相机与 zoom_factor 画中画。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class ZoomEagle(ZoomedScene):
    def __init__(self, **kwargs):
        ZoomedScene.__init__(
            self,
            zoom_factor=3,
            zoomed_display_height=1.6,
            zoomed_display_width=2.6,
            zoomed_display_corner=DOWN + RIGHT,
            zoomed_display_corner_buff=0.5,
            image_frame_stroke_width=4,
            zoomed_camera_config={"default_frame_stroke_width": 3},
            **kwargs
        )

    def construct(self):
        self.camera.background_color = "#0d0d1a"

        title = VGroup(
            Text("相机视角控制 ③ 鹰眼效果", font=CN, font_size=30,
                 color=YELLOW, warn_missing_font=False),
            Text("ZoomedScene · zoom_factor=3", font=MONO, font_size=17,
                 color=WHITE, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.45).to_edge(UP, buff=0.3)
        sub = VGroup(
            Text("两个相机共用焦点，视野不同：", font=CN, font_size=16,
                 color=GREY_B, warn_missing_font=False),
            Text("zoomed_camera", font=MONO, font_size=16, color=TEAL, warn_missing_font=False),
            Text(" 画中画放大局部", font=CN, font_size=16,
                 color=GREY_B, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.06).next_to(title, DOWN, buff=0.12)

        sq = Square(side_length=1.5, color=RED, fill_opacity=0.5).shift(LEFT * 1.6)
        tri = Triangle(color=GREEN, fill_opacity=0.5).scale(0.6).shift(RIGHT * 1.6)
        vg = VGroup(sq, tri)
        self.play(FadeIn(title), FadeIn(sub), FadeIn(vg), run_time=0.6)

        self.activate_zooming(animate=False)
        self.play(sq.animate.shift(DOWN * 0.8),
                  tri.animate.shift(UP * 0.8), run_time=1.0)
        self.play(sq.animate.rotate(PI / 3), tri.animate.rotate(PI / 2), run_time=1.0)
        self.play(sq.animate.shift(UP * 0.8),
                  tri.animate.shift(DOWN * 0.8), run_time=1.0)
        self.wait(0.8)
