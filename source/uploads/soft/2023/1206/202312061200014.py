from manim import *

CN = "STLiti"
MONO = "Consolas"


class ColorFillSync(Scene):
    """颜色/填充同步过渡：形变时 fill_color 从 GREEN 插值到 BLUE，fill_opacity 同步变化。"""

    def construct(self):
        title = VGroup(
            Text("颜色与填充同步过渡", font=CN, font_size=30, color=BLUE_B),
            Text("  fill_color / fill_opacity", font=MONO, font_size=19, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.6)

        sq = Square(side_length=2.0, color=GREEN, fill_opacity=0.4).shift(UP * 0.55)
        ci = Circle(radius=1.05, color=BLUE, fill_opacity=0.6).move_to(sq.get_center())
        self.play(FadeIn(sq), run_time=0.6)

        alphas = [0.0, 0.25, 0.5, 0.75, 1.0]
        swatches = VGroup(*[
            VGroup(
                Square(side_length=0.42, fill_color=interpolate_color(GREEN, BLUE, a),
                       fill_opacity=0.9, stroke_width=1, stroke_color=WHITE),
                Text("a=%.2f" % a, font=MONO, font_size=12, color=GRAY_B),
            ).arrange(DOWN, buff=0.1)
            for a in alphas
        ]).arrange(RIGHT, buff=0.32).move_to(DOWN * 1.55)
        self.play(FadeIn(swatches, shift=UP * 0.1), run_time=0.6)

        cap0 = VGroup(
            Text("起始：", font=CN, font_size=17, color=GREEN),
            Text("GREEN", font=MONO, font_size=17, color=GREEN),
            Text("[0.514, 0.758, 0.404]", font=MONO, font_size=15, color=GREEN),
        ).arrange(RIGHT, buff=0.08).move_to(DOWN * 2.6)
        self.play(FadeIn(cap0), run_time=0.5)

        self.play(Transform(sq, ci), run_time=2.6)

        cap1 = VGroup(
            Text("结束：", font=CN, font_size=17, color=BLUE),
            Text("BLUE", font=MONO, font_size=17, color=BLUE),
            Text("[0.345, 0.769, 0.867]", font=MONO, font_size=15, color=BLUE),
        ).arrange(RIGHT, buff=0.08).move_to(DOWN * 2.6)
        self.play(FadeTransform(cap0, cap1), run_time=0.6)

        mid = VGroup(
            Text("中点 ", font=CN, font_size=14, color=YELLOW),
            Text("a=0.5", font=MONO, font_size=14, color=YELLOW),
            Text(" 的实测颜色 ", font=CN, font_size=14, color=YELLOW),
            Text("[0.429, 0.763, 0.635]", font=MONO, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).to_edge(DOWN, buff=0.16)
        self.play(FadeIn(mid), run_time=0.5)
        self.wait(1.3)
