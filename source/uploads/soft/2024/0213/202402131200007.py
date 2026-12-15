# -*- coding: utf-8 -*-
"""038 场景1：折线生成、垂直方向随机偏移与 sin 抖动。"""
from manim import *
import numpy as np

CN = "STLiti"
MONO = "Consolas"


class LightningAnimation(Animation):
    """逼真闪电：折线 + 分叉 + 正弦抖动 + 闪烁 + 发光叠层。"""

    def __init__(self, start_point, end_point, num_points=10,
                 thickness_range=(0.1, 0.5), color=YELLOW,
                 alpha_range=(0.5, 1), speed=2, num_forks=3,
                 fork_probability=1.0, seed=7, **kwargs):
        self.start_point = np.array(start_point, dtype=float)
        self.end_point = np.array(end_point, dtype=float)
        self.vector = self.end_point - self.start_point
        self.distance = float(np.linalg.norm(self.vector))
        self.direction = self.vector / self.distance
        self.num_points = int(num_points)
        self.thickness_range = thickness_range
        self.color = color
        self.alpha_range = alpha_range
        self.speed = speed
        self.num_forks = int(num_forks)
        self.fork_probability = fork_probability
        self.rng = np.random.default_rng(seed)
        self.perp = np.array([-self.direction[1], self.direction[0], 0.0])

        self.outer = VMobject()
        self.mid = VMobject()
        self.core = VMobject()
        self.main = VGroup(self.outer, self.mid, self.core)
        self.fork_lines = VGroup(*[VMobject() for _ in range(self.num_forks)])
        super().__init__(VGroup(self.main, self.fork_lines), **kwargs)
        self.initialize_points()

    def initialize_points(self):
        offset = self.distance * 0.1
        self.points = [self.start_point]
        for i in range(1, self.num_points + 1):
            t = i / (self.num_points + 1)
            pt = self.start_point + t * self.vector
            pt = pt + self.rng.uniform(-offset, offset) * self.perp
            self.points.append(pt)
        self.points.append(self.end_point)
        for layer in self.main:
            layer.set_points_as_corners(self.points)
        self.fork_specs = []
        for f in range(self.num_forks):
            line = self.fork_lines[f]
            if self.rng.random() > self.fork_probability:
                line.set_stroke(opacity=0)
                continue
            hi = max(3, len(self.points) - 2)
            fi = int(self.rng.integers(2, hi))
            fp = self.points[fi]
            fd = self.direction + np.array([self.rng.uniform(-0.5, 0.5),
                                            self.rng.uniform(-0.5, 0.5), 0.0])
            fd = fd / np.linalg.norm(fd)
            length = self.distance * self.rng.uniform(0.16, 0.32)
            fpts = [fp]
            for j in range(1, 4):
                fpts.append(fp + (j / 4) * length * fd
                            + self.perp * self.rng.uniform(-0.18, 0.18))
            fpts.append(fp + length * fd)
            line.set_points_as_corners(fpts)
            self.fork_specs.append(f)

    def interpolate_mobject(self, alpha):
        time = self.speed * alpha
        flick = 0.5 + 0.5 * np.sin(time * 20)
        av = self.alpha_range[0] + (self.alpha_range[1] - self.alpha_range[0]) * flick
        thick = self.thickness_range[0] + (
            self.thickness_range[1] - self.thickness_range[0]) * (
                0.5 + 0.5 * np.sin(time * 15))
        sw = 2.0 + 10.0 * thick
        amp = self.distance * 0.018
        pts = list(self.points)
        for i in range(1, len(pts) - 1):
            pts[i] = pts[i] + self.perp * amp * np.sin(time * 20 + i * 1.7)
        for layer, wf, of in ((self.outer, 2.2, 0.12),
                              (self.mid, 1.3, 0.40), (self.core, 0.6, 1.0)):
            layer.set_points_as_corners(pts).set_stroke(
                self.color, width=max(0.5, sw * wf), opacity=min(1.0, av * of))
        for f in self.fork_specs:
            self.fork_lines[f].set_stroke(
                self.color, width=max(0.5, sw * 0.4), opacity=av * 0.8)


class ZigzagAndJitter(Scene):
    def construct(self):
        self.camera.background_color = "#0d0d1a"
        title = VGroup(
            Text("折线与随机偏移", font=CN, font_size=30, color=YELLOW),
            Text("set_points_as_corners", font=MONO, font_size=18, color=WHITE),
        ).arrange(RIGHT, buff=0.2).to_edge(UP, buff=0.35)
        self.play(FadeIn(title), run_time=0.5)

        # 左：无偏移的直线
        straight = VMobject().set_points_as_corners([
            np.array([-5.4, 1.6, 0]), np.array([-0.8, 1.6, 0]),
        ]).set_stroke(GREY_B, width=3)
        lab1 = Text("无偏移：直线", font=CN, font_size=15, color=GREY_B).next_to(straight, DOWN, buff=0.2)

        # 右：垂直方向随机偏移的折线
        rng = np.random.default_rng(3)
        pts = [np.array([0.8, 1.6, 0])]
        for i in range(1, 13):
            t = i / 13
            base = np.array([0.8 + 4.6 * t, 1.6, 0])
            pts.append(base + rng.uniform(-0.5, 0.5) * np.array([0, 1, 0]))
        pts.append(np.array([5.4, 1.6, 0]))
        zig = VMobject().set_points_as_corners(pts).set_stroke(YELLOW, width=4)
        lab2 = Text("随机偏移：锯齿折线", font=CN, font_size=15, color=YELLOW).next_to(zig, DOWN, buff=0.2)
        self.play(Create(straight), FadeIn(lab1), run_time=0.6)
        self.play(Create(zig), FadeIn(lab2), run_time=1.0)

        f1 = VGroup(
            Text("垂直偏移：", font=CN, font_size=16, color=TEAL),
            Text("offset = rng.uniform(-d, d) * perpendicular", font=MONO, font_size=14, color=WHITE),
        ).arrange(RIGHT, buff=0.15).move_to(UP * 0.55)
        f2 = VGroup(
            Text("持续抖动：", font=CN, font_size=16, color=ORANGE),
            Text("amp * sin(time*20 + i*1.7)", font=MONO, font_size=14, color=WHITE),
        ).arrange(RIGHT, buff=0.15).next_to(f1, DOWN, buff=0.25)
        self.play(FadeIn(f1), FadeIn(f2), run_time=0.6)

        lightning = LightningAnimation(
            np.array([-3.0, -3.1, 0]), np.array([3.0, -2.3, 0]),
            num_points=11, color=YELLOW, num_forks=3,
            fork_probability=1.0, speed=2, seed=5,
        )
        self.play(lightning, run_time=2.6)
        self.wait(1.0)
