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


class FadedRatio(Scene):
    """faded_line_ratio 四联对比：数量在画面里现场数出来。"""

    def construct(self):
        title = Text("faded_line_ratio 到底改了什么", font="STLiti",
                     font_size=32)
        title.to_edge(UP, buff=0.4)
        group = VGroup()
        for r in (1, 2, 3, 4):
            p = NumberPlane(x_range=[-3, 3, 1], y_range=[-2, 2, 1],
                            x_length=2.7, y_length=1.8, faded_line_ratio=r,
                            background_line_style=dict(stroke_color=BLUE_C,
                                                       stroke_width=2.4),
                            faded_line_style=dict(stroke_color=TEAL,
                                                  stroke_width=1.4,
                                                  stroke_opacity=0.9))
            cap = mix("r=%d" % r, "%d+%d" % (len(p.background_lines),
                                             len(p.faded_lines)), 18, YELLOW)
            cap.next_to(p, DOWN, buff=0.18)
            group.add(VGroup(p, cap))
        group.arrange(RIGHT, buff=0.45).next_to(title, DOWN, buff=0.55)
        self.play(FadeIn(title), run_time=0.6)
        for item in group:
            self.play(FadeIn(item, shift=UP * 0.15), run_time=0.55)
        note = mix("r=N", "每格细分成 N x N 小格，r=1 时没有淡化线", 20,
                   GREY_B)
        note.to_edge(DOWN, buff=0.4)
        self.play(FadeIn(note), run_time=0.7)
        self.wait(3.0)
