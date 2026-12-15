# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *

class AutoDemo(Scene):
    def construct(self):
        sc = self
        # 先加速后减速（小车启动停止效果）
        speedinfo = {
            0: 0.3,    # 开始时0.3倍慢速
            0.7: 1.8,  # 70%进度时1.8倍快速
            1: 0.2     # 结束时0.2倍慢速
        }

        # 匀速突然变慢（强调终点）
        speedinfo = {
            0: 1.0,    
            0.8: 1.0,  # 前80%保持原速
            1: 0.1     # 最后20%大幅减速
        }
        __auto_mobj = speedinfo
        if isinstance(__auto_mobj, Mobject):
            self.add(__auto_mobj)
        self.wait(1)
