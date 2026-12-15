# -*- coding: utf-8 -*-
"""025 场景0：数轴——x_range 定范围与步长，length / unit_size 定显示尺度。"""
from manim import *

CN = "STLiti"      # 中文说明专用中文字体
MONO = "Consolas"  # 纯英文/代码等宽字体


class NumberLineBasics(Scene):
    def construct(self):
        self.camera.background_color = "#0d0d1a"

        title = VGroup(
            Text("坐标系怎么画 ① 数轴", font=CN, font_size=30, color=YELLOW,
                 warn_missing_font=False),
            Text("NumberLine", font=MONO, font_size=20, color=WHITE,
                 warn_missing_font=False),
        ).arrange(RIGHT, buff=0.4).to_edge(UP, buff=0.4)
        sub = VGroup(
            Text("x_range 给 ", font=CN, font_size=15, color=GREY_B,
                 warn_missing_font=False),
            Text("[起点, 终点, 步长]", font=CN, font_size=15, color=TEAL,
                 warn_missing_font=False),
            Text("，length / unit_size 决定屏幕上的跨度", font=CN,
                 font_size=15, color=GREY_B, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.06).next_to(title, DOWN, buff=0.18)
        note = VGroup(
            Text("默认：", font=CN, font_size=14, color=GREY_B, warn_missing_font=False),
            Text("x_range=[-7, 7, 1]", font=MONO, font_size=14, color=GREEN,
                 warn_missing_font=False),
            Text("，", font=CN, font_size=14, color=GREY_B, warn_missing_font=False),
            Text("unit_size=1", font=MONO, font_size=14, color=GREEN,
                 warn_missing_font=False),
            Text("，", font=CN, font_size=14, color=GREY_B,
                 warn_missing_font=False),
            Text("length", font=MONO, font_size=14, color=GREEN,
                 warn_missing_font=False),
            Text(" 默认 ", font=CN, font_size=14, color=GREY_B,
                 warn_missing_font=False),
            Text("None", font=MONO, font_size=14, color=GREEN,
                 warn_missing_font=False),
        ).arrange(RIGHT, buff=0.05).to_edge(DOWN, buff=0.4)

        # 三种配置：x_range+length / x_range+unit_size / 含数字标签
        ax1 = NumberLine(x_range=[-5, 5, 1], length=10,
                         color=BLUE).move_to([0, 1.35, 0])
        ax2 = NumberLine(x_range=[-5, 5, 1], unit_size=0.8,
                         color=TEAL).move_to([0, 0.05, 0])
        ax3 = NumberLine(x_range=[-10, 10, 2], length=8,
                         include_numbers=True, color=YELLOW).move_to([0, -1.35, 0])
        axes = VGroup(ax1, ax2, ax3)

        cap1 = VGroup(
            Text("① ", font=CN, font_size=14, color=BLUE, warn_missing_font=False),
            Text("x_range=[-5,5,1], length=10", font=MONO, font_size=14,
                 color=BLUE, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.04).next_to(ax1, UP, buff=0.18)
        cap2 = VGroup(
            Text("② ", font=CN, font_size=14, color=TEAL, warn_missing_font=False),
            Text("x_range=[-5,5,1], unit_size=0.8", font=MONO, font_size=14,
                 color=TEAL, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.04).next_to(ax2, UP, buff=0.18)
        cap3 = VGroup(
            Text("③ ", font=CN, font_size=14, color=YELLOW, warn_missing_font=False),
            Text("include_numbers=True", font=MONO, font_size=14,
                 color=YELLOW, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.04).next_to(ax3, UP, buff=0.18)
        caps = VGroup(cap1, cap2, cap3)

        self.play(FadeIn(title), FadeIn(sub), FadeIn(note), run_time=0.5)
        for ax, cap in zip(axes, caps):
            self.play(Create(ax), FadeIn(cap), run_time=0.7)
        self.play(ax1.animate.set_color(WHITE), run_time=0.25)
        self.play(ax1.animate.set_color(BLUE), run_time=0.25)
        self.wait(0.8)
