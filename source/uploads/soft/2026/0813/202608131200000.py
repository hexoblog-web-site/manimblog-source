# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *
import numpy as np
from scipy.optimize import root

class AutoDemo(Scene):
    def construct(self):
        sc = self
        # 以前你可能这样干（甚至更原始）

        # 手动定义寻根函数，还要选初始猜测值
        def f(x):
            return np.sin(x) - x/2

        # 需要手动调用 root 求解器，还有可能不收敛
        result = root(f, 1.8)  # 初始猜测还得靠蒙
        print(result.x)  # 输出 [1.89549427]
        __auto_mobj = (print(result.x))
        if isinstance(__auto_mobj, Mobject):
            self.add(__auto_mobj)
        self.wait(1)
