# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *

class AutoDemo(Scene):
    def construct(self):
        sc = self
        val = Integer(10.56)
        print(f"原始数据：{val.get_value()}")

        val.set_value(20.22)
        print(f"设置数据：{val.get_value()}")

        val.increment_value(3.9)
        print(f"递增数据：{val.get_value()}")
        __auto_mobj = (print(f'递增数据：{val.get_value()}'))
        if isinstance(__auto_mobj, Mobject):
            self.add(__auto_mobj)
        self.wait(1)
