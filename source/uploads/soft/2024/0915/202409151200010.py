# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *
dot = Dot()
path = Dot()

class AutoDemo(Scene):
    def construct(self):
        sc = self
        self.play(
            MoveAlongPath(dot, path),
            rate_func=linear,          # 匀速运动（默认）
            run_time=3
        )

        # 其他速度函数：
        # rate_func=smooth              # 平滑加减速
        # rate_func=there_and_back      # 往复运动
        # rate_func=slow_into           # 缓慢开始
        # rate_func=there_and_back,  # 关键参数：往复运动
        self.wait(1)
