# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *

class AutoDemo(Scene):
    def construct(self):
        sc = self
        # 创建小球和它们的径向直线
        dots = []
        lines = []

        for i in range(num_dots):
            # 计算每个小球的角度（均匀分布）
            angle = i * PI / num_dots

            # 创建径向直线（从中心到边缘）
            line = Line(
                max_radius * np.array([-2*np.cos(angle), -2*np.sin(angle), 0]),
                max_radius * np.array([2*np.cos(angle), 2*np.sin(angle), 0]),
                color=GRAY,
                stroke_opacity=1
            )
            lines.append(line)

            # 小球初始位置（在直线右端点）
            initial_pos = line.point_from_proportion(0.5 + 0.5 * np.sin(TAU - angle))
            dot = Dot(point=initial_pos, color=colors[i], radius=0.1)
            dots.append(dot)

        # 先画出所有径向直线
        self.play(
            LaggedStart(
                *[Create(line) for line in lines],
                lag_ratio=0.03,
                run_time=1.5
            )
        )

        # 显示小球
        self.play(
            LaggedStart(
                *[GrowFromCenter(dot) for dot in dots],
                lag_ratio=0.03,
                run_time=1.5
            )
        )
        self.wait(0.5)
        # 让小球沿径向直线运动，同时整体形成旋转滚动效果
        total_cycles = 2  # 总共完成4个周期
        animation_time = 6  # 动画总时间
        self.wait(1)
