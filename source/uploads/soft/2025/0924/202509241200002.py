# -*- coding: utf-8 -*-
# 175 例一：只改 frame_width、不改像素比例 —— 可见高度从 8 掉到 2.53
# 渲染：manim -qh --fps 60 <本文件> CroppedFrame

from manim import *

# 想把画幅改成 4.5 宽（竖屏），像素却仍是 16:9
# 相机初始化时按像素比例重算高度：4.5 / (16/9) ≈ 2.53
config.frame_width = 4.5


class CroppedFrame(Scene):
    def construct(self):
        top = Text("可见高度 2.53，原本 8", font="STLiti", font_size=15, color=YELLOW).shift(UP * 1.05)

        cir = Circle(radius=0.62, color=RED, stroke_width=4).shift(LEFT * 1.55)
        sq = Square(side_length=1.05, color=ORANGE, stroke_width=4).shift(LEFT * 0.35)

        # 右下角小图：整块 4.5 x 8 的画幅里，实际只有中间一条被看到
        outer = Rectangle(width=0.78, height=1.38, stroke_color=GREY_B, stroke_width=1.5)
        band = Rectangle(width=0.78, height=1.38 * 2.53 / 8, stroke_color=YELLOW,
                         stroke_width=1.5, fill_color=YELLOW, fill_opacity=0.28)
        mini = VGroup(outer, band).move_to(RIGHT * 1.62)
        mini_lab = Text("实际所见", font="STLiti", font_size=11, color=YELLOW)
        mini_lab.next_to(mini, DOWN, buff=0.1)

        bottom = Text("形状没变，是能看到的范围变窄了", font="STLiti", font_size=14, color=GREY_A)
        bottom.shift(DOWN * 1.08)

        self.play(FadeIn(top), run_time=0.5)
        self.play(Create(cir), run_time=0.8)
        self.play(Create(sq), run_time=0.7)
        self.play(FadeIn(mini), FadeIn(mini_lab), run_time=0.6)
        self.play(FadeIn(bottom), run_time=0.4)
        self.wait(2.2)
