# -*- coding: utf-8 -*-
import math
"""107-1 官方示例忠实重做：矩形 ABCD 四个顶点标签。"""
import os

os.environ["PATH"] = ("D:/manim-tools/TinyTeX/TinyTeX/bin/windows"
                      + os.pathsep + os.environ.get("PATH", ""))

from manim import *  # noqa: E402


def mix(code, cn, size=19, c1=YELLOW, c2=GREY_B):
    a = Text(code, font="Consolas", font_size=size, color=c1)
    b = Text(cn, font="STLiti", font_size=size, color=c2)
    return VGroup(a, b).arrange(RIGHT, buff=0.14, aligned_edge=DOWN)


class RectCorners(Scene):
    def construct(self):
        title = Text("矩形 ABCD：get_corner 定位四个角", font="STLiti",
                     font_size=31, color=WHITE).to_edge(UP, buff=0.42)

        rect = Rectangle(width=5, height=3, color=BLUE)
        rect.set_fill(BLUE, opacity=0.35)
        corners = [
            ("A", DOWN + LEFT), ("B", DOWN + RIGHT),
            ("C", UP + RIGHT), ("D", UP + LEFT),
        ]
        labels = VGroup(*[
            MathTex(name, color=YELLOW).next_to(
                rect.get_corner(direction), direction, buff=0.22)
            for name, direction in corners
        ])

        cap = mix("get_corner(DOWN+LEFT)", "返回左下角坐标 [x,y,0]", 19, TEAL
                  ).move_to([0, 2.55, 0])
        note = Text("next_to(点, 方向, buff) 把标签推离角点",
                    font="STLiti", font_size=19, color=GREY_A
                    ).to_edge(DOWN, buff=0.48)

        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(rect), run_time=0.9)
        self.play(FadeIn(cap), run_time=0.5)
        self.play(Write(labels), run_time=1.3)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.4)
