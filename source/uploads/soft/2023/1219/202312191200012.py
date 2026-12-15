# -*- coding: utf-8 -*-
"""025 场景3：笛卡尔坐标系 Axes——c2p/p2c 互逆，plot 画函数图像。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class AxesCartesian(Scene):
    def construct(self):
        self.camera.background_color = "#0d0d1a"

        title = VGroup(
            Text("坐标系怎么画 ④ 笛卡尔坐标系", font=CN, font_size=28,
                 color=YELLOW, warn_missing_font=False),
            Text("Axes", font=MONO, font_size=20, color=WHITE,
                 warn_missing_font=False),
        ).arrange(RIGHT, buff=0.4).to_edge(UP, buff=0.4)
        sub = VGroup(
            Text("实测：", font=CN, font_size=14, color=GREY_B,
                 warn_missing_font=False),
            Text("Axes ", font=MONO, font_size=14, color=RED,
                 warn_missing_font=False),
            Text("无 ", font=CN, font_size=14, color=GREY_B,
                 warn_missing_font=False),
            Text("unit_size ", font=MONO, font_size=14, color=RED,
                 warn_missing_font=False),
            Text("属性", font=CN, font_size=14, color=GREY_B,
                 warn_missing_font=False),
            Text("，轴单位 = length / 范围跨度（两轴独立）", font=CN,
                 font_size=14, color=GREY_B, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.06).next_to(title, DOWN, buff=0.18)

        ax = Axes(
            x_range=[0, 10, 1], y_range=[0, 6, 1],
            x_length=8, y_length=4.6, tips=False,
            axis_config={"include_numbers": True, "color": GREY_B},
        ).move_to([0, -0.45, 0])
        graph = ax.plot(lambda x: 0.06 * x ** 2, x_range=[0, 10],
                        color=YELLOW, use_smoothing=True)

        # c2p -> p2c 往返
        pt = ax.c2p(5, 1.5)
        back = ax.p2c(pt)
        marker = Dot(pt, radius=0.1, color=RED)
        cap = VGroup(
            Text("c2p(5,1.5) = ", font=MONO, font_size=14, color=GREEN,
                 warn_missing_font=False),
            Text("p2c = (5.00, 1.50)", font=MONO, font_size=14,
                 color=GREEN, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.06).to_edge(DOWN, buff=0.4)

        self.play(FadeIn(title), FadeIn(sub), run_time=0.5)
        self.play(Create(ax), run_time=1.0)
        self.play(Create(graph), run_time=0.9)
        self.play(FadeIn(marker), run_time=0.3)
        self.play(FadeIn(cap), run_time=0.4)
        self.play(marker.animate.scale(1.5), run_time=0.25)
        self.play(marker.animate.scale(1 / 1.5), run_time=0.25)
        self.wait(0.8)
