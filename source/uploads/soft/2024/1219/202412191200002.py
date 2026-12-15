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


class NumberPlaneBasic(Scene):
    """基础 NumberPlane：默认范围跟随画面半宽半高，单位长度恰为 1。"""

    def construct(self):
        title = Text("基础二维坐标平面", font="STLiti", font_size=34)
        title.to_edge(UP, buff=0.45)
        plane = NumberPlane(x_range=[-7, 7, 1], y_range=[-4, 4, 1],
                            x_length=10, y_length=5.5)
        plane.add_coordinates()
        self.play(FadeIn(title), run_time=0.6)
        self.play(FadeIn(plane), run_time=1.6)
        n1 = mix("x_range=[-7,7,1]", "网格间隔 1", 22, YELLOW)
        n2 = mix("x_unit=%.2f" % plane.get_x_unit_size(), "每格屏幕长度", 22, TEAL)
        note = VGroup(n1, n2).arrange(RIGHT, buff=0.7).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(note), run_time=0.7)
        self.wait(3.0)
