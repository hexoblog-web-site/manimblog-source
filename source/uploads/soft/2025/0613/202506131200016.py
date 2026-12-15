# -*- coding: utf-8 -*-
"""151-5 实证：set_z_index(10) 把点提到不透明矩形之上。"""
from manim import *


class ZIndexLayer(Scene):
    def construct(self):
        title = Text("set_z_index：谁在上层，不由 add 的先后说了算",
                     font_size=27, color=WHITE)
        title.to_edge(UP, buff=0.38)

        def make_panel(cx, z, color, head, sub):
            center = np.array([cx, 0.25, 0])
            dot = Dot(center, radius=0.18, color=RED_B)
            if z is not None:
                dot.set_z_index(z)
            rect = Rectangle(
                width=4.2,
                height=2.5,
                color=BLUE_B,
                fill_color=BLUE_D,
                fill_opacity=1.0,
                stroke_width=3,
            ).move_to(center)
            head_t = Text(head, font_size=21, color=color)
            head_t.move_to([cx, 2.30, 0])
            sub_t = Text(sub, font_size=17, color=GREY_A)
            sub_t.move_to([cx, -1.85, 0])
            return VGroup(dot, rect, head_t, sub_t)

        left = make_panel(
            -3.3, None, RED_B,
            "默认 z_index = 0",
            "点先 add，矩形后 add → 点被盖住",
        )
        right = make_panel(
            3.3, 10, GREEN_B,
            "dot.set_z_index(10)",
            "点虽然先 add，仍然画在最上层",
        )

        note = Text(
            "绘制顺序：先按 z_index 排序；z 相同才看 add 顺序",
            font_size=18,
            color=YELLOW_B,
        )
        note.move_to([0, -2.85, 0])

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(left[2], right[2]), run_time=0.5)
        self.play(FadeIn(left[0], right[0]), run_time=0.5)
        self.play(FadeIn(left[1], right[1]), run_time=0.8)
        self.play(FadeIn(left[3], right[3], note), run_time=0.6)
        self.wait(1.0)
