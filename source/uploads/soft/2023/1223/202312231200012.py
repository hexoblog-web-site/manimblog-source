from manim import *

CN = "STLiti"
MONO = "Consolas"


class GrowFamily(Scene):
    """生长收缩：GrowFromCenter 继承 GrowFromPoint；ShrinkToCenter 继承 ScaleInPlace->ApplyMethod。"""

    def construct(self):
        title = VGroup(
            Text("生长与收缩：", font=CN, font_size=28, color=BLUE_B),
            Text("GrowFromCenter / ShrinkToCenter", font=MONO, font_size=19, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        items = [
            ("GrowFromCenter", "-> GrowFromPoint", RED_B),
            ("GrowFromEdge", "edge=LEFT/RIGHT/UP/DOWN", TEAL),
            ("ShrinkToCenter", "-> ScaleInPlace", GOLD),
        ]
        cards = VGroup()
        for i, (name, note, col) in enumerate(items):
            x = -4.3 + i * 4.3
            bg = RoundedRectangle(
                width=3.95, height=3.5, corner_radius=0.12,
                stroke_color=col, stroke_width=1.5,
                fill_color=col, fill_opacity=0.07,
            ).move_to([x, 0.3, 0])
            nm = Text(name, font=MONO, font_size=19, color=col).move_to([x, 1.25, 0])
            nt = Text(note, font=MONO, font_size=12.5, color=GREY_B).move_to([x, -0.5, 0])
            cards.add(VGroup(bg, nm, nt))
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cards],
                              lag_ratio=0.24), run_time=1.7)

        sq = Square(side_length=2, color=RED_B, fill_opacity=0.4).move_to([-4.3, 0.3, 0])
        self.play(GrowFromCenter(sq), run_time=1.1)
        self.play(ShrinkToCenter(sq), run_time=0.9)

        sq2 = Square(side_length=2, color=TEAL, fill_opacity=0.4).move_to([0, 0.3, 0])
        self.play(GrowFromEdge(sq2, LEFT), run_time=1.1)
        self.play(ShrinkToCenter(sq2), run_time=0.9)

        sq3 = Circle(radius=1, color=GOLD, fill_opacity=0.4).move_to([4.3, 0.3, 0])
        self.play(GrowFromCenter(sq3), run_time=1.1)
        self.play(FadeOut(sq3), run_time=0.5)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=YELLOW),
            Text("GrowFromCenter", font=MONO, font_size=14, color=YELLOW),
            Text(" 起始宽度 ", font=CN, font_size=15, color=YELLOW),
            Text("0", font=MONO, font_size=14, color=YELLOW),
            Text("，结束 ", font=CN, font_size=15, color=YELLOW),
            Text("2", font=MONO, font_size=14, color=YELLOW),
            Text("；", font=CN, font_size=15, color=YELLOW),
            Text("ShrinkToCenter", font=MONO, font_size=14, color=YELLOW),
            Text(" 正好相反。", font=CN, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 2.85)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)
