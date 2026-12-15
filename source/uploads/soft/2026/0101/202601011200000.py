# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *

class AutoDemo(Scene):
    def construct(self):
        sc = self
        # 初始化闪电的转折点
        def initialize_points(self):
            # 在起点和终点之间均匀分布转折点
            for i in range(1, self.num_points + 1):
                t = i / (self.num_points + 1)
                # 基础位置
                self.points[i] = self.start_point + t * self.vector
                # 添加随机偏移
                perpendicular = np.array([-self.direction[1], self.direction[0], 0])
                offset_strength = self.distance * 0.1
                random_offset = np.random.uniform(-offset_strength, offset_strength)
                self.points[i] += random_offset * perpendicular
        self.wait(1)
