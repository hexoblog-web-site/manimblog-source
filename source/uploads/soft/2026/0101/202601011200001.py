# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *

class AutoDemo(Scene):
    def construct(self):
        sc = self
        def interpolate_mobject(self, alpha):
            # 计算时间参数，使用正弦波来创造闪烁效果
            time = self.speed * alpha

            # 动态调整转折点位置
            # ...省略部分代码...

            # 动态调整透明度，创造闪烁效果
            alpha_value = self.alpha_range[0] + (
                self.alpha_range[1] - self.alpha_range[0]
            ) * (0.5 + 0.5 * np.sin(time * 20))
            self.lightning_line.set_stroke(opacity=alpha_value)

            # 动态调整粗细
            thickness = self.thickness_range[0] + (
                self.thickness_range[1] - self.thickness_range[0]
            ) * (0.5 + 0.5 * np.sin(time * 15))
            self.lightning_line.set_stroke(width=thickness)

            # ...省略部分代码...
        self.wait(1)
