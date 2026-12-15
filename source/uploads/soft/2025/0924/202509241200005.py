# -*- coding: utf-8 -*-
# 175 例二：改成竖屏画幅（9:16）
# 渲染：manim -qh -r 1080,1920 --fps 60 <本文件> PortraitFrame

from manim import *

# 画幅（坐标范围）改成 9:16；像素分辨率由 -r 1080,1920 同步指定
config.frame_width = 4.5
config.frame_height = 8.0


def head(cn, en):
    t = Text(cn, font="STLiti", font_size=22).to_edge(UP, buff=0.45)
    s = Text(en, font="Consolas", font_size=13, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font="STLiti", font_size=15, color=YELLOW).to_edge(DOWN, buff=0.35)


class PortraitFrame(Scene):
    def construct(self):
        self.add(head("竖屏画幅 4.5 × 8", "frame_width=4.5, frame_height=8"))

        sq = Square(side_length=1.8, color=GREEN, stroke_width=5).shift(UP * 1.35)
        sq_lab = Text("正方形", font="STLiti", font_size=16, color=GREEN).next_to(sq, DOWN, buff=0.2)
        cir = Circle(radius=0.9, color=BLUE, stroke_width=5).shift(DOWN * 1.15)
        cir_lab = Text("正圆", font="STLiti", font_size=16, color=BLUE).next_to(cir, DOWN, buff=0.2)

        ratio = MathTex(r"\frac{4.5}{8}=\frac{9}{16}", color=YELLOW).scale(0.62)
        ratio.next_to(cir_lab, DOWN, buff=0.35)

        self.play(Create(sq), run_time=1.0)
        self.play(FadeIn(sq_lab, shift=UP * 0.1), run_time=0.3)
        self.play(Create(cir), run_time=1.0)
        self.play(FadeIn(cir_lab, shift=UP * 0.1), run_time=0.3)
        self.play(Write(ratio), run_time=0.8)
        self.play(FadeIn(foot("宽高比仍是 9:16，形状不会被拉扁")), run_time=0.5)
        self.wait(2.0)
