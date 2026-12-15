# -*- coding: utf-8 -*-
"""151-4 实证：Axes.c2p 把数据坐标映射到场景坐标，不等同于裸坐标。"""
from manim import *


class C2pMapping(Scene):
    def construct(self):
        title = Text("ax.c2p 是两张坐标纸之间的翻译", font_size=29, color=WHITE)
        title.to_edge(UP, buff=0.38)

        plane = NumberPlane(
            x_range=[-7, 7, 1],
            y_range=[-4, 4, 1],
            background_line_style={
                "stroke_color": GREY_E,
                "stroke_width": 1,
                "stroke_opacity": 0.45,
            },
            faded_line_style={
                "stroke_opacity": 0.18,
            },
        )
        plane.set_z_index(-5)

        ax = Axes(
            x_range=[0, 10, 2],
            y_range=[0, 10, 2],
            x_length=6.0,
            y_length=6.0,
            axis_config={"include_tip": False, "stroke_width": 2},
        )
        ax.set_z_index(0)

        p_axes = ax.c2p(4, 3)
        p_scene = np.array([4.0, 3.0, 0.0])

        guide = ax.get_lines_to_point(p_axes, color=GREEN_B)
        dot_axes = Dot(p_axes, radius=0.11, color=GREEN_B)
        dot_axes.set_z_index(6)
        dot_scene = Dot(p_scene, radius=0.11, color=RED_B)
        dot_scene.set_z_index(6)

        lab_axes = Text("ax.c2p(4, 3) ≈ (2.40, 1.80)",
                        font_size=18, color=GREEN_B)
        lab_axes.next_to(dot_axes, DOWN + LEFT, buff=0.18)

        lab_scene = Text("场景坐标 (4, 3, 0)",
                         font_size=18, color=RED_B)
        lab_scene.next_to(dot_scene, RIGHT, buff=0.18)

        code1 = Text("c2p = coords_to_point", font_size=19, color=BLUE_B)
        code2 = Text("数据坐标 → 轴的比例 → 场景点",
                     font_size=18, color=GREY_A)
        note = Text("先 c2p，再 Dot / Polygon / Line",
                    font_size=18, color=YELLOW_B)

        panel = VGroup(code1, code2, note).arrange(
            DOWN, buff=0.35, aligned_edge=LEFT
        )
        panel.move_to(RIGHT * 4.0 + DOWN * 0.2)

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(plane), Create(ax), run_time=1.0)
        self.play(Create(guide), FadeIn(dot_axes, lab_axes), run_time=0.8)
        self.play(FadeIn(dot_scene, lab_scene), run_time=0.6)
        self.play(FadeIn(panel), run_time=0.6)
        self.wait(1.0)
