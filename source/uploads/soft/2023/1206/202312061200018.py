from manim import *

CN = "STLiti"
MONO = "Consolas"


class TransformInPractice(Scene):
    """综合应用：Transform + path_arc 弧线路径 + ReplacementTransform 链式换源 + 选型提示。"""

    def construct(self):
        title = VGroup(
            Text("综合应用：形变动画怎么串", font=CN, font_size=29, color=BLUE_B),
            Text("  Transform + path_arc + ReplacementTransform", font=MONO, font_size=17, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.6)

        sq = Square(side_length=1.8, color=GREEN, fill_opacity=0.35).shift(LEFT * 3.6 + DOWN * 0.25)
        self.play(FadeIn(sq), run_time=0.5)

        ci = Circle(radius=0.95, color=BLUE, fill_opacity=0.55).shift(RIGHT * 3.6 + DOWN * 0.25)
        self.play(Transform(sq, ci, path_arc=PI / 2), run_time=2.0)

        cap1 = VGroup(
            Text("弧线路径：", font=CN, font_size=16, color=YELLOW),
            Text("path_arc=PI/2", font=MONO, font_size=16, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 1.55)
        self.play(FadeIn(cap1), run_time=0.5)

        tri = Triangle(color=RED, fill_opacity=0.45).move_to(sq.get_center())
        self.play(ReplacementTransform(sq, tri), run_time=1.5)

        cap2 = VGroup(
            Text("链式换源：", font=CN, font_size=16, color=RED),
            Text("ReplacementTransform", font=MONO, font_size=15, color=RED),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 2.1)
        self.play(FadeIn(cap2), run_time=0.5)

        summary = VGroup(
            Text("保留源用 ", font=CN, font_size=15, color=GRAY_B),
            Text("Transform", font=MONO, font_size=15, color=GREEN),
            Text("；换源用 ", font=CN, font_size=15, color=GRAY_B),
            Text("ReplacementTransform", font=MONO, font_size=15, color=RED),
            Text("；", font=CN, font_size=15, color=GRAY_B),
            Text("run_time", font=MONO, font_size=15, color=GRAY_B),
            Text(" 来自 ", font=CN, font_size=15, color=GRAY_B),
            Text("Animation", font=MONO, font_size=15, color=GRAY_B),
        ).arrange(RIGHT, buff=0.04).to_edge(DOWN, buff=0.32)
        self.play(FadeIn(summary), run_time=0.6)
        self.wait(1.5)
