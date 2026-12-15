from manim import *

CN = "STLiti"
MONO = "Consolas"


class TangentLineDemo(Scene):
    """alpha 是圆参数方程上的位置比例；d_alpha 取两点连线再 scale 到 length。"""

    def construct(self):
        title = VGroup(
            Text("切线样式", font=CN, font_size=32, color=BLUE_B),
            Text("  TangentLine(vmob, alpha, length)", font=MONO, font_size=23, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        circle = Circle(radius=1.6, color=RED).shift(DOWN * 0.4 + LEFT * 1.8)
        self.play(Create(circle), run_time=0.8)

        specs = [(0, GREEN), (0.125, YELLOW), (0.375, BLUE), (0.75, PURPLE)]
        for a, col in specs:
            tl = TangentLine(circle, alpha=a, length=5.5, color=col)
            badge = VGroup(
                Text("alpha=", font=MONO, font_size=18, color=col),
                Text(str(a), font=MONO, font_size=18, color=col),
                Text("  length=5.5", font=MONO, font_size=15, color=GREY_A),
            ).arrange(RIGHT, buff=0.05).move_to(UP * 2.35)
            self.play(Create(tl), FadeIn(badge), run_time=0.8)
            self.wait(0.7)
            self.play(FadeOut(badge), run_time=0.3)

        tip1 = VGroup(
            Text("alpha", font=MONO, font_size=16, color=YELLOW),
            Text(" 范围 ", font=CN, font_size=16, color=YELLOW),
            Text("0~1", font=MONO, font_size=16, color=YELLOW),
            Text(" 绕圆一周；", font=CN, font_size=16, color=YELLOW),
            Text("d_alpha", font=MONO, font_size=16, color=YELLOW),
            Text(" 默认 ", font=CN, font_size=16, color=YELLOW),
            Text("1e-6", font=MONO, font_size=16, color=YELLOW),
        ).arrange(RIGHT, buff=0.03).move_to(DOWN * 2.7)
        tip2 = VGroup(
            Text("TangentLine", font=MONO, font_size=16, color=YELLOW),
            Text(" 取 ", font=CN, font_size=16, color=YELLOW),
            Text("alpha±d_alpha", font=MONO, font_size=16, color=YELLOW),
            Text(" 两点连线再 ", font=CN, font_size=16, color=YELLOW),
            Text("scale", font=MONO, font_size=16, color=YELLOW),
            Text(" 到 ", font=CN, font_size=16, color=YELLOW),
            Text("length", font=MONO, font_size=16, color=YELLOW),
        ).arrange(RIGHT, buff=0.03).move_to(DOWN * 3.2)
        self.play(FadeIn(tip1, shift=UP * 0.08), FadeIn(tip2, shift=UP * 0.08),
                  run_time=0.5)
        self.wait(2.4)
