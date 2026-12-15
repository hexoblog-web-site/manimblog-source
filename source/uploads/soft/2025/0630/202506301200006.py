# -*- coding: utf-8 -*-
"""155-2 setup 里备好数据与属性，construct 里直接用。"""
from manim import *


class SetupPrep(Scene):
    def setup(self):
        print("[setup] 准备数据与背景色")
        # 场景实例化后相机已建好，这里改颜色下一帧就生效
        self.camera.background_color = "#101B33"
        self.points = np.array([
            [0.0, 0.4, 0.0], [1.0, 1.6, 0.0], [2.0, 0.9, 0.0],
            [3.0, 2.1, 0.0], [4.0, 1.2, 0.0],
        ])
        self.note = "这份数据是在 setup() 里生成的"
        super().setup()

    def construct(self):
        title = Text("setup() 备料，construct() 只管画",
                     font_size=32, color=WHITE)
        title.to_edge(UP, buff=0.38)

        ax = Axes(x_range=[0, 4.4, 1], y_range=[0, 2.6, 0.5],
                  x_length=5.6, y_length=3.2,
                  axis_config={"color": GREY_B, "stroke_width": 2},
                  tips=False)
        ax.move_to([-2.6, -0.45, 0])
        graph = ax.plot_line_graph(
            self.points[:, 0], self.points[:, 1],
            line_color=TEAL_C, add_vertex_dots=True,
            vertex_dot_style=dict(fill_color=YELLOW, stroke_width=2),
            stroke_width=5,
        )

        lines = [
            "setup()",
            "self.points = ...",
            "self.note = ...",
            "",
            "construct()",
            "plot_line_graph(",
            "  self.points)",
        ]
        top = VGroup(*[
            Text(s, font_size=17, color=GREY_A) for s in lines[:3]
        ]).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        bot = VGroup(*[
            Text(s, font_size=17, color=GREY_A) for s in lines[4:]
        ]).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        bot.next_to(top, DOWN, aligned_edge=LEFT, buff=0.30)
        body = VGroup(top, bot).move_to([2.55, 0.0, 0], aligned_edge=LEFT)

        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(ax), run_time=1.0)
        self.play(Create(graph), run_time=1.4)
        self.play(FadeIn(body, shift=RIGHT * -0.2), run_time=0.8)

        cap = Text(self.note, font_size=21, color=YELLOW)
        cap.to_edge(DOWN, buff=0.42)
        self.play(FadeIn(cap, shift=UP * 0.12), run_time=0.6)
        self.wait(1.4)

        bg = Text("背景色 #101B33 也是在 setup() 里设的",
                  font_size=19, color=BLUE_B)
        bg.to_edge(DOWN, buff=0.72)
        self.play(FadeIn(bg), run_time=0.6)
        self.wait(1.2)
