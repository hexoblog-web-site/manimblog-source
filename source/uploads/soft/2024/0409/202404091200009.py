from manim import *

CN = "STLiti"
MONO = "Consolas"

DATA = [["90", "100", "60"], ["66", "78", "83"]]


class LinesConfig(Scene):
    """内线本来就有，外框要自己开；粗细颜色走 line_config。"""

    def construct(self):
        title = VGroup(
            Text("include_outer_lines", font=MONO, font_size=28, color=BLUE_B),
            Text(" 与 line_config", font=CN, font_size=28, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14)
        title.to_edge(UP, buff=0.34)
        self.play(FadeIn(title), run_time=0.6)

        cap = Text("默认：内线有，外框没有", font=CN, font_size=21, color=GREY_A)
        t = Table(DATA).scale(1.12).move_to(UP * 0.7)
        cap.next_to(t, DOWN, buff=0.5)
        self.play(Create(t), run_time=1.0)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.3)

        # ---- 加外框 ----
        t1 = Table(DATA, include_outer_lines=True).scale(1.12).move_to(UP * 0.7)
        c1 = Text("include_outer_lines=True：四周补一圈", font=CN, font_size=21, color=TEAL)
        c1.next_to(t1, DOWN, buff=0.5)
        self.play(ReplacementTransform(t, t1), run_time=0.9)
        self.play(FadeTransform(cap, c1), run_time=0.4)
        self.wait(1.3)

        # ---- line_config ----
        t2 = Table(
            DATA,
            include_outer_lines=True,
            line_config={"stroke_width": 1, "color": GREEN},
        ).scale(1.12).move_to(UP * 0.7)
        c2 = VGroup(
            Text("line_config", font=MONO, font_size=21, color=GREEN),
            Text("：stroke_width=1，color=GREEN", font=CN, font_size=21, color=GREEN),
        ).arrange(RIGHT, buff=0.05)
        c2.next_to(t2, DOWN, buff=0.5)
        self.play(ReplacementTransform(t1, t2), run_time=0.9)
        self.play(FadeTransform(c1, c2), run_time=0.4)
        self.wait(1.4)

        # ---- include_inner_lines ----
        t3 = Table(
            DATA,
            include_outer_lines=True,
            include_inner_lines=False,
        ).scale(1.12).move_to(UP * 0.7)
        c3 = Text("include_inner_lines=False：反过来，只剩外框", font=CN, font_size=21, color=ORANGE)
        c3.next_to(t3, DOWN, buff=0.5)
        self.play(ReplacementTransform(t2, t3), run_time=0.9)
        self.play(FadeTransform(c2, c3), run_time=0.4)
        self.wait(2.2)
