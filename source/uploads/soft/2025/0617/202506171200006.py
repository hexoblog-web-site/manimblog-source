# -*- coding: utf-8 -*-
"""152-2 实证：三个对象用 updater 串成跟随链，只有头一个需要动画。"""
from manim import *


class FollowChain(Scene):
    def construct(self):
        title = Text("只让 A 动，B 和 C 自己跟上来",
                     font_size=31, color=WHITE)
        title.to_edge(UP, buff=0.38)

        a = VGroup(Dot(radius=0.20, color=BLUE),
                   Text("A", font_size=20, color=WHITE).move_to([0, -0.42, 0]))
        b = VGroup(Square(side_length=0.55, color=GREEN_B,
                          stroke_width=4, fill_opacity=0.2),
                   Text("B", font_size=19, color=WHITE).move_to([0, -0.48, 0]))
        c = VGroup(Triangle(color=ORANGE, stroke_width=4,
                            fill_opacity=0.2).scale(0.42),
                   Text("C", font_size=19, color=WHITE).move_to([0, -0.40, 0]))
        a.move_to([-2.6, 0.8, 0])
        b.move_to([-0.4, 0.8, 0])
        c.move_to([1.8, 0.8, 0])

        b.add_updater(lambda m: m.move_to(a.get_center() + RIGHT * 2.2))
        c.add_updater(lambda m: m.move_to(b.get_center() + RIGHT * 2.2))

        cap = Text("B 跟 A，C 跟 B：updater 在每帧渲染前读取对方位置",
                   font_size=20, color=GREY_A)
        cap.move_to([0, -1.35, 0])
        note = Text("不需要给 B、C 写任何 play()",
                    font_size=21, color=GREEN_B)
        note.move_to([0, -2.10, 0])

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(a), FadeIn(b), FadeIn(c),
                  FadeIn(cap), run_time=0.8)
        self.wait(0.4)

        self.play(a.animate.move_to([-1.2, -0.10, 0]), run_time=1.6)
        self.play(a.animate.move_to([1.0, 0.9, 0]), run_time=1.4)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(0.9)

        b.clear_updaters()
        c.clear_updaters()
