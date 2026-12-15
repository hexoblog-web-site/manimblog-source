from manim import *

CN = "STLiti"
MONO = "Consolas"


class FadeFamily(Scene):
    """淡入淡出：FadeIn/FadeOut 走 _Fade->Transform；实测 shift/target_position/scale 三参数。"""

    def construct(self):
        title = VGroup(
            Text("淡入淡出：", font=CN, font_size=28, color=BLUE_B),
            Text("FadeIn / FadeOut", font=MONO, font_size=20, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        items = [
            ("FadeIn", "shift / target_position / scale", RED_B),
            ("FadeOut", "shift / target_position / scale", TEAL),
            ("FadeTransform", "stretch + dim_to_match", GOLD),
        ]
        cards = VGroup()
        for i, (name, note, col) in enumerate(items):
            x = -4.3 + i * 4.3
            bg = RoundedRectangle(
                width=3.95, height=3.5, corner_radius=0.12,
                stroke_color=col, stroke_width=1.5,
                fill_color=col, fill_opacity=0.07,
            ).move_to([x, 0.3, 0])
            nm = Text(name, font=MONO, font_size=22, color=col).move_to([x, 1.25, 0])
            nt = Text(note, font=MONO, font_size=13, color=GREY_B).move_to([x, -0.5, 0])
            cards.add(VGroup(bg, nm, nt))
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cards],
                              lag_ratio=0.24), run_time=1.7)

        sq = Square(side_length=1.1, color=RED_B, fill_opacity=0.5).move_to([-4.3, 0.3, 0])
        self.play(FadeIn(sq, shift=DOWN * 0.6), run_time=1.0)
        self.play(FadeOut(sq, shift=UP * 0.6), run_time=0.8)

        sq2 = Square(side_length=1.1, color=TEAL, fill_opacity=0.5).move_to([0, 0.3, 0])
        self.play(FadeIn(sq2, scale=1.6), run_time=0.9)
        self.play(FadeOut(sq2, scale=0.4), run_time=0.8)

        a = Square(side_length=0.8, color=GOLD, fill_opacity=0.4).move_to([3.7, 0.3, 0])
        b = Circle(radius=0.5, color=GOLD, fill_opacity=0.4).move_to([5.0, 0.3, 0])
        self.add(a, b)
        self.play(FadeTransform(a, b), run_time=1.2)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=YELLOW),
            Text("FadeIn", font=MONO, font_size=15, color=YELLOW),
            Text(" / ", font=MONO, font_size=15, color=YELLOW),
            Text("FadeOut", font=MONO, font_size=15, color=YELLOW),
            Text(" 并非 ", font=CN, font_size=15, color=YELLOW),
            Text("FadeTransform", font=MONO, font_size=15, color=YELLOW),
            Text(" 子类，而是 ", font=CN, font_size=15, color=YELLOW),
            Text("_Fade -> Transform", font=MONO, font_size=15, color=YELLOW),
            Text("。", font=CN, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 2.85)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)
