# -*- coding: utf-8 -*-
import math
"""100-3 实证：start_angle 默认随奇偶变化，显式给定后是整体旋转。"""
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


class StartAngleDemo(Scene):
    def construct(self):
        title = Text("起始角：默认奇偶不同，也可手动指定", font="STLiti",
                     font_size=34, color=WHITE)
        title.to_edge(UP, buff=0.42)

        items = []
        specs = [
            (BLUE, "start_angle=None", "奇数默认九十度"),
            (RED, "start_angle=0", "顶点指向正右"),
            (GREEN, "start_angle=30", "整体旋转三十度"),
        ]
        for idx, (col, code, cn) in enumerate(specs):
            ang = None if idx == 0 else (0 if idx == 1 else 30 * DEGREES)
            kw = {} if ang is None else {"start_angle": ang}
            poly = RegularPolygon(n=5, radius=1.45, color=col,
                                  stroke_width=3.4, fill_opacity=0.12, **kw)
            cap = mix(code, cn, size=18, c1=col, c2=GREY_A)
            cap.next_to(poly, DOWN, buff=0.16)
            items.append(VGroup(poly, cap))

        items[0].shift(LEFT * 3.8)
        items[1].shift(ORIGIN)
        items[2].shift(RIGHT * 3.8)

        note = mix("rotate(angle)", "构造后才改朝向用 rotate", 21,
                   ORANGE, GREY_A)
        note.to_edge(DOWN, buff=0.32)

        self.play(FadeIn(title), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(it) for it in items], lag_ratio=0.18),
                  run_time=1.6)
        self.play(FadeIn(note), run_time=0.5)
        # 第三个五边形绕自己的外心（平移后的 RIGHT*3.8）再转 30 度
        self.play(Rotate(items[2][0], angle=30 * DEGREES,
                         about_point=RIGHT * 3.8, run_time=1.8))
        self.wait(1.6)
