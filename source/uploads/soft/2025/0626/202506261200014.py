# -*- coding: utf-8 -*-
"""154-4 实证：Swap 交换等式里的子对象，只换位置不换语义。"""
from manim import *


class EquationSwap(Scene):
    def construct(self):
        title = Text("等式里的 Swap：换的是位置，不是语义",
                     font_size=31, color=WHITE)
        title.to_edge(UP, buff=0.38)

        eq = MathTex(r"x + 5 = \quad 10").scale(1.7)
        eq.move_to([0, 1.05, 0])
        cap1 = Text("Swap(x, 5)：两个字符交换位置",
                    font_size=21, color=GREY_A)
        cap1.move_to([0, -0.05, 0])
        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(eq), run_time=0.7)
        self.play(FadeIn(cap1), run_time=0.5)
        self.wait(0.4)

        x, plus, five, equals, space, ten = eq[0].submobjects[:6]
        x.set_color(GREEN_B)
        five.set_color(BLUE)
        ten.set_color(RED)
        self.play(Swap(x, five, path_arc=0), run_time=1.8)
        self.wait(0.6)

        # 第二幕：切片整体交换，结果与数学语义无关
        self.play(FadeOut(eq), FadeOut(cap1), run_time=0.5)
        eq2 = MathTex(r"x + 5 = \quad 10").scale(1.5)
        eq2.move_to([0, 1.0, 0])
        cap2 = Text("Swap(eq[0][0:3], eq[0][4:6])：两组切片交换位置",
                    font_size=20, color=ORANGE)
        cap2.move_to([0, 0.0, 0])
        warn = Text("等式语义完全变了——Swap 不懂数学",
                    font_size=22, color=RED)
        warn.move_to([0, -1.15, 0])
        self.play(FadeIn(eq2), FadeIn(cap2), run_time=0.7)
        self.wait(0.4)
        self.play(Swap(eq2[0][0:3], eq2[0][4:6], path_arc=0), run_time=2.0)
        self.play(FadeIn(warn), run_time=0.6)
        self.wait(1.0)
