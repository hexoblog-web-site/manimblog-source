# -*- coding: utf-8 -*-
"""046 场景1：五个锚点方法 get_center/top/bottom/left/right。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class AnchorPoints(Scene):
    """锚点：get_center/top/bottom/left/right 在 side_length=2 正方形上的实测坐标。"""

    def construct(self):
        title = VGroup(
            Text("五个锚点", font=CN, font_size=30, color=BLUE_B),
            Text("  get_center / get_top / get_bottom / get_left / get_right",
                 font=MONO, font_size=15, color=BLUE_B),
        ).arrange(RIGHT, buff=0.1).to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        # 左侧正方形 + 五个锚点
        sq = Square(side_length=2, color=WHITE, stroke_width=3).move_to(LEFT * 3.6 + DOWN * 0.3)
        self.play(Create(sq), run_time=0.7)

        anchor_data = [
            ("center",  sq.get_center(),  YELLOW, "get_center()"),
            ("top",     sq.get_top(),     RED,    "get_top()"),
            ("bottom",  sq.get_bottom(),  BLUE,   "get_bottom()"),
            ("left",    sq.get_left(),    GREEN,  "get_left()"),
            ("right",   sq.get_right(),   PURPLE, "get_right()"),
        ]
        dots = VGroup()
        for name, pt, col, meth in anchor_data:
            dots.add(Dot(pt, radius=0.12, color=col))
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in dots],
                              lag_ratio=0.12), run_time=1.0)

        # 右侧：方法名 + 实测坐标
        rows = VGroup()
        for name, pt, col, meth in anchor_data:
            m = Text(meth, font=MONO, font_size=15, color=col)
            v = Text("= %s" % (str(np.round(pt, 2).tolist())),
                     font=MONO, font_size=13, color=WHITE)
            rows.add(VGroup(m, v).arrange(RIGHT, buff=0.15))
        rows.arrange(DOWN, buff=0.24, aligned_edge=LEFT).move_to(RIGHT * 3.1 + DOWN * 0.25)
        self.play(LaggedStart(*[FadeIn(r, shift=LEFT * 0.15) for r in rows],
                              lag_ratio=0.1), run_time=1.0)

        note = VGroup(
            Text("side_length=2：", font=CN, font_size=16, color=GREY_A),
            Text("top=+1", font=MONO, font_size=16, color=RED),
            Text("，", font=CN, font_size=16, color=GREY_A),
            Text("bottom=-1", font=MONO, font_size=16, color=BLUE),
            Text("，左右同理", font=CN, font_size=16, color=GREY_A),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.15)
        self.play(FadeIn(note, shift=UP * 0.08), run_time=0.6)
        self.wait(2.4)
