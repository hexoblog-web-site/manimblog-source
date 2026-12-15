from manim import *

CN = "STLiti"
MONO = "Consolas"


class LineStyles(Scene):
    """Line 的 start/end/path_arc：默认 path_arc=0，值越大越弯。"""

    def construct(self):
        title = VGroup(
            Text("直线样式", font=CN, font_size=32, color=BLUE_B),
            Text("  Line(start, end, path_arc)", font=MONO, font_size=24, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        specs = [
            (Line(LEFT * 2.2, RIGHT * 2.2, color=BLUE),
             "Line(LEFT*2.2, RIGHT*2.2)", "水平直线"),
            (Line(LEFT * 3.0, RIGHT * 3.0, color=TEAL),
             "Line(LEFT*3.0, RIGHT*3.0)", "更长直线"),
            (Line(LEFT * 2.2, ORIGIN, path_arc=0.5, color=GREEN),
             "path_arc=0.5", "轻微弯曲"),
            (Line(ORIGIN, RIGHT * 2.2, path_arc=1.5, color=PURPLE),
             "path_arc=1.5", "明显弯曲"),
        ]
        for i, (ln, code, note) in enumerate(specs):
            ln.shift(UP * (2.0 - i * 1.3))
            tag = VGroup(
                Text(code, font=MONO, font_size=15, color=ln.color),
                Text("  " + note, font=CN, font_size=15, color=GREY_A),
            ).arrange(RIGHT, buff=0.06).next_to(ln, RIGHT, buff=0.22)
            self.play(Create(ln), FadeIn(tag, shift=UP * 0.1), run_time=0.6)

        tip = VGroup(
            Text("path_arc", font=MONO, font_size=17, color=YELLOW),
            Text(" 默认 ", font=CN, font_size=17, color=YELLOW),
            Text("0", font=MONO, font_size=17, color=YELLOW),
            Text("：值越大越弯；直线也走贝塞尔曲线", font=CN, font_size=17, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.1)
        self.play(FadeIn(tip, shift=UP * 0.08), run_time=0.5)
        self.wait(2.4)
