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


class CoordConvert(Scene):
    """c2p / p2c 与坐标轴标签：标签不会自己上屏。"""

    def construct(self):
        title = Text("坐标换算与轴标签", font="STLiti", font_size=32)
        title.to_edge(UP, buff=0.42)
        plane = NumberPlane(x_range=[-4, 4, 1], y_range=[-3, 3, 1],
                            x_length=7, y_length=5.2).shift(RIGHT * 1.7)
        labels = plane.get_axis_labels(x_label="x", y_label="y")
        dot = Dot(plane.c2p(2, 1), color=YELLOW, radius=0.09)
        info = VGroup(
            mix("c2p(2,1)", "= %s" % np.round(plane.c2p(2, 1)[:2], 3), 21,
                YELLOW),
            mix("p2c", "= %s" % np.round(plane.p2c(plane.c2p(2, 1)), 3), 21,
                TEAL),
            mix("labels added", "轴标签必须自己上屏", 21, GREY_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.16).to_corner(UL, buff=0.45)
        info.shift(DOWN * 0.75)
        self.play(FadeIn(title), run_time=0.6)
        self.play(FadeIn(plane), run_time=1.2)
        self.play(FadeIn(dot, scale=0.6), run_time=0.6)
        self.play(Write(info), run_time=1.4)
        self.play(FadeIn(labels), run_time=0.8)
        self.wait(2.8)
