# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> TransformExample3

from manim import *

class TransformExample3(Scene):
    def construct(self):
        # 创建一个六边形
        hexagon = RegularPolygon(n=6)
        
        # 保存六边形的初始状态
        self.play(Create(hexagon))
        self.wait()
        hexagon.save_state()
        self.wait()
        
        # 将六边形变换为一个星形
        star = Star(color=RED)
        self.play(Transform(hexagon, star))
        self.wait()
        
        # 对六边形进行一系列变换
        self.play(hexagon.animate.set_color(YELLOW).set_opacity(0.4))
        self.play(hexagon.animate.shift(RIGHT).scale(2))
        self.play(hexagon.animate.rotate(PI * 0.75))
        self.wait()
        
        # 使用 Restore 恢复六边形的初始状态
        self.play(Restore(hexagon))
        self.wait()
