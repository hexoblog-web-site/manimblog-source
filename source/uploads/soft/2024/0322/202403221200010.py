from manim import *

CN = "STLiti"
MONO = "Consolas"


class AlignPoints(Scene):
    """点数不一致时 begin() 用 align_data 把源补齐到目标的点数。"""

    def construct(self):
        title = VGroup(
            Text("点数不一样怎么办", font=CN, font_size=32, color=BLUE_B),
            Text("  begin() -> align_data", font=MONO, font_size=22, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        # 两个点数卡片
        lcard = Rectangle(width=4.6, height=1.5, color=GREEN, stroke_width=2).shift(LEFT * 3.1 + UP * 1.55)
        rcard = Rectangle(width=4.6, height=1.5, color=BLUE, stroke_width=2).shift(RIGHT * 3.1 + UP * 1.55)
        self.play(Create(lcard), Create(rcard), run_time=0.6)

        lv = VGroup(
            Text("Square", font=MONO, font_size=22, color=GREEN),
            Text("  16 points", font=MONO, font_size=18, color=GREY_A),
        ).arrange(RIGHT, buff=0.14).move_to(lcard.get_center())
        rv = VGroup(
            Text("Circle", font=MONO, font_size=22, color=BLUE),
            Text("  32 points", font=MONO, font_size=18, color=GREY_A),
        ).arrange(RIGHT, buff=0.14).move_to(rcard.get_center())
        self.play(FadeIn(lv), FadeIn(rv), run_time=0.5)

        arrow = VGroup(
            Text("align_data", font=MONO, font_size=16, color=YELLOW),
        ).move_to(UP * 0.35)
        self.play(FadeIn(arrow), run_time=0.4)

        card = Rectangle(width=10.4, height=0.9, color=GOLD, stroke_width=2).shift(DOWN * 0.45)
        ct = VGroup(
            Text("源的 points 被补齐到 ", font=CN, font_size=17, color=GOLD),
            Text("32", font=MONO, font_size=17, color=GOLD),
            Text("，目标和 target_copy 不动", font=CN, font_size=17, color=GOLD),
        ).arrange(RIGHT, buff=0.04).move_to(card.get_center())
        self.play(Create(card), FadeIn(ct), run_time=0.6)

        sq = Square(color=GREEN).shift(LEFT * 2.5 + DOWN * 2.0)
        ci = Circle(color=BLUE).shift(RIGHT * 2.5 + DOWN * 2.0)
        self.play(FadeIn(sq), FadeIn(ci), run_time=0.5)
        self.play(Transform(sq, ci), run_time=1.6)

        tip = VGroup(
            Text("interpolate(1) 后与 target_copy 逐点差 ", font=CN, font_size=15, color=YELLOW),
            Text("0.000000", font=MONO, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.35)
        self.play(FadeIn(tip, shift=UP * 0.08), run_time=0.5)
        self.wait(2.2)
