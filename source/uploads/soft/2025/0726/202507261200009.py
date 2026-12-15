# -*- coding: utf-8 -*-
"""161-2 普通 Camera 的坑：改 frame 尺寸不会自动生效。"""
from manim import *


class CacheTrap(Scene):
    def construct(self):
        axes = Axes(x_range=[-7, 7], y_range=[-4, 4],
                    x_length=14, y_length=8, tips=False,
                    axis_config={"stroke_color": GREY_B})
        sq = Square(side_length=2, color=BLUE, stroke_width=6).move_to([3, 1.5, 0])
        self.add(axes, sq)
        self.wait(0.9)

        t1 = Text("改 camera 的 frame 尺寸 ……", font_size=30, color=GREY_A)
        t1.to_edge(DOWN, buff=0.55)
        self.play(FadeIn(t1), run_time=0.6)

        # 普通 Scene 里 camera 是 Camera，没有 frame；只能改 frame_width
        self.camera.frame_width = 7
        self.camera.frame_height = 4
        self.wait(1.3)

        bad = Text("画面纹丝不动", font_size=34, color=RED)
        bad.next_to(t1, UP, buff=0.3)
        self.play(FadeIn(bad, shift=UP * 0.2), run_time=0.6)
        self.wait(1.5)

        # 关键一步：cairo context 是按 pixel_array 缓存的
        self.camera.pixel_array_to_cairo_context.clear()
        self.play(FadeOut(t1), FadeOut(bad), run_time=0.5)
        self.wait(1.1)

        good = Text("清掉 cairo 缓存，才真的放大", font_size=17, color=GREEN)
        # 视野已缩到 4 宽 2 高，to_edge 按的是全局 8 高，会落到画外
        good.move_to([0, -1.62, 0])
        self.play(FadeIn(good), run_time=0.6)
        self.wait(1.6)
