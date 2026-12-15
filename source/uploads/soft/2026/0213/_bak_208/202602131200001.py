# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AnimatedSquare

from manim import *
import numpy as np
from numpy import array
run_time = 1
data = [[1, 2], [3, 4]]
def dot(pos, **kwargs):
    return Dot(pos, **kwargs)
class AnimatedSquare(Scene):
    def construct(self):
        # 创建一个蓝色正方形
        square = Square(color=BLUE, fill_opacity=0.7).shift(DOWN).scale(0.5)
        # 显示正方形
        self.play(Create(square))
        # 使用.animate语法创建一系列动画
        self.play(
            square.animate.set_fill(RED),  # 改变填充颜色
        )
        self.play(
            square.animate.rotate(PI / 6),  # 旋转45度
        )
        self.play(
            square.animate.shift(UP),  # 向上移动
        )
        self.play(
            square.animate.scale(1.5),  # 放大1.5倍
        )
        # 等待一段时间查看效果
        self.wait()
