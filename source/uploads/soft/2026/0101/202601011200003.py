# -*- coding: utf-8 -*-
# 198.Manim边学边做-闪电特效怎么实现.md —— 对应正文代码块的完整可运行脚本。
# 原稿：https://juejin.cn/post/7555045897953968162
# 渲染：manim -qh -r 1920,1080 --fps 60 <本文件> LightningFlickerDemo

from manim import *
import numpy as np

class LightningAnimation(Animation):
    """
    闪电特效动画类（按掘金原稿补写的完整可运行实现）。

    通过创建多个带有尖锐转折的折线，并动态调整折线的形状、颜色和
    透明度来模拟闪电的效果；包含主闪电和分叉闪电效果。
    """

    def __init__(
        self,
        start_point,
        end_point,
        num_points=10,
        thickness_range=(0.1, 0.5),
        color=YELLOW,
        alpha_range=(0.5, 1),
        speed=1,
        num_forks=3,
        fork_probability=0.3,
        **kwargs
    ):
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
        self.rng = np.random.default_rng(7)

        # 主闪电 + 分叉闪电，统一放进一个 VGroup 作为 Animation 的 mobject
        self.lightning_line = VMobject().set_stroke(color, width=4)
        self.fork_lines = VGroup(*[
            VMobject().set_stroke(color, width=2)
            for _ in range(self.num_forks)
        ])
        super().__init__(VGroup(self.lightning_line, self.fork_lines), **kwargs)
        self.initialize_points()

    def initialize_points(self):
        """原稿 1.1：起点与终点间均匀分布转折点，沿垂直方向加随机偏移。"""
        perpendicular = np.array(
            [-self.direction[1], self.direction[0], 0.0]
        )
        offset_strength = self.distance * 0.1
        self.points = [self.start_point]
        for i in range(1, self.num_points + 1):
            t = i / (self.num_points + 1)
            point = self.start_point + t * self.vector
            random_offset = self.rng.uniform(-offset_strength, offset_strength)
            point = point + random_offset * perpendicular
            self.points.append(point)
        self.points.append(self.end_point)
        self.lightning_line.set_points_as_corners(self.points)

        # 原稿 1.2：随机选定主闪电上的分叉起点，生成带转折的分叉
        self.fork_specs = []
        for f in range(self.num_forks):
            line = self.fork_lines[f]
            if self.rng.random() > self.fork_probability:
                line.set_stroke(opacity=0)
                continue
            hi = max(3, len(self.points) - 2)
            fork_start_index = int(self.rng.integers(2, hi))
            fork_start_point = self.points[fork_start_index]
            fork_direction = self.direction + np.array(
                [self.rng.uniform(-0.5, 0.5),
                 self.rng.uniform(-0.5, 0.5), 0.0]
            )
            fork_direction = fork_direction / np.linalg.norm(fork_direction)
            length = self.distance * self.rng.uniform(0.16, 0.32)
            fork_pts = [fork_start_point]
            for j in range(1, 4):
                q = (fork_start_point + (j / 4) * length * fork_direction
                     + perpendicular * self.rng.uniform(-0.18, 0.18))
                fork_pts.append(q)
            fork_pts.append(fork_start_point + length * fork_direction)
            line.set_points_as_corners(fork_pts).set_stroke(
                self.color, width=2, opacity=self.alpha_range[1]
            )
            self.fork_specs.append(f)

    def interpolate_mobject(self, alpha):
        """原稿 1.3：正弦波控制闪烁、透明度、粗细，并让转折点持续抖动。"""
        time = self.speed * alpha
        flick = 0.5 + 0.5 * np.sin(time * 20)
        alpha_value = self.alpha_range[0] + (
            self.alpha_range[1] - self.alpha_range[0]
        ) * flick
        thickness = self.thickness_range[0] + (
            self.thickness_range[1] - self.thickness_range[0]
        ) * (0.5 + 0.5 * np.sin(time * 15))
        # Manim 的 stroke_width 以点为单位；原稿的 0.1~0.5 需放大后
        # 才能在 1080p 画面里看清，参数语义保持不变。
        stroke_width = 2.0 + 10.0 * thickness

        perpendicular = np.array(
            [-self.direction[1], self.direction[0], 0.0]
        )
        amp = self.distance * 0.018
        pts = list(self.points)
        for i in range(1, len(pts) - 1):
            pts[i] = pts[i] + perpendicular * amp * np.sin(time * 20 + i * 1.7)
        self.lightning_line.set_points_as_corners(pts).set_stroke(
            self.color, width=stroke_width, opacity=alpha_value
        )
        for f in self.fork_specs:
            self.fork_lines[f].set_stroke(
                self.color,
                width=stroke_width * 0.55,
                opacity=alpha_value * 0.8,
            )

class LightningFlickerDemo(Scene):
    """对应正文 1.3：正弦函数控制明暗闪烁与粗细变化。"""

    def construct(self):
        self.camera.background_color = "#0d0d1a"
        title = Text("闪电特效：动态变化与闪烁",
                     font="Microsoft YaHei", font_size=30).to_edge(UP)
        note = Text("interpolate_mobject / sin(time * 20)",
                    font="Consolas", font_size=20, color=YELLOW).next_to(title, DOWN)
        self.add(title, note)
        anim = LightningAnimation(
            [-5, 1.8, 0], [5, -1.8, 0],
            num_points=10, color=WHITE,
            thickness_range=(0.1, 0.6), alpha_range=(0.35, 1),
            speed=3, num_forks=4, fork_probability=0.5,
        )
        self.add(anim.mobject)
        self.play(anim, run_time=3)
        self.wait(0.6)
