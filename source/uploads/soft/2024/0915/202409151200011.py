# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> SimpleMovingPointThree

from manim import *

class SimpleMovingPointThree(Scene):
    def construct(self):
        # 创建A点和B点
        A = LEFT * 3
        B = RIGHT * 3
        
        # 创建线段AB
        line_AB = Line(A, B, color=BLUE)
        
        # 创建标签
        label_A = Text("A").next_to(A, DOWN)
        label_B = Text("B").next_to(B, DOWN)
        
        # 创建动点P
        P = Dot(color=RED)
        label_P = Text("P", color=RED).next_to(P, UP, buff=0.1)
        
        # 让标签跟随P点
        label_P.add_updater(lambda m: m.next_to(P, UP, buff=0.1))
        
        # 显示所有元素
        self.add(line_AB, label_A, label_B, P, label_P)
        self.wait(0.5)
        
        # 让P点在线段AB上运动
        for i in range(3):
            # 正向运动
            self.play(
                MoveAlongPath(P, line_AB),
                rate_func=there_and_back,
                run_time=6
            )
        
        self.wait()
