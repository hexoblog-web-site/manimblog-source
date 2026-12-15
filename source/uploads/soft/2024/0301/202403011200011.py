# -*- coding: utf-8 -*-
"""042 场景2：环形圆弧 AnnularSector 的 inner/outer_radius、angle、start_angle。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class AnnularSectorDemo(Scene):
    """环形弧 = 有厚度的弧；厚度 = outer_radius - inner_radius。"""

    def construct(self):
        title = VGroup(
            Text("环形圆弧 AnnularSector：", font=CN, font_size=26, color=BLUE_B),
            Text("inner_radius / outer_radius / angle / start_angle",
                 font=MONO, font_size=13, color=YELLOW),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.3)
        sub = Text("厚度 = outer_radius - inner_radius；角度含义与 Arc 一致",
                   font=CN, font_size=15, color=GREY_A).next_to(title, DOWN, buff=0.14)
        self.play(FadeIn(title, shift=DOWN * 0.12), FadeIn(sub), run_time=0.7)

        specs = [
            ("angle=PI/2\ninner=0.5 outer=1.5",
             {"inner_radius": 0.5, "outer_radius": 1.5, "angle": PI / 2}, BLUE_B),
            ("angle=PI\ninner=0.5 outer=1.5",
             {"inner_radius": 0.5, "outer_radius": 1.5, "angle": PI}, TEAL),
            ("start=PI/2 angle=PI/2\ninner=0.5 outer=1.5",
             {"start_angle": PI / 2, "angle": PI / 2,
              "inner_radius": 0.5, "outer_radius": 1.5}, PURPLE_B),
            ("thin ring\ninner=1.2 outer=1.5",
             {"inner_radius": 1.2, "outer_radius": 1.5,
              "angle": PI * 1.5}, ORANGE),
        ]
        cells = VGroup()
        for lab, kw, col in specs:
            sec = AnnularSector(color=col, fill_opacity=0.85, **kw).scale(0.7)
            labm = Text(lab, font=MONO, font_size=11, color=col,
                        line_spacing=1.2).next_to(sec, DOWN, buff=0.12)
            cells.add(VGroup(sec, labm))
        cells.arrange_in_grid(rows=2, cols=2, buff=(1.2, 1.0)).move_to(UP * 0.1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in cells],
                              lag_ratio=0.15), run_time=1.6)

        note1 = VGroup(
            Text("实测：AnnularSector 继承自 Arc，", font=CN, font_size=15,
                 color=GREY_A),
            Text("get_start()/get_end()/get_arc_center()", font=MONO,
                 font_size=12, color=TEAL),
            Text(" 都可以用。", font=CN, font_size=15, color=GREY_A),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 2.85)
        note2 = VGroup(
            Text("默认填充不透明：", font=CN, font_size=15, color=GREY_A),
            Text("fill_opacity=1, stroke_width=0", font=MONO, font_size=12,
                 color=YELLOW),
            Text("；描边需要自己设。", font=CN, font_size=15, color=GREY_A),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.3)
        self.play(FadeIn(note1), FadeIn(note2), run_time=0.6)
        self.wait(2.2)
