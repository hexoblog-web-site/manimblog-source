from manim import *

CN = "STLiti"
MONO = "Consolas"


class CustomLaunchedFlash(Scene):
    """0.22.1 无内置 FlashLaunched：用 Flash 沿路径逐点触发，实现发射式闪光。"""

    def construct(self):
        header = VGroup(
            Text("发射式闪光：", font=CN, font_size=27, color=TEAL),
            Text("FlashLaunched (custom)", font=MONO, font_size=20, color=TEAL),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.4)

        note = VGroup(
            Text("0.22.1 无内置 ", font=CN, font_size=16, color=GREY_B),
            Text("FlashLaunched", font=MONO, font_size=16, color=GREY_B),
            Text("，用 ", font=CN, font_size=16, color=GREY_B),
            Text("Flash", font=MONO, font_size=16, color=GREY_B),
            Text(" 序列自定义", font=CN, font_size=16, color=GREY_B),
        ).arrange(RIGHT, buff=0.05).next_to(header, DOWN, buff=0.22)
        self.play(FadeIn(header), FadeIn(note), run_time=0.5)

        path = DashedLine(LEFT * 5.2, RIGHT * 5.2, color=GREY_D,
                          dash_length=0.12).move_to(UP * 0.4)
        self.play(Create(path), run_time=0.5)

        dot = Dot(LEFT * 4.4 + UP * 0.4, color=YELLOW, radius=0.12)
        self.add(dot)

        checkpoints = [LEFT * 2.4 + UP * 0.4, ORIGIN + UP * 0.4,
                       RIGHT * 2.4 + UP * 0.4, RIGHT * 4.4 + UP * 0.4]
        for p in checkpoints:
            self.play(dot.animate.move_to(p), run_time=0.28)
            self.play(Flash(p, num_lines=14, color=YELLOW,
                            line_length=0.5, flash_radius=0.18,
                            run_time=0.4), run_time=0.4)
            self.wait(0.08)

        cap = VGroup(
            Text("沿路径逐点 ", font=CN, font_size=17, color=GOLD),
            Text("Flash", font=MONO, font_size=17, color=GOLD),
            Text(" = 发射式闪光", font=CN, font_size=17, color=GOLD),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 2.6)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.0)
