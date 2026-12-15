# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *
from typing import Callable

class AutoDemo(Scene):
    def construct(self):
        sc = self
        class GlowingTracedPath(VMobject):
            def __init__(
                self,
                traced_point_func: Callable,
                stroke_width: float = 2,
                stroke_color: ParsableManimColor | None = WHITE,
                dissipating_time: float | None = None,
                gradient_colors: list[ParsableManimColor] | None = None,  #
                glow_speed: int = 2,
                **kwargs,
            ):
                """
                构造函数

                Parameters:
                    traced_point_func - 回调函数，用于获取被追踪点的当前位置
                    stroke_width - 轨迹的宽度，默认为 2
                    stroke_color - 轨迹的基本颜色，默认为白色
                    dissipating_time - 轨迹的消散时间
                    gradient_colors - 颜色渐变列表
                    glow_speed - 闪光速度，控制轨迹闪光效果的快慢
                    **kwargs - 用于传递额外的关键字参数到父类VMobject的构造函数中
                """
                super().__init__(
                    stroke_color=stroke_color,
                    stroke_width=stroke_width,
                    **kwargs,
                )
                self.glow_speed = glow_speed

                if not gradient_colors is None:
                    self.set_color_by_gradient(gradient_colors)

                self.set_stroke(opacity=0.2)

                self.traced_point_func = traced_point_func
                self.dissipating_time = dissipating_time
                self.time = 1

                self.add_updater(self.update_path)

            def update_path(self, mob, dt):
                # 更新轨迹中的点
                new_point = self.traced_point_func()
                if not self.has_points():
                    self.start_new_path(new_point)

                self.time += dt
                t = self.time * self.glow_speed  # 控制脉冲速度
                intensity = 0.25 * np.sin(t) + 0.75  # 0.5-1之间波动
                # 动态调整透明度
                self.set_stroke(
                    opacity=intensity,  # 透明度波动
                )

                self.add_line_to(new_point)
                # 轨迹消散
                if self.dissipating_time:
                    if self.time - 1 > self.dissipating_time:
                        nppcc = self.n_points_per_curve
                        self.set_points(self.points[nppcc:])
        self.wait(1)
