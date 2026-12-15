from manim import *

CN = "STLiti"
MONO = "Consolas"


class ShiftDirectionBasics(Scene):
    """0.22.1 实跑：LEFT/RIGHT/UP/DOWN 是单位向量，shift 做相对位移且可叠加。"""

    def construct(self):
        title = VGroup(
            Text("平移基础：", font=CN, font_size=31, color=BLUE_B),
            Text("shift(LEFT / UP / RIGHT)", font=MONO, font_size=21, color=BLUE_B),
        ).arrange(RIGHT, buff=0.18).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        circle = Circle(radius=0.72, color=TEAL, stroke_width=4).shift(LEFT * 4.6)
        square = Square(side_length=1.45, color=GOLD, stroke_width=4)
        triangle = Triangle(color=RED, stroke_width=4).shift(RIGHT * 4.6)
        shapes = VGroup(circle, square, triangle)
        labels = VGroup(
            Text("shift(LEFT)", font=MONO, font_size=15, color=TEAL),
            Text("原点", font=CN, font_size=16, color=GOLD),
            Text("shift(RIGHT)", font=MONO, font_size=15, color=RED),
        )
        for lab, m in zip(labels, shapes):
            lab.next_to(m, DOWN, buff=0.32)

        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.25) for m in shapes],
                              lag_ratio=0.22), run_time=1.15)
        self.play(FadeIn(labels), run_time=0.35)

        hint = Text("相对位移可叠加：连续 shift 累加向量", font=CN, font_size=18, color=GOLD)
        hint.next_to(title, DOWN, buff=0.42)
        self.play(FadeIn(hint), run_time=0.35)

        tracker = Dot(radius=0.07, color=WHITE).move_to(square.get_center())
        self.play(FadeIn(tracker), run_time=0.25)
        self.play(square.animate.shift(UP), run_time=0.55)
        self.play(square.animate.shift(2 * RIGHT + DOWN), run_time=0.65)
        self.play(FadeOut(tracker), run_time=0.25)

        note = VGroup(
            Text("实测 LEFT=", font=CN, font_size=14, color=GREY_B),
            Text("[-1,0,0]", font=MONO, font_size=14, color=TEAL),
            Text("；", font=CN, font_size=14, color=GREY_B),
            Text("shift(2*RIGHT+DOWN)", font=MONO, font_size=14, color=TEAL),
            Text(" 位移 ", font=CN, font_size=14, color=GREY_B),
            Text("[2,-1,0]", font=MONO, font_size=14, color=TEAL),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.05)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(1.5)
