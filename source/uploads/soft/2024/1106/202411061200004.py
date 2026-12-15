# -*- coding: utf-8 -*-
import math
"""100-1 实证：n 从 3 到 8 的正多边形墙，奇数尖朝上、偶数平顶。"""
import os

os.environ["PATH"] = ("D:/manim-tools/TinyTeX/TinyTeX/bin/windows"
                      + os.pathsep + os.environ.get("PATH", ""))

from manim import *  # noqa: E402


def mix(code, cn, size=20, c1=YELLOW, c2=GREY_B):
    """ASCII 用 Consolas、中文用 STLiti，同基线排列。"""
    b = Text(cn, font="STLiti", font_size=size, color=c2)
    if not code:
        return b
    a = Text(code, font="Consolas", font_size=size, color=c1)
    return VGroup(a, b).arrange(RIGHT, buff=0.14, aligned_edge=DOWN)


class PolygonWall(Scene):
    def construct(self):
        title = Text("正多边形墙：边数从三到八", font="STLiti",
                     font_size=36, color=WHITE)
        title.to_edge(UP, buff=0.42)

        palette = [BLUE, TEAL, GREEN, YELLOW, ORANGE, RED]
        cells = VGroup()
        for idx, n in enumerate(range(3, 9)):
            poly = RegularPolygon(n=n, radius=0.86, color=palette[idx],
                                  stroke_width=3.2, fill_color=palette[idx],
                                  fill_opacity=0.14)
            hint = "奇数尖朝上" if n % 2 else "偶数平顶"
            cap = mix("n=%d" % n, hint, size=18,
                      c1=palette[idx], c2=GREY_A)
            cap.next_to(poly, DOWN, buff=0.10)
            cells.add(VGroup(poly, cap))
        cells.arrange_in_grid(rows=2, cols=3, buff=(0.52, 0.66))
        cells.move_to(DOWN * 0.20)

        note1 = mix("start_angle=None", "默认起始角随奇偶变", 20, YELLOW)
        note2 = mix("even: 0deg / odd: 90deg", "偶数平顶 · 奇数尖朝上", 20,
                    TEAL, GREY_A)
        note = VGroup(note1, note2).arrange(DOWN, aligned_edge=LEFT, buff=0.10)
        note.to_edge(DOWN, buff=0.28)

        self.play(FadeIn(title), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(cell) for cell in cells],
                              lag_ratio=0.16), run_time=1.8)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(2.6)
