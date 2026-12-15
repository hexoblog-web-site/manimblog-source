# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *
random = Dot()

class AutoDemo(Scene):
    def construct(self):
        sc = self
        def create_bubble(self):
            """创建单个彩色气泡"""
            # 随机大小
            size = random.uniform(*self.bubble_size_range)
            # 随机颜色
            color = random.choice(self.colors)
            # 创建圆形气泡
            bubble = Circle(radius=size, color=color, fill_opacity=0.4, stroke_width=2)

            # 随机初始位置（底部区域）
            x_pos = random.uniform(-config.frame_width / 2 + 1, config.frame_width / 2 - 1)
            y_pos = random.uniform(-config.frame_height / 2, -config.frame_height / 2 + 2)
            bubble.move_to([x_pos, y_pos, 0])

            # 存储气泡属性
            bubble.rise_speed = random.uniform(*self.rise_speed_range)
            bubble.growth_rate = random.uniform(*self.growth_rate_range)
            bubble.fade_rate = random.uniform(*self.fade_rate_range)
            bubble.initial_radius = size

            return bubble
        self.wait(1)
