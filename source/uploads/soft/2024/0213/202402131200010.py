# -*- coding: utf-8 -*-
"""038 场景2：分叉闪电系统——分叉起点、方向与长度。"""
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


class ForkSystem(Scene):
    def construct(self):
        self.camera.background_color = "#0d0d1a"
        title = VGroup(
            Text("分叉闪电系统", font=CN, font_size=30, color=YELLOW),
            Text("num_forks / fork_probability", font=MONO, font_size=17, color=WHITE),
        ).arrange(RIGHT, buff=0.2).to_edge(UP, buff=0.35)
        self.play(FadeIn(title), run_time=0.5)

        rows = [
            VGroup(
                Text("分叉起点：", font=CN, font_size=16, color=TEAL),
                Text("points[rng.integers(2, hi)]", font=MONO, font_size=14, color=WHITE),
            ).arrange(RIGHT, buff=0.25),
            VGroup(
                Text("分叉方向：", font=CN, font_size=16, color=ORANGE),
                Text("direction + random(-0.5, 0.5)", font=MONO, font_size=14, color=WHITE),
            ).arrange(RIGHT, buff=0.25),
            VGroup(
                Text("分叉长度：", font=CN, font_size=16, color=PURPLE_B),
                Text("distance * uniform(0.16, 0.32)", font=MONO, font_size=14, color=WHITE),
            ).arrange(RIGHT, buff=0.25),
        ]
        info = VGroup(*rows).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        info.to_edge(LEFT, buff=0.6).shift(UP * 0.7)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows],
                              lag_ratio=0.2), run_time=1.0)

        note = VGroup(
            Text("概率为 0 不显示分叉，为 1 则", font=CN, font_size=15, color=GREY_B),
            Text("num_forks", font=MONO, font_size=15, color=YELLOW),
            Text("个分叉全显示", font=CN, font_size=15, color=GREY_B),
        ).arrange(RIGHT, buff=0.12).to_edge(DOWN, buff=1.5)
        self.play(FadeIn(note), run_time=0.5)

        lightning = LightningAnimation(
            np.array([1.0, 2.6, 0]), np.array([5.4, -2.4, 0]),
            num_points=14, color=YELLOW, num_forks=5,
            fork_probability=1.0, speed=2, seed=21,
        )
        self.play(lightning, run_time=3.2)
        self.wait(1.4)
