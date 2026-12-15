# -*- coding: utf-8 -*-
# 175 例三：方形画幅 + 相对布局（to_edge / to_corner 自动跟着变）
# 渲染：manim -qh -r 1080,1080 --fps 60 <本文件> SquareFrameLayout

from manim import *

config.frame_width = 10.0
config.frame_height = 10.0


def corner_tag(txt, corner):
    return Text(txt, font="Consolas", font_size=20, color=TEAL).to_corner(corner, buff=0.45)


class SquareFrameLayout(Scene):
    def construct(self):
        top = Text("方形画幅 10 × 10", font="STLiti", font_size=30, color=YELLOW).to_edge(UP, buff=0.5)
        bottom = Text("布局只写 to_edge / to_corner，换画幅不用改代码",
                      font="STLiti", font_size=19, color=GREY_A).to_edge(DOWN, buff=0.45)
        notes = VGroup(corner_tag("UL", UL), corner_tag("UR", UR),
                       corner_tag("DL", DL), corner_tag("DR", DR))

        ring = Circle(radius=2.6, color=BLUE, stroke_width=5)
        sq = Square(side_length=3.6, color=GREEN, stroke_width=5)
        diag = VGroup(Line(UL * 3.4, DR * 3.4, color=GREY_B, stroke_width=2),
                      Line(UR * 3.4, DL * 3.4, color=GREY_B, stroke_width=2))
        label = MathTex(r"\frac{10}{10}=1", color=YELLOW).scale(0.8).to_corner(DR, buff=1.9)

        self.play(Write(top), run_time=0.9)
        self.play(Create(ring), Create(sq), run_time=1.8)
        self.play(FadeIn(diag, scale=0.9), run_time=0.9)
        self.play(FadeIn(notes), run_time=0.7)
        self.play(Write(label), run_time=0.7)
        self.play(FadeIn(bottom), run_time=0.5)
        self.wait(2.2)
