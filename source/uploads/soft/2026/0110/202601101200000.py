# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AnimatedBoundaryDemo

from manim import *

class AnimatedBoundaryDemo(Scene):
    def construct(self):
        # 创建矩形
        rect = Polygon(
            [-2, -1, 0],
            [2, -1, 0],
            [2, 1, 0],
            [-2, 1, 0],
        )
        
        # 动画边界
        boundary = AnimatedBoundary(
            rect,
            colors=[BLUE, GREEN, YELLOW],
            cycle_rate=3,
        )
        
        # 播放动画
        self.play(Create(rect))
        self.add(boundary)
        self.wait(3)
