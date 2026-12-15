# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *

class AutoDemo(Scene):
    def construct(self):
        sc = self
        t = ValueTracker(0)
        dot = Dot()
        dot.add_updater(lambda m: m.move_to(RIGHT * t.get_value()))
        t.set_value(2)
        dot.update()          # dot.get_center() -> [2. 0. 0.]
        dot.clear_updaters()  # 解除跟随
        __auto_mobj = (dot.clear_updaters())
        if isinstance(__auto_mobj, Mobject):
            self.add(__auto_mobj)
        self.wait(1)
