# -*- coding: utf-8 -*-
"""046 场景2：get_critical_point 八个方向 + direction 必填。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class CriticalPoints(Scene):
    """get_critical_point：U/D/L/R 组合八方向；0.22.1 direction 必填。"""

    def construct(self):
        title = VGroup(
            Text("get_critical_point", font=MONO, font_size=30, color=BLUE_B),
            Text(" 八个方向", font=CN, font_size=26, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        sq = Square(side_length=2, color=WHITE, stroke_width=3).move_to(LEFT * 3.0 + DOWN * 0.2)
        self.play(Create(sq), run_time=0.7)

        dirs = [
            ("UL", UL, TEAL), ("UR", UR, TEAL), ("DL", DL, BLUE), ("DR", DR, BLUE),
            ("UP", UP, YELLOW), ("DOWN", DOWN, RED), ("LEFT", LEFT, GREEN), ("RIGHT", RIGHT, PURPLE),
        ]
        pts = VGroup()
        labs = VGroup()
        for name, d, col in dirs:
            cp = sq.get_critical_point(d)
            pts.add(Dot(cp, radius=0.1, color=col))
            offset = {
                "UL": UL * 0.32, "UR": UR * 0.32, "DL": DL * 0.32, "DR": DR * 0.32,
                "UP": UP * 0.32, "DOWN": DOWN * 0.32, "LEFT": LEFT * 0.32, "RIGHT": RIGHT * 0.32,
            }[name]
            labs.add(Text(name, font=MONO, font_size=14, color=col).move_to(cp + offset))
        self.play(LaggedStart(*[FadeIn(p, scale=0.5) for p in pts], lag_ratio=0.08), run_time=1.0)
        self.play(FadeIn(labs), run_time=0.5)

        rows = VGroup()
        for name, d, col in dirs:
            cp = sq.get_critical_point(d)
            r = VGroup(
                Text("get_critical_point(", font=MONO, font_size=13, color=col),
                Text(name, font=MONO, font_size=13, color=YELLOW),
                Text(") = %s" % str(np.round(cp, 2).tolist()), font=MONO, font_size=12, color=WHITE),
            ).arrange(RIGHT, buff=0.02)
            rows.add(r)
        rows.arrange(DOWN, buff=0.13, aligned_edge=LEFT).move_to(RIGHT * 3.5 + DOWN * 0.25)
        self.play(LaggedStart(*[FadeIn(r, shift=LEFT * 0.1) for r in rows],
                              lag_ratio=0.07), run_time=1.0)

        note = VGroup(
            Text("0.22.1 里 direction 必填；不传参 → ", font=CN, font_size=15, color=GREY_A),
            Text("TypeError", font=MONO, font_size=15, color=RED),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.2)
        self.play(FadeIn(note, shift=UP * 0.08), run_time=0.6)
        self.wait(2.4)
