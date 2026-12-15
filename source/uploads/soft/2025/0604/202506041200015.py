# -*- coding: utf-8 -*-
"""四种编排方式同台对照：同一组点，不同节奏。"""
from manim import *


class FourClassCompare(Scene):
    def construct(self):
        title = Text("四种编排方式，同一个动作的不同节奏",
                     font_size=27, color=WHITE)
        title.to_edge(UP, buff=0.35)

        def mk_row(y, label, color):
            tag = Text(label, font="Consolas", font_size=16, color=GREY_B)
            tag.move_to([-5.2, y, 0])
            dots = VGroup(*[
                Dot([-3.4 + i * 1.35, y, 0], radius=0.16, color=color)
                for i in range(5)
            ])
            return tag, dots

        rows = [
            mk_row(2.0, "Group", BLUE_B),
            mk_row(0.7, "LaggedStart", TEAL_B),
            mk_row(-0.6, "LaggedMap", GREEN_B),
            mk_row(-1.9, "Succession", ORANGE),
        ]
        for tag, dots in rows:
            self.add(tag, dots)

        note = Text("同样 5 个点变红：并行 / 错开 / 批量 / 串行",
                    font_size=17, color=YELLOW).move_to([0, -3.1, 0])
        self.play(FadeIn(title), FadeIn(note), run_time=0.5)

        def anims_of(dots):
            return [d.animate(run_time=1.4).set_color(RED_B) for d in dots]

        g = rows[0][1]
        ls = rows[1][1]
        lm = rows[2][1]
        su = rows[3][1]

        self.play(
            AnimationGroup(*anims_of(g), lag_ratio=0),
            LaggedStart(*anims_of(ls), lag_ratio=0.2),
            LaggedStartMap(ApplyMethod, lm,
                           lambda m: (m.set_color, RED_B), lag_ratio=0.35,
                           run_time=1.4),
            Succession(*anims_of(su)),
            run_time=4.0,
        )
        self.wait(0.9)
