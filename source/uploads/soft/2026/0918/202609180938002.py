# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *

class AutoDemo(Scene):
    def construct(self):
        sc = self

        CN_FONT = "Microsoft YaHei"  # macOS 改 "PingFang SC"，Linux 改 "Noto Sans CJK SC"


        def cn(text, **kwargs):
            return Text(text, font=CN_FONT, **kwargs)
        self.wait(1)
