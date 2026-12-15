from manim import *

CN = "STLiti"
MONO = "Consolas"


class ChainPitfall(Scene):
    """连续形变时 Transform 会留下残影，ReplacementTransform 只留下最后一个。"""

    def construct(self):
        title = VGroup(
            Text("链式变形的坑", font=CN, font_size=32, color=BLUE_B),
            Text("  square -> circle -> triangle", font=MONO, font_size=21, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        top_tag = Text("Transform（链式）", font=CN, font_size=18, color=BLUE).move_to(UP * 2.1 + LEFT * 4.3)
        bot_tag = Text("ReplacementTransform（链式）", font=CN, font_size=18, color=MAROON).move_to(DOWN * 0.1 + LEFT * 4.3)
        self.play(FadeIn(top_tag), FadeIn(bot_tag), run_time=0.5)

        xs = [LEFT * 3.5, ORIGIN, RIGHT * 3.5]
        top = [
            Square(color=GREEN, side_length=0.9).move_to(x + UP * 1.1)
            for x in xs
        ]
        bot = [
            Square(color=GREEN, side_length=0.9).move_to(x + DOWN * 1.2)
            for x in xs
        ]
        mid_top = Circle(color=BLUE, radius=0.45).move_to(xs[1] + UP * 1.1)
        end_top = Triangle(color=YELLOW).scale(0.42).move_to(xs[2] + UP * 1.1)
        mid_bot = Circle(color=BLUE, radius=0.45).move_to(xs[1] + DOWN * 1.2)
        end_bot = Triangle(color=YELLOW).scale(0.42).move_to(xs[2] + DOWN * 1.2)
        top[1] = mid_top
        top[2] = end_top
        bot[1] = mid_bot
        bot[2] = end_bot
        self.play(
            *[FadeIn(m, shift=DOWN * 0.1) for m in top + bot],
            run_time=0.6,
        )
        self.wait(0.3)

        self.play(
            Transform(top[0], top[1]),
            ReplacementTransform(bot[0], bot[1]),
            run_time=1.0,
        )
        self.play(
            Transform(top[1], top[2]),
            ReplacementTransform(bot[1], bot[2]),
            run_time=1.0,
        )

        top_note = VGroup(
            Text("顶层剩 ", font=CN, font_size=17, color=BLUE),
            Text("3", font=MONO, font_size=17, color=BLUE),
            Text(" 个对象，两个残影", font=CN, font_size=17, color=BLUE),
        ).arrange(RIGHT, buff=0.04).move_to(UP * 2.1 + RIGHT * 3.0)
        bot_note = VGroup(
            Text("顶层只剩 ", font=CN, font_size=17, color=MAROON),
            Text("1", font=MONO, font_size=17, color=MAROON),
            Text(" 个：最后一个 Triangle", font=CN, font_size=17, color=MAROON),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 0.1 + RIGHT * 3.0)
        self.play(FadeIn(top_note), FadeIn(bot_note), run_time=0.5)

        tip = VGroup(
            Text("链式形变优先用 ", font=CN, font_size=16, color=YELLOW),
            Text("ReplacementTransform", font=MONO, font_size=16, color=YELLOW),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 3.35)
        self.play(FadeIn(tip, shift=UP * 0.08), run_time=0.5)
        self.wait(2.2)
