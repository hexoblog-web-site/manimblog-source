# -*- coding: utf-8 -*-
"""speedinfo 的节点之间速度连续过渡，端点缺省值由源码自动补全。"""
from manim import *
import numpy as np


def speed_curve(points, x0, y0, width, height, color):
    curve = VMobject(color=color, stroke_width=3)
    coords = []
    for i, (node, speed) in enumerate(points):
        px = x0 + node * width
        py = y0 + (speed / 3.2) * height
        coords.append([px, py, 0])
        if i:
            px0 = x0 + points[i - 1][0] * width
            py0 = y0 + (points[i - 1][1] / 3.2) * height
            curve.start_new_path(np.array([px0, py0, 0]))
            curve.add_line_to(np.array([(px0 + px) / 2, py0, 0]))
            curve.add_line_to(np.array([(px0 + px) / 2, py, 0]))
            curve.add_line_to(np.array([px, py, 0]))
    return curve, coords


class SpeedInfoNodes(Scene):
    def construct(self):
        title = Text("速度节点：两端不写也有默认值", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        code = Text("speedinfo = {0.3: 0.2, 0.7: 3}", font="Consolas",
                    font_size=21, color=GREY_B).next_to(title, DOWN,
                                                        buff=0.12)
        # 源码自动补 0:1 与 1:3（沿用末段速度）
        pts = [(0, 1), (0.3, 0.2), (0.7, 3), (1, 3)]
        x0, y0 = -5.2, -1.9
        width, height = 10.4, 2.8
        curve, coords = speed_curve(pts, x0, y0, width, height, YELLOW)
        axis = Line([x0, y0, 0], [x0 + width, y0, 0],
                    color=GREY_D, stroke_width=2)
        self.add(title, code, axis, curve)

        labels = []
        for (node, speed), pos in zip(pts, coords):
            name = Text("%.1f : %s" % (node, speed), font="Consolas",
                        font_size=17, color=WHITE)
            name.move_to([pos[0], y0 - 0.42, 0])
            dot = Dot(radius=0.055, color=YELLOW).move_to(pos)
            labels.extend([name, dot])
        self.play(FadeIn(VGroup(*labels)), run_time=0.5)

        note = Text("0 补成 1 倍速，1 沿用最后一段的速度",
                    font="STLiti", font_size=19, color=YELLOW)
        note.to_edge(DOWN, buff=0.45)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(0.8)
        self.play(FadeOut(note), run_time=0.2)
        note2 = Text("节点之间平滑过渡，不是瞬间切换",
                     font="STLiti", font_size=19, color=YELLOW)
        note2.to_edge(DOWN, buff=0.45)
        self.play(FadeIn(note2), run_time=0.25)
        self.wait(1.0)
