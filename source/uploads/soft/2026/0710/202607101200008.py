from manim import *

CN = "STLiti"
MONO = "Consolas"


class FlashColorsLines(Scene):
    """颜色与线数：num_lines 决定线条密度，color 决定颜色，flash_radius 从圆外起闪。"""

    def construct(self):
        header = VGroup(
            Text("颜色与线数：", font=CN, font_size=27, color=BLUE_B),
            Text("color / num_lines", font=MONO, font_size=21, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.4)
        self.play(FadeIn(header), run_time=0.5)

        configs = [
            (8, YELLOW, "YELLOW"),
            (16, RED, "RED"),
            (30, PURPLE, "PURPLE"),
        ]
        xs = [-4.0, 0.0, 4.0]
        circles = VGroup()
        labels = VGroup()
        for (n, col, name), x in zip(configs, xs):
            c = Circle(radius=0.9, color=col, stroke_width=3).move_to([x, 0.6, 0])
            lab = VGroup(
                Text(str(n), font=MONO, font_size=16, color=col),
                Text("条 / ", font=CN, font_size=16, color=col),
                Text(name, font=MONO, font_size=16, color=col),
            ).arrange(RIGHT, buff=0.05).move_to([x, -1.1, 0])
            circles.add(c)
            labels.add(lab)
        self.play(FadeIn(circles), FadeIn(labels), run_time=0.6)

        for (n, col, _), c in zip(configs, circles):
            self.play(Flash(c, num_lines=n, color=col,
                            flash_radius=0.9 + SMALL_BUFF,
                            line_length=0.55, line_stroke_width=4,
                            run_time=0.7), run_time=0.7)
            self.wait(0.15)

        cap = VGroup(
            Text("num_lines", font=MONO, font_size=17, color=GOLD),
            Text(" 越大越密；", font=CN, font_size=17, color=GOLD),
            Text("color", font=MONO, font_size=17, color=GOLD),
            Text(" 换颜色", font=CN, font_size=17, color=GOLD),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 3.1)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.0)
