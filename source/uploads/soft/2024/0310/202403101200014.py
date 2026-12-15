# -*- coding: utf-8 -*-
"""044 场景3：-t 透明背景与 background_opacity 的关系。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class TransparentBg(Scene):
    """-t 把 background_opacity 设为 0；transparent 是 background_opacity<1 的只读 property。"""

    def construct(self):
        title = VGroup(
            Text("透明背景", font=CN, font_size=30, color=BLUE_B),
            Text("  -t / background_opacity", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        def checker(center, w=2.6, h=2.2, n=8):
            cx, cy = center[0], center[1]
            g = VGroup()
            dx, dy = w / n, h / n
            for i in range(n):
                for j in range(n):
                    sq = Square(side_length=max(dx, dy) * 1.02,
                                fill_color=GREY_B if (i + j) % 2 == 0 else WHITE,
                                fill_opacity=1, stroke_width=0)
                    sq.set_width(dx * 1.03).set_height(dy * 1.03)
                    sq.move_to([cx - w / 2 + dx * (i + 0.5),
                                cy - h / 2 + dy * (j + 0.5), 0])
                    g.add(sq)
            return g

        # 左：不透明
        left_bg = Rectangle(width=2.8, height=2.4, fill_color=BLACK,
                            fill_opacity=1, stroke_width=2, stroke_color=GREY_B)
        left_bg.move_to(LEFT * 3.3 + DOWN * 0.15)
        left_cir = Circle(radius=0.7, color=YELLOW, fill_opacity=0.6).move_to(left_bg.get_center())
        left_lab = VGroup(
            Text("默认", font=CN, font_size=16, color=GREY_A),
            Text(" background_opacity=1.0", font=MONO, font_size=14, color=YELLOW),
        ).arrange(DOWN, buff=0.1).next_to(left_bg, DOWN, buff=0.25)

        # 右：透明（棋盘格背景示意透明区域）
        right_bg = checker(RIGHT * 3.3 + DOWN * 0.15)
        right_frame = Rectangle(width=2.8, height=2.4, stroke_width=2, stroke_color=GREY_B)
        right_frame.move_to(RIGHT * 3.3 + DOWN * 0.15)
        right_cir = Circle(radius=0.7, color=TEAL, fill_opacity=0.6).move_to(right_frame.get_center())
        right_lab = VGroup(
            Text("-t 透明", font=CN, font_size=16, color=GREY_A),
            Text(" background_opacity=0.0", font=MONO, font_size=14, color=TEAL),
        ).arrange(DOWN, buff=0.1).next_to(right_frame, DOWN, buff=0.25)

        self.play(FadeIn(left_bg), FadeIn(left_cir), FadeIn(left_lab), run_time=0.8)
        self.play(FadeIn(right_bg), FadeIn(right_frame),
                  FadeIn(right_cir), FadeIn(right_lab), run_time=0.9)

        code = VGroup(
            Text("config.transparent  = (background_opacity < 1.0)",
                 font=MONO, font_size=14, color=WHITE),
            VGroup(
                Text("1.0 → False", font=MONO, font_size=14, color=YELLOW),
                Text("（默认）", font=CN, font_size=14, color=YELLOW),
                Text("   0.0 → True", font=MONO, font_size=14, color=YELLOW),
                Text("（-t）", font=CN, font_size=14, color=YELLOW),
            ).arrange(RIGHT, buff=0.02),
        ).arrange(DOWN, buff=0.14).move_to(DOWN * 2.65)
        box = SurroundingRectangle(code, color=GREY_B, buff=0.2,
                                   corner_radius=0.1, stroke_width=1.2)
        self.play(FadeIn(VGroup(box, code)), run_time=0.5)

        note = Text("transparent 是只读 property；要透明就设 background_opacity 或加 -t",
                    font=CN, font_size=14, color=GREY_A).move_to(DOWN * 3.35)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(2.2)
