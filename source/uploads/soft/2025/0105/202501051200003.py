# -*- coding: utf-8 -*-
"""耗时对比：-s 的耗时几乎与场景时长无关。"""
import os
os.environ["PATH"] = os.pathsep.join([
    "D:/manim-tools/TinyTeX/TinyTeX/bin/windows", os.environ.get("PATH", "")])
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class TimeCostCompare(Scene):
    def construct(self):
        title = cn("耗时：-s 几乎与时长无关", 26).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        base = Line(LEFT * 5.8, RIGHT * 5.8, color=GREY_B, stroke_width=2)
        base.shift(DOWN * 2.0)
        self.play(Create(base), run_time=0.5)

        # 实测数据：秒
        data = [
            ("Short", "plain", 4.22, BLUE_C, -4.2),
            ("Short", "-s", 4.02, YELLOW, -2.5),
            ("Long", "plain", 5.69, BLUE_C, 1.2),
            ("Long", "-s", 3.95, YELLOW, 2.9),
        ]
        scale = 0.52
        bars = VGroup()
        labels = VGroup()
        for scene_name, mode, sec, col, x in data:
            h = sec * scale
            bar = Rectangle(width=0.92, height=h, fill_color=col,
                            fill_opacity=0.55, stroke_color=col,
                            stroke_width=2.4)
            bar.move_to(base.get_center() + RIGHT * x + UP * h / 2)
            bars.add(bar)
            v = mono("%.2fs" % sec, 16, col).next_to(bar, UP, buff=0.12)
            labels.add(v)
        self.play(*[GrowFromEdge(b, DOWN) for b in bars], run_time=1.4)
        self.play(FadeIn(labels), run_time=0.5)

        p1 = base.get_center() + RIGHT * -3.35 + DOWN * 0.42
        p2 = base.get_center() + RIGHT * 2.05 + DOWN * 0.42
        tags = VGroup(
            cn("Short 0.3s", 15, WHITE).move_to(p1),
            cn("Long 16.0s", 15, WHITE).move_to(p2),
        )
        self.play(FadeIn(tags), run_time=0.4)

        c0 = cap("Long 16s: plain 5.69s / -s 3.95s",
                 "16 秒的场景用 -s 只花不到 4 秒，跟 0.3 秒的场景一样快", YELLOW)
        self.play(FadeIn(c0), run_time=0.6)
        self.wait(2.0)
