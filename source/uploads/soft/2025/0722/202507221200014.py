# -*- coding: utf-8 -*-
"""160-4 给 VGroup 设 z_index：family 默认 True 才管得住子对象。"""
from manim import *


class GroupZDemo(Scene):
    def construct(self):
        # 一块不透明的背景板
        board = Rectangle(width=7.2, height=3.4)
        board.set_fill(GREY_E, 1).set_stroke(GREY_B, 2)
        board.move_to([0, -0.3, 0])

        label = VGroup(
            Text("VGroup 里的文字", font_size=36, color=WHITE),
            Text("set_z_index 能不能压住背景板？", font_size=26, color=GREY_A),
        ).arrange(DOWN, buff=0.3)
        label.move_to(board.get_center())

        self.add(board, label)
        t1 = Text("文字在板的上面：后 add", font_size=24, color=GREY_A)
        t1.to_edge(UP, buff=0.4)
        self.add(t1)
        self.wait(1.1)

        # family=False：只改父对象，子对象还是 0
        label.set_z_index(-1, family=False)
        t2 = Text("family=False 只改父对象：画面没变", font_size=24,
                  color=YELLOW)
        t2.to_edge(UP, buff=0.4)
        self.play(Transform(t1, t2), run_time=0.6)
        self.wait(1.8)

        # family=True（默认）：连子对象一起改
        t4 = Text("改成 family=True（默认），整组沉到板下", font_size=24,
                  color=GREEN)
        t4.to_edge(UP, buff=0.4)
        self.play(Transform(t1, t4), run_time=0.5)
        label.set_z_index(-1)
        self.wait(1.8)
