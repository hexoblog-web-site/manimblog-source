# -*- coding: utf-8 -*-
"""三个更新类的源码一行与行为对照。"""
from manim import *


class ThreeClassCompare(Scene):
    def construct(self):
        title = Text("三个更新类怎么选：看函数拿到什么",
                     font_size=29, color=WHITE)
        title.to_edge(UP, buff=0.38)

        def make_row(y, num, code, desc, color):
            badge = Circle(radius=0.30, color=color, fill_color=color,
                           fill_opacity=0.25, stroke_width=2)
            badge.move_to([-5.35, y + 0.12, 0])
            n = Text(str(num), font_size=16, color=color)
            n.move_to(badge.get_center())
            c = Text(code, font="Consolas", font_size=19, color=color)
            c.move_to([-1.85, y + 0.30, 0])
            d = Text(desc, font_size=17, color=GREY_A)
            d.move_to([-1.10, y - 0.28, 0])
            return VGroup(badge, n, c, d)

        rows = VGroup(
            make_row(1.65, 1, "func(mobject)",
                     "每帧调用；alpha 被丢掉，总效果取决于帧数",
                     BLUE_B),
            make_row(0.00, 2, "func(mobject, rate_func(alpha))",
                     "进度驱动；默认 smooth，可传 linear 改匀速",
                     GREEN_B),
            make_row(-1.65, 3, "shift(tracked - current + diff)",
                     "只维护一个在 __init__ 时拍下的固定偏移",
                     ORANGE),
        )

        note = Text("共同点：都改写 interpolate_mobject()，都在 play() 的每一帧被调用",
                    font_size=18, color=YELLOW_B)
        note.move_to([0, -3.15, 0])

        self.play(FadeIn(title), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.25)
                                for r in rows],
                              lag_ratio=0.28),
                  run_time=1.6)
        self.play(FadeIn(note), run_time=0.5)

        box = SurroundingRectangle(rows[0], color=YELLOW_B,
                                   buff=0.12, stroke_width=2)
        self.play(Create(box), run_time=0.5)
        for i in (1, 2):
            self.play(Transform(box, SurroundingRectangle(
                rows[i], color=YELLOW_B, buff=0.12, stroke_width=2
            )), run_time=0.9)
            self.wait(0.3)
        self.wait(0.6)
