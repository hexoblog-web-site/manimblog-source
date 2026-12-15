from manim import *

CN = "STLiti"
MONO = "Consolas"


class GroupMoveWhole(Scene):
    """整组移动：group.animate.shift 一次调用，组内相对位置始终不变。"""

    def construct(self):
        header = VGroup(
            Text("整组移动：", font=CN, font_size=28, color=TEAL),
            Text("group.animate.shift", font=MONO, font_size=23, color=TEAL),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.4)
        sub = Text("一次调用，全组同步平移", font=CN, font_size=18, color=GREY_B)
        sub.next_to(header, DOWN, buff=0.25)
        self.play(FadeIn(header), FadeIn(sub), run_time=0.5)

        group = VGroup(
            Circle(radius=0.55, color=BLUE, stroke_width=3),
            Square(side_length=1.05, color=YELLOW, stroke_width=3),
            Triangle(color=RED, stroke_width=3).scale(0.6),
        ).arrange(RIGHT, buff=0.9).shift(LEFT * 2.0)
        self.play(FadeIn(group), run_time=0.6)

        self.play(group.animate.shift(RIGHT * 4.0), run_time=1.4)
        self.play(group.animate.shift(UP * 1.4), run_time=0.9)
        self.play(group.animate.shift(LEFT * 4.0 + DOWN * 1.4), run_time=1.2)

        cap = VGroup(
            Text("三次 ", font=CN, font_size=17, color=GOLD),
            Text("shift", font=MONO, font_size=17, color=GOLD),
            Text("，队形始终不变", font=CN, font_size=17, color=GOLD),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 3.0)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.0)
