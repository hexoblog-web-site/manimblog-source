# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *

class AutoDemo(Scene):
    def construct(self):
        sc = self

        # 本站未附带示例字体文件，改用系统已安装的中文字体演示同一效果
        title = Text("用下载来的字体", font="Microsoft YaHei")
        self.add(title)
        self.wait(1)
