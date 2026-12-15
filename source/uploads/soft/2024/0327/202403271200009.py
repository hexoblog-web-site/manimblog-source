from manim import *

CN = "STLiti"
MONO = "Consolas"


class DashedLineStyles(Scene):
    """DashedLine 自身 points=0，虚线段是子对象；ratio 越大段越密。"""

    def construct(self):
        title = VGroup(
            Text("虚线样式", font=CN, font_size=32, color=BLUE_B),
            Text("  DashedLine(dash_length, dashed_ratio)", font=MONO, font_size=22, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        cases = [
            (0.2, 3, TEAL, "稀疏"),
            (0.5, 7, BLUE, "默认"),
            (0.8, 11, PURPLE, "密集"),
        ]
        for i, (ratio, count, col, note) in enumerate(cases):
            y = 1.8 - i * 1.55
            dl = DashedLine(LEFT * 2.0 + UP * y, RIGHT * 2.0 + UP * y,
                            dash_length=0.3, dashed_ratio=ratio, color=col)
            tag = VGroup(
                Text("dash_length=0.3, dashed_ratio=", font=MONO, font_size=16, color=col),
                Text(str(ratio), font=MONO, font_size=16, color=col),
                Text("  " + note, font=CN, font_size=16, color=GREY_A),
            ).arrange(RIGHT, buff=0.04).next_to(dl, RIGHT, buff=0.25)
            cnt = VGroup(
                Text("实测子段数 ", font=CN, font_size=14, color=GREY_A),
                Text(str(count), font=MONO, font_size=14, color=GREY_A),
            ).arrange(RIGHT, buff=0.05).next_to(tag, DOWN, buff=0.12)
            self.play(Create(dl), FadeIn(tag, shift=UP * 0.1), FadeIn(cnt),
                      run_time=0.6)

        tip1 = VGroup(
            Text("DashedLine", font=MONO, font_size=16, color=YELLOW),
            Text(" 构造后自身 ", font=CN, font_size=16, color=YELLOW),
            Text("points=0", font=MONO, font_size=16, color=YELLOW),
            Text("，虚线段是子对象", font=CN, font_size=16, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 2.55)
        tip2 = VGroup(
            Text("默认 ", font=CN, font_size=16, color=YELLOW),
            Text("dash_length=0.05, dashed_ratio=0.5", font=MONO, font_size=16, color=YELLOW),
            Text("；ratio 越大段越密", font=CN, font_size=16, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.05)
        self.play(FadeIn(tip1, shift=UP * 0.08), FadeIn(tip2, shift=UP * 0.08),
                  run_time=0.5)
        self.wait(2.4)
