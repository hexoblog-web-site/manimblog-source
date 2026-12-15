# -*- coding: utf-8 -*-
import os

os.environ["PATH"] = ("D:/manim-tools/TinyTeX/TinyTeX/bin/windows"
                      + os.pathsep + os.environ.get("PATH", ""))

from manim import *  # noqa: E402


def mix(code, cn, size=22, c1=YELLOW, c2=GREY_B):
    """ASCII 用 Consolas、中文用 STLiti，同基线排列。"""
    b = Text(cn, font="STLiti", font_size=size, color=c2)
    if not code:
        return b
    a = Text(code, font="Consolas", font_size=size, color=c1)
    return VGroup(a, b).arrange(RIGHT, buff=0.18, aligned_edge=DOWN)


class NumberPlaneStyles(Scene):
    """主网格与淡化网格：淡化样式默认由主样式折半生成。"""

    def construct(self):
        title = Text("自定义网格线样式", font="STLiti", font_size=34)
        title.to_edge(UP, buff=0.45)
        plane = NumberPlane(
            x_range=[-7, 7, 1], y_range=[-4, 4, 1], x_length=10, y_length=5.5,
            background_line_style=dict(stroke_color=TEAL, stroke_width=4,
                                       stroke_opacity=0.6),
            faded_line_style=dict(stroke_color=GREY, stroke_width=2.5,
                                  stroke_opacity=0.55),
            faded_line_ratio=2)
        self.play(FadeIn(title), run_time=0.6)
        self.play(FadeIn(plane), run_time=1.8)
        cnt = "bg %d / faded %d" % (len(plane.background_lines),
                                    len(plane.faded_lines))
        note = mix(cnt, "主网格与淡化网格的线条数", 22, YELLOW)
        note.to_edge(DOWN, buff=0.4)
        self.play(FadeIn(note), run_time=0.7)
        self.wait(3.0)
