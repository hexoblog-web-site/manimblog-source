# -*- coding: utf-8 -*-
"""159-2 path_func：同一个 Transform，换轨迹函数就换运动路线。"""
import numpy as np

from manim import *


def wave_path(start, end, alpha):
    """线性插值 + 一段正弦抬起，整体像抛物线。"""
    base = start + (end - start) * alpha
    lift = np.sin(np.pi * alpha)
    return base + UP * 1.2 * lift


class PathFuncDemo(Scene):
    def construct(self):
        rows = [-1.9, 0.2, 2.3]
        x0, x1, xl = -4.4, 2.4, 4.9
        starts = [[x0, y, 0] for y in rows]
        ends = [[x1, y, 0] for y in rows]
        cols = [BLUE, YELLOW, RED]
        labels = ["默认：直线", "path_arc=PI/2", "自定义 path_func"]
        dots, targets = [], []
        for i in range(3):
            d = Dot(starts[i], color=cols[i], radius=0.14)
            t = Dot(ends[i], color=cols[i], radius=0.14)
            lb = Text(labels[i], font_size=19, color=cols[i])
            lb.move_to([xl, rows[i], 0])
            dots.append(d)
            targets.append(t)
            self.add(d, lb)
        tracers = [
            TracedPath(d.get_center, stroke_color=c, stroke_width=4)
            for d, c in zip(dots, cols)
        ]
        self.add(*tracers)
        self.wait(0.9)

        self.play(Transform(dots[0], targets[0]), run_time=1.4)
        self.wait(0.3)
        self.play(Transform(dots[1], targets[1], path_arc=PI / 2),
                  run_time=1.4)
        self.wait(0.3)
        self.play(Transform(dots[2], targets[2], path_func=wave_path),
                  run_time=1.6)
        self.wait(0.5)

        tip = Text("同一个 Transform，换 path_func 就换轨迹",
                   font_size=26, color=GREEN)
        tip.to_edge(DOWN, buff=0.3)
        self.play(FadeIn(tip), run_time=0.6)
        self.wait(1.8)
