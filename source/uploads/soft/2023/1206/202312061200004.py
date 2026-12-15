from manim import *

CN = "STLiti"
MONO = "Consolas"


class TransformBasics(Scene):
    """Transform 基础插值：Square 外观插值成 Circle，结束后留下的仍是源对象 square。0.22.1 实跑。"""

    def construct(self):
        title = VGroup(
            Text("Transform 基础插值", font=CN, font_size=30, color=BLUE_B),
            Text("  Square -> Circle", font=MONO, font_size=21, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.42)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.6)

        square = Square(side_length=2.2, color=GREEN, fill_opacity=0.45).shift(DOWN * 0.4)
        circle = Circle(radius=1.15, color=BLUE, fill_opacity=0.6).move_to(square.get_center())

        cap_before = VGroup(
            Text("动画前：", font=CN, font_size=18, color=YELLOW),
            Text("square", font=MONO, font_size=18, color=GREEN),
            Text("  · 16 个点", font=CN, font_size=16, color=YELLOW),
        ).arrange(RIGHT, buff=0.06).next_to(square, UP, buff=0.35)
        self.play(FadeIn(square), FadeIn(cap_before), run_time=0.7)
        self.wait(0.4)

        self.play(Transform(square, circle), run_time=2.2)

        cap_after = VGroup(
            Text("结束后：仍是 ", font=CN, font_size=18, color=YELLOW),
            Text("square", font=MONO, font_size=18, color=GREEN),
            Text("，外观 = ", font=CN, font_size=18, color=YELLOW),
            Text("circle", font=MONO, font_size=18, color=BLUE),
        ).arrange(RIGHT, buff=0.05).next_to(square, DOWN, buff=0.35)
        self.play(FadeTransform(cap_before, cap_after), run_time=0.6)

        note = VGroup(
            Text("目标 ", font=CN, font_size=15, color=GRAY_B),
            Text("circle", font=MONO, font_size=15, color=GRAY_B),
            Text(" 不必 ", font=CN, font_size=15, color=GRAY_B),
            Text("add", font=MONO, font_size=15, color=GRAY_B),
            Text(" 进场景；动画只改源对象的点与颜色", font=CN, font_size=15, color=GRAY_B),
        ).arrange(RIGHT, buff=0.05).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note, shift=UP * 0.1), run_time=0.6)
        self.wait(1.8)
