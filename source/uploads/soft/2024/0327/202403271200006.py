from manim import *

CN = "STLiti"
MONO = "Consolas"


class LineMethods(Scene):
    """set_length / set_angle / set_path_arc：读长度用 get_length，斜率是 get_slope。"""

    def construct(self):
        title = VGroup(
            Text("动态改变直线", font=CN, font_size=32, color=BLUE_B),
            Text("  set_* / get_*", font=MONO, font_size=24, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        frame = Rectangle(width=11.6, height=2.6, color="#9AA0A6", stroke_width=2)
        frame.shift(UP * 0.6)
        self.play(Create(frame), run_time=0.6)

        l = Line(LEFT * 2, RIGHT * 2, color=BLUE)
        l.move_to(frame.get_center())
        self.play(Create(l), run_time=0.6)

        def badge(code, detail):
            return VGroup(
                Text(code, font=MONO, font_size=18, color=YELLOW),
                Text("   " + detail, font=MONO, font_size=15, color=GREY_A),
            ).arrange(RIGHT, buff=0.08).next_to(frame, DOWN, buff=0.28)

        steps = [
            ("Line(LEFT*2, RIGHT*2)", "get_length=4.000  angle=0.000  slope=0.000"),
            ("l.set_length(3)", "get_length=3.000  angle=0.000  slope=0.000"),
            ("l.set_angle(0.785)", "get_length=3.000  angle=0.785  slope~1.000"),
            ("l.set_path_arc(1)", "path_arc=1  n_points=32"),
        ]
        for i, (code, detail) in enumerate(steps):
            if i == 1:
                l.set_length(3)
            elif i == 2:
                l.set_angle(0.785)
            elif i == 3:
                l.set_path_arc(1)
            b = badge(code, detail)
            self.play(FadeIn(b), run_time=0.45)
            self.wait(0.9)
            if i != 3:
                self.play(FadeOut(b), run_time=0.3)

        tip = VGroup(
            Text("Line 没有 ", font=CN, font_size=16, color=RED),
            Text(".length", font=MONO, font_size=16, color=RED),
            Text(" 属性，读长度要 ", font=CN, font_size=16, color=RED),
            Text("get_length()", font=MONO, font_size=16, color=RED),
            Text("；没有 get_slot，只有 ", font=CN, font_size=16, color=RED),
            Text("get_slope", font=MONO, font_size=16, color=RED),
        ).arrange(RIGHT, buff=0.03).move_to(DOWN * 2.8)
        self.play(FadeIn(tip, shift=UP * 0.08), run_time=0.5)
        self.wait(2.2)
