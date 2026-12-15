from manim import *

import numpy as np

CN = "STLiti"
MONO = "Consolas"


class SliderLinkage(Scene):
    """一个滑动条驱动多个对象：三角形平移 + 向量箭头伸长 + 数值显示。"""

    def construct(self):
        t = ValueTracker(0)
        tri = Triangle(color=BLUE, fill_opacity=0.3).shift(LEFT * 3)
        arrow = Arrow(ORIGIN, ORIGIN, color=GREEN, buff=0)
        num = Text("0.00", font="Consolas", font_size=28).to_edge(UP)

        tri.add_updater(lambda m: m.move_to(LEFT * 3 + (RIGHT * 3 + UP) * t.get_value()))
        arrow.add_updater(lambda m: m.become(Arrow(
            LEFT * 3 + DOWN * 2, LEFT * 3 + DOWN * 2 + (RIGHT * 3 + UP) * t.get_value(),
            color=GREEN, buff=0,
        )))
        num.add_updater(lambda m: m.become(
            Text("%.2f" % t.get_value(), font="Consolas", font_size=28).to_edge(UP)))
        num.to_edge(UP)

        self.play(Create(tri), run_time=0.5)
        self.add(arrow, num)
        self.play(t.animate.set_value(1), run_time=2.5, rate_func=smooth)
        self.wait(1.0)
