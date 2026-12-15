# -*- coding: utf-8 -*-
"""SmoothedVectorizedHomotopy：0.22.1 缺 VMobject 导入，必须打补丁。"""
from manim import *
import numpy as np
import manim.animation.movement as _movement

# 0.22.1 的 movement.py 把 VMobject 放进 TYPE_CHECKING，运行时未定义，
# 不打补丁会在 interpolate_submobject 里抛 NameError
_movement.VMobject = VMobject


class HomoVectorField(Scene):
    def construct(self):
        title = Text("向量场的平滑同伦：补丁不能省", font="STLiti",
                     font_size=29).to_edge(UP, buff=0.35)
        sub = Text("movement.VMobject = VMobject", font="Consolas",
                   font_size=19, color=GREY_B).next_to(title, DOWN,
                                                       buff=0.12)
        field = ArrowVectorField(
            lambda p: np.array([p[0], p[1], 0]) * 0.25,
            x_range=[-2.5, 2.5, 1], y_range=[-2, 2, 1], color=BLUE,
        )
        self.add(title, sub, field)

        def homotopy(x, y, z, t):
            return ((1 - 0.7 * t) * x, (1 - 0.7 * t) * y, 0)

        note = Text("每个箭头按比例缩短，make_smooth 让场更顺滑",
                    font="STLiti", font_size=19, color=YELLOW)
        note.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.4)
        self.play(SmoothedVectorizedHomotopy(homotopy, field),
                  run_time=2.8)
        self.wait(0.5)
