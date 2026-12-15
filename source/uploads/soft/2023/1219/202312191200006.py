# -*- coding: utf-8 -*-
"""025 场景1：实数平面——x_range/y_range 定网格范围，x_length/y_length 定屏幕尺寸。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class NumberPlaneBasics(Scene):
    def construct(self):
        self.camera.background_color = "#0d0d1a"

        title = VGroup(
            Text("坐标系怎么画 ② 实数平面", font=CN, font_size=30,
                 color=YELLOW, warn_missing_font=False),
            Text("NumberPlane", font=MONO, font_size=20, color=WHITE,
                 warn_missing_font=False),
        ).arrange(RIGHT, buff=0.4).to_edge(UP, buff=0.4)
        sub = VGroup(
            Text("默认 ", font=CN, font_size=15, color=GREY_B,
                 warn_missing_font=False),
            Text("x_range=(-7.11, 7.11, 1)", font=MONO, font_size=14,
                 color=TEAL, warn_missing_font=False),
            Text(" / ", font=MONO, font_size=14, color=GREY_B,
                 warn_missing_font=False),
            Text("y_range=(-4, 4, 1)", font=MONO, font_size=14,
                 color=TEAL, warn_missing_font=False),
            Text("，x_length / y_length 默认 None", font=CN, font_size=15,
                 color=GREY_B, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.06).next_to(title, DOWN, buff=0.18)
        note = VGroup(
            Text("默认网格线实测 ", font=CN, font_size=14, color=GREY_B,
                 warn_missing_font=False),
            Text("background_lines=22", font=MONO, font_size=14, color=GREEN,
                 warn_missing_font=False),
            Text("，", font=CN, font_size=14, color=GREY_B, warn_missing_font=False),
            Text("add_coordinates()", font=MONO, font_size=14, color=GREEN,
                 warn_missing_font=False),
            Text(" 加坐标标签", font=CN, font_size=14, color=GREY_B,
                 warn_missing_font=False),
        ).arrange(RIGHT, buff=0.05).to_edge(DOWN, buff=0.4)

        # 左：默认网格；右：自定义范围 + 网格样式 + 坐标标签
        left = NumberPlane(
            x_range=[-4, 4, 1], y_range=[-3, 3, 1],
            x_length=5.6, y_length=4.2,
            background_line_style={"stroke_color": BLUE_D,
                                   "stroke_width": 1.2},
        ).move_to([-3.4, -0.25, 0])
        right = NumberPlane(
            x_range=[-6, 6, 2], y_range=[-4, 4, 2],
            x_length=5.6, y_length=4.2,
            background_line_style={"stroke_color": TEAL,
                                   "stroke_width": 1.2},
        ).add_coordinates().move_to([3.4, -0.25, 0])

        lcap = VGroup(
            Text("x_range=[-4,4,1], y_range=[-3,3,1]", font=MONO,
                 font_size=13, color=BLUE, warn_missing_font=False),
        ).next_to(left, DOWN, buff=0.25)
        rcap = VGroup(
            Text("x_range=[-6,6,2] + add_coordinates()", font=MONO,
                 font_size=13, color=TEAL, warn_missing_font=False),
        ).next_to(right, DOWN, buff=0.25)

        self.play(FadeIn(title), FadeIn(sub), FadeIn(note), run_time=0.5)
        self.play(Create(left), FadeIn(lcap), run_time=0.9)
        self.play(Create(right), FadeIn(rcap), run_time=0.9)
        self.play(right.animate.scale(1.04), run_time=0.25)
        self.play(right.animate.scale(1 / 1.04), run_time=0.25)
        self.wait(0.8)
