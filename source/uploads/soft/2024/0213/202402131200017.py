# -*- coding: utf-8 -*-
"""038 场景4：综合示例——黄/白/蓝三种闪电的参数组合。"""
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


class LightningShowcase(Scene):
    def construct(self):
        self.camera.background_color = "#0d0d1a"
        title = VGroup(
            Text("综合示例", font=CN, font_size=30, color=YELLOW),
            Text("color / speed / forks", font=MONO, font_size=18, color=WHITE),
        ).arrange(RIGHT, buff=0.2).to_edge(UP, buff=0.35)
        self.play(FadeIn(title), run_time=0.5)

        yellow = LightningAnimation(
            np.array([-5.4, 2.6, 0]), np.array([-0.8, -1.4, 0]),
            num_points=15, color=YELLOW, num_forks=5,
            fork_probability=1.0, speed=2, seed=7,
        )
        ylab = VGroup(
            Text("黄色对角：", font=CN, font_size=15, color=YELLOW),
            Text("num_points=15, num_forks=5", font=MONO, font_size=13, color=GREY_B),
        ).arrange(RIGHT, buff=0.15).move_to(UP * 1.0 + LEFT * 3.0)
        self.play(FadeIn(ylab), run_time=0.4)
        self.play(yellow, run_time=2.2)

        white = LightningAnimation(
            np.array([5.2, 2.6, 0]), np.array([1.0, -1.4, 0]),
            num_points=12, color=WHITE, num_forks=4,
            fork_probability=1.0, speed=1.5, seed=14,
        )
        wlab = VGroup(
            Text("白色对角：", font=CN, font_size=15, color=WHITE),
            Text("color=WHITE, speed=1.5", font=MONO, font_size=13, color=GREY_B),
        ).arrange(RIGHT, buff=0.15).move_to(UP * 1.0 + RIGHT * 3.0)
        self.play(FadeIn(wlab), run_time=0.4)
        self.play(white, run_time=2.2)

        blue = LightningAnimation(
            np.array([0, -0.2, 0]), np.array([0, -3.4, 0]),
            num_points=8, color=BLUE, num_forks=3,
            fork_probability=1.0, speed=3, seed=28,
        )
        blab = VGroup(
            Text("蓝色垂直：", font=CN, font_size=15, color=BLUE_B),
            Text("color=BLUE, speed=3", font=MONO, font_size=13, color=GREY_B),
        ).arrange(RIGHT, buff=0.15).move_to(DOWN * 2.4)
        self.play(FadeIn(blab), run_time=0.4)
        self.play(blue, run_time=2.0)

        summary = VGroup(
            Text("折线定形状，分叉加层次，", font=CN, font_size=16, color=TEAL),
            Text("sin", font=MONO, font_size=16, color=ORANGE),
            Text("控闪烁，叠层做发光", font=CN, font_size=16, color=TEAL),
        ).arrange(RIGHT, buff=0.12).to_edge(DOWN, buff=0.2)
        self.play(FadeIn(summary), run_time=0.5)
        self.wait(1.2)
