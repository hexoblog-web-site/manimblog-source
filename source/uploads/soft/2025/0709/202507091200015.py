# -*- coding: utf-8 -*-
"""157-4 不匹配的部分：淡出淡入 / 变形 / 淡变形，三种口径同屏对比。"""
from manim import *
from manim.animation.transform_matching_parts import (
    TransformMatchingShapes as TMS,
)


class MismatchModes(Scene):
    def construct(self):
        title = Text("不匹配的那部分，怎么处理", font_size=31, color=WHITE)
        title.to_edge(UP, buff=0.36)

        rows = [1.75, -0.05, -1.85]
        modes = [
            ("默认：圆淡出、三角淡入", GREY_A, {}),
            ("transform_mismatches=True：真的变形", TEAL_C,
             {"transform_mismatches": True}),
            ("fade_transform_mismatches=True：边淡边移", ORANGE,
             {"fade_transform_mismatches": True}),
        ]

        head_src = Text("起点", font_size=17, color=GREY_B)
        head_src.move_to([-5.05, 2.62, 0])
        head_tgt = Text("终点", font_size=17, color=GREY_B)
        head_tgt.move_to([-1.25, 2.62, 0])

        anims = []
        sources = VGroup()
        ghosts = VGroup()
        labels = VGroup()
        for y, (text, color, kw) in zip(rows, modes):
            c = Circle(radius=0.50, color=BLUE).move_to([-5.05, y, 0])
            t = Triangle(color=BLUE, radius=0.64).move_to([-1.25, y, 0])
            sources.add(c)
            g = c.copy().set_opacity(0.24)
            ghosts.add(g)
            anims.append(TMS(VGroup(c), VGroup(t), **kw))
            lb = Text(text, font_size=17, color=color)
            lb.move_to([1.10, y, 0], aligned_edge=LEFT)
            labels.add(lb)

        self.play(FadeIn(title), run_time=0.6)
        self.play(FadeIn(head_src), FadeIn(head_tgt), FadeIn(sources),
                  run_time=0.8)
        self.wait(0.6)

        self.play(FadeIn(ghosts), *anims, run_time=2.3)
        self.wait(0.3)
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.12) for l in labels],
                              lag_ratio=0.2), run_time=1.0)
        self.wait(0.8)

        cap = Text("两个开关都不传时，画面上根本没有发生变换",
                   font_size=23, color=GREY_A)
        cap.to_edge(DOWN, buff=0.34)
        self.play(FadeIn(cap, shift=UP * 0.15), run_time=0.6)
        self.wait(2.2)
