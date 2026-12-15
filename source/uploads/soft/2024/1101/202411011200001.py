# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> MenuArrange

from manim import *

class MenuArrange(Scene):
    def construct(self):
        # 创建按钮矩形
        rect_start = Rectangle(width=2, height=0.8, color=BLUE)
        rect_options = Rectangle(width=2, height=0.8, color=GREEN)
        rect_exit = Rectangle(width=2, height=0.8, color=RED)
        
        # 创建文本
        text_start = Text("Start", color=WHITE).scale(0.6)
        text_options = Text("Options", color=WHITE).scale(0.6)
        text_exit = Text("Exit", color=WHITE).scale(0.6)
        
        # 将文本放在矩形中心
        text_start.move_to(rect_start)
        text_options.move_to(rect_options)
        text_exit.move_to(rect_exit)
        
        # 创建按钮组（矩形+文本）
        button_start = VGroup(rect_start, text_start)
        button_options = VGroup(rect_options, text_options)
        button_exit = VGroup(rect_exit, text_exit)
        
        # 创建所有按钮的组
        buttons = VGroup(button_start, button_options, button_exit)
        
        # 垂直排列按钮
        buttons.arrange(DOWN, buff=0.3)
        
        self.play(Create(buttons))
