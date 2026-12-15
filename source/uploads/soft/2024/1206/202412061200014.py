# -*- coding: utf-8 -*-
import math
"""107-4 标签跟随：get_corner 只在取数时算一次，形变后要重算。"""
from manim import *


class LabelFollow(Scene):
    def construct(self):
        title = Text("形变后，标签要重新定位", font="STLiti",
                     font_size=31, color=WHITE).to_edge(UP, buff=0.42)

        rect = Rectangle(width=4, height=2.4, color=BLUE)
        rect.set_fill(BLUE, opacity=0.3).shift(DOWN * 0.3)
        label = MathTex("A", color=YELLOW)

        def place(m):
            m.next_to(rect.get_corner(DOWN + LEFT), DOWN + LEFT, buff=0.2)

        label.add_updater(place)

        cap1 = Text("标签挂 updater：每帧重算 get_corner",
                    font="STLiti", font_size=19, color=TEAL
                    ).move_to([0, 2.1, 0])
        cap2 = Text("不挂 updater：标签留在原地",
                    font="STLiti", font_size=19, color=RED
                    ).move_to([0, -2.7, 0])

        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(rect), run_time=0.8)
        self.add(label)
        self.play(FadeIn(cap1), run_time=0.5)
        self.play(rect.animate.stretch(1.7, dim=0), run_time=1.8)
        label.clear_updaters()
        self.play(FadeIn(cap2), run_time=0.5)
        self.wait(1.2)
