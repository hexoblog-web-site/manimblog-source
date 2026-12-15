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


class NumberLineLog(Scene):
    """LogBase 让等距刻度装 10 的幂，rotation 把数轴立起来。"""

    def construct(self):
        title = Text("对数刻度与竖直数轴", font="STLiti",
                     font_size=34).to_edge(UP, buff=0.45)
        log_line = NumberLine(x_range=[0, 4, 1], length=7.0,
                              scaling=LogBase(base=10), include_numbers=True,
                              font_size=28).shift(LEFT * 2.8 + UP * 1.7)
        cap1 = mix("scaling=LogBase(10)", "等距刻度装 10 的幂", 20, TEAL
                   ).next_to(log_line, UP, buff=0.28)
        mid = Dot(log_line.n2p(100), color=YELLOW, radius=0.09)
        t1 = mix("n2p(100)", "正好落在屏幕正中", 19, YELLOW
                 ).next_to(mid, DOWN, buff=1.05)
        t2 = mix("n2p(50)", "只走到 43% 的位置", 19, GREY_B
                 ).next_to(t1, DOWN, buff=0.22)
        v_line = NumberLine(x_range=[-3, 3, 1], length=2.8, rotation=PI / 2,
                            include_numbers=True, font_size=24,
                            label_direction=LEFT
                            ).shift(RIGHT * 3.4 + DOWN * 1.3)
        cap2 = mix("rotation=PI/2", "标签换到左侧", 20, ORANGE
                   ).next_to(v_line, UP, buff=0.22)
        note = mix("LogBase(10)", "刻度是 10 的幂，越界也不裁剪",
                   20, YELLOW).to_edge(DOWN, buff=0.44)
        self.play(FadeIn(title), run_time=0.6)
        self.play(Create(log_line), FadeIn(cap1), run_time=1.2)
        self.play(FadeIn(mid, scale=0.5), FadeIn(t1), run_time=0.7)
        self.play(FadeIn(t2), run_time=0.6)
        self.play(Create(v_line), FadeIn(cap2), run_time=1.2)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(2.4)
