from manim import *

CN = "STLiti"
MONO = "Consolas"


class PointAlignAndTwist(Scene):
    """点数对齐与扭曲：Square 16 点、Circle 32 点，begin() 自动对齐；点数/顺序差异大时扭曲。"""

    def construct(self):
        title = VGroup(
            Text("点数对齐与扭曲", font=CN, font_size=30, color=BLUE_B),
            Text("  align_points / pointwise_become_partial", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.6)

        sq1 = Square(side_length=1.5, color=GREEN, fill_opacity=0.35).move_to(UP * 1.5 + LEFT * 3.2)
        ci1 = Circle(radius=0.8, color=BLUE, fill_opacity=0.5).move_to(UP * 1.5 + RIGHT * 3.2)
        lab1 = VGroup(
            Text("Square ", font=MONO, font_size=16, color=GREEN),
            Text("16 点", font=CN, font_size=16, color=GREEN),
        ).arrange(RIGHT, buff=0.06).next_to(sq1, DOWN, buff=0.25)
        lab2 = VGroup(
            Text("Circle ", font=MONO, font_size=16, color=BLUE),
            Text("32 点", font=CN, font_size=16, color=BLUE),
        ).arrange(RIGHT, buff=0.06).next_to(ci1, DOWN, buff=0.25)
        self.play(FadeIn(sq1, ci1, lab1, lab2), run_time=0.7)

        cap1 = VGroup(
            Text("begin()", font=MONO, font_size=16, color=YELLOW),
            Text(" 自动 ", font=CN, font_size=16, color=YELLOW),
            Text("align_data", font=MONO, font_size=16, color=YELLOW),
            Text("：16 → 32，轮廓平滑", font=CN, font_size=16, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to(UP * 0.25)
        self.play(Transform(sq1, ci1), FadeIn(cap1), run_time=2.0)
        self.wait(0.3)

        sq2 = Square(side_length=1.5, color=GREEN, fill_opacity=0.35).move_to(DOWN * 1.5 + LEFT * 3.2)
        st2 = Star(n=5, outer_radius=0.85, inner_radius=0.4, color=RED, fill_opacity=0.45).move_to(DOWN * 1.5 + RIGHT * 3.2)
        lab3 = VGroup(
            Text("Square", font=MONO, font_size=15, color=GREEN),
            Text(" 16 点", font=CN, font_size=15, color=GREEN),
        ).arrange(RIGHT, buff=0.06).next_to(sq2, DOWN, buff=0.25)
        lab4 = VGroup(
            Text("Star", font=MONO, font_size=15, color=RED),
            Text(" 40 点", font=CN, font_size=15, color=RED),
        ).arrange(RIGHT, buff=0.06).next_to(st2, DOWN, buff=0.25)
        self.play(FadeIn(sq2, st2, lab3, lab4), run_time=0.7)

        cap2 = VGroup(
            Text("点数与顺序差异大 → ", font=CN, font_size=16, color=RED),
            Text("扭曲", font=CN, font_size=16, color=RED),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 0.25)
        self.play(Transform(sq2, st2), FadeIn(cap2), run_time=2.0)
        self.wait(0.4)

        tip = VGroup(
            Text("底层是逐点插值：", font=CN, font_size=14, color=GRAY_B),
            Text("pointwise_become_partial(vmob, a, b)", font=MONO, font_size=14, color=GRAY_B),
        ).arrange(RIGHT, buff=0.05).to_edge(DOWN, buff=0.22)
        self.play(FadeIn(tip), run_time=0.5)
        self.wait(1.3)
