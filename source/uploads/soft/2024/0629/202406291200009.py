# -*- coding: utf-8 -*-
"""070 支1: Polygon 传参形态 —— *vertices 收一个个点，传列表直接 ValueError。"""
from manim import *


class PolygonArgs(Scene):
    def construct(self):
        kw = dict(font="STLiti")
        title = Text("Polygon(*vertices)：收的是一个一个点", font_size=36, color=RED, **kw).to_edge(UP, buff=0.35)
        rule = Line(LEFT * 6.6, RIGHT * 6.6, color=BLUE_B, stroke_width=3).next_to(title, DOWN, buff=0.18)
        self.play(FadeIn(title), FadeIn(rule), run_time=0.7)

        # 左侧：正确写法
        ok_code = Text("Polygon(LEFT, RIGHT, UP)", font_size=22, color=GREEN, font="Consolas")
        ok_lbl = Text("变长参数，逐个点传入", font_size=19, color=GREY_B, **kw)
        ok = VGroup(ok_code, ok_lbl).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        ok.shift(UP * 1.5 + LEFT * 3.0)
        tri = Polygon(LEFT * 0.6, RIGHT * 0.6, UP * 1.2, color=GREEN, stroke_width=4)
        tri.shift(LEFT * 3.0 + DOWN * 1.2)
        self.play(FadeIn(ok), Create(tri), run_time=0.9)

        # 右侧：错误写法
        bad_code = Text("Polygon([LEFT, RIGHT, UP])", font_size=22, color=RED, font="Consolas")
        bad_lbl = Text("传列表 -> ValueError", font_size=19, color=GREY_B, **kw)
        bad = VGroup(bad_code, bad_lbl).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        bad.shift(UP * 1.5 + RIGHT * 3.2)
        cross = Text("X", font_size=64, color=RED, font="Consolas").shift(RIGHT * 3.2 + DOWN * 1.0)
        self.play(FadeIn(bad), FadeIn(cross, scale=0.6), run_time=0.9)

        # 底部：源码签名
        sig = Text("def __init__(self, *vertices: Point3DLike, **kwargs)",
                   font_size=19, color=YELLOW, font="Consolas").to_edge(DOWN, buff=0.35)
        self.play(FadeIn(sig), run_time=0.6)
        self.wait(2.0)
