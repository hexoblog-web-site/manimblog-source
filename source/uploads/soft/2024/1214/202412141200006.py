# -*- coding: utf-8 -*-
import os

os.environ["PATH"] = ("D:/manim-tools/TinyTeX/TinyTeX/bin/windows"
                      + os.pathsep + os.environ.get("PATH", ""))

from manim import *  # noqa: E402


def mix(code, cn, size=22, c1=YELLOW, c2=GREY_B):
    """ASCII 用 Consolas、中文用 STLiti，同基线排列。code 必须是纯 ASCII。"""
    b = Text(cn, font="STLiti", font_size=size, color=c2)
    if not code:
        return b
    a = Text(code, font="Consolas", font_size=size, color=c1)
    return VGroup(a, b).arrange(RIGHT, buff=0.18, aligned_edge=DOWN)


class NumberLineLength(Scene):
    """length 决定屏幕长度，unit_size 是它反算出来的结果。"""

    def construct(self):
        title = Text("length 定尺寸，unit_size 被反算", font="STLiti",
                     font_size=34).to_edge(UP, buff=0.45)
        rows = VGroup()
        specs = [
            ("length=3", dict(x_range=[-5, 5, 1], length=3), TEAL),
            ("length=5", dict(x_range=[-5, 5, 1], length=5), TEAL),
            ("length=7", dict(x_range=[-5, 5, 1], length=7), TEAL),
            ("unit_size=0.7", dict(x_range=[-5, 5, 1], unit_size=0.7), YELLOW),
        ]
        for code, kw, col in specs:
            line = NumberLine(**kw)
            cap = mix(code, "实际长 %.1f，单位 %.2f" % (line.get_length(),
                                                     line.unit_size),
                      20, col)
            rows.add(VGroup(cap, line).arrange(DOWN, buff=0.10,
                                               aligned_edge=LEFT))
        rows.arrange(DOWN, buff=0.62).move_to(DOWN * 0.28)
        note = mix("length", "优先，两个都给时覆盖 unit_size",
                   21, YELLOW).to_edge(DOWN, buff=0.44)
        self.play(FadeIn(title), run_time=0.6)
        for row in rows:
            self.play(FadeIn(row[0]), Create(row[1]), run_time=0.8)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(2.2)
