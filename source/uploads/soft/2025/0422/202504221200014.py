# -*- coding: utf-8 -*-
"""c2p 映射：把数据坐标 (x, f(x)) 换算成画面坐标，滑动窗口逐点演示。"""
from manim import *


class C2pMapping(Scene):
    def construct(self):
        title = Text("从数据坐标到画面坐标", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        sub = Text("ax.c2p(x, y)", font="Consolas",
                   font_size=18, color=GREY_B).next_to(title, DOWN, buff=0.12)
        self.add(title, sub)

        ax = Axes(x_range=[0, 10], y_range=[0, 100, 10],
                  axis_config={"include_tip": False}).scale(0.72).shift(DOWN * 0.4)
        func = lambda x: 2 * (x - 5) ** 2
        graph = ax.plot(func, color=MAROON, x_range=[0, 10])
        self.add(ax, graph)

        x0 = 2.0
        p = Dot(ax.c2p(x0, func(x0)), color=YELLOW, radius=0.13)
        h_line = DashedLine(ax.c2p(0, func(x0)), ax.c2p(x0, func(x0)),
                            color=TEAL, stroke_width=1.5)
        v_line = DashedLine(ax.c2p(x0, 0), ax.c2p(x0, func(x0)),
                            color=TEAL, stroke_width=1.5)
        self.add(p, h_line, v_line)

        note = Text("c2p(2, 18)：青线是两条投影", font="STLiti",
                    font_size=17, color=YELLOW).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(note), run_time=0.3)
        self.play(Indicate(p, scale_factor=1.4, run_time=2.2))
        x1 = 8.0
        self.play(p.animate.move_to(ax.c2p(x1, func(x1))),
                  Transform(h_line, DashedLine(ax.c2p(0, func(x1)),
                                                ax.c2p(x1, func(x1)),
                                                color=TEAL, stroke_width=1.5)),
                  Transform(v_line, DashedLine(ax.c2p(x1, 0),
                                                ax.c2p(x1, func(x1)),
                                                color=TEAL, stroke_width=1.5)),
                  run_time=2.2)
        note2 = Text("c2p(8, 18)：同一个 y，另一个 x", font="STLiti",
                     font_size=17, color=YELLOW).to_edge(DOWN, buff=0.4)
        self.play(FadeOut(note), run_time=0.2)
        self.play(FadeIn(note2), run_time=0.25)
        self.wait(0.4)
