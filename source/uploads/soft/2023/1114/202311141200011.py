from manim import *

CN = "STLiti"
MONO = "Consolas"


class BorderThenFillCircle(Scene):
    """DrawBorderThenFill 描边再填色：0.22.1 直接继承 Animation，无 stage_config 参数。"""

    def construct(self):
        title = VGroup(
            Text("DrawBorderThenFill", font=MONO, font_size=29, color=BLUE_B),
            Text("  描边 → 填色", font=CN, font_size=21, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.6)

        circle = Circle(radius=1.35, color=BLUE, fill_opacity=0.55).shift(UP * 0.5)
        self.play(DrawBorderThenFill(circle, run_time=3.0), run_time=3.0)
        self.wait(0.3)

        mini1 = Circle(radius=0.4, color=BLUE, stroke_width=5).shift(LEFT * 2.1 + DOWN * 1.5)
        mini2 = Circle(radius=0.4, color=BLUE, fill_opacity=0.55, stroke_width=5).shift(RIGHT * 2.1 + DOWN * 1.5)
        arrow = Arrow(mini1.get_right() + RIGHT * 0.15, mini2.get_left() + LEFT * 0.15,
                      buff=0.05, color=GREEN, stroke_width=3)
        lab1 = VGroup(
            Text("阶段 1", font=CN, font_size=15, color=YELLOW),
            Text(" 描边", font=CN, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).next_to(mini1, DOWN, buff=0.2)
        lab2 = VGroup(
            Text("阶段 2", font=CN, font_size=15, color=TEAL),
            Text(" 填色", font=CN, font_size=15, color=TEAL),
        ).arrange(RIGHT, buff=0.05).next_to(mini2, DOWN, buff=0.2)
        self.play(FadeIn(mini1, mini2, arrow, lab1, lab2), run_time=0.6)

        note = VGroup(
            Text("默认 ", font=CN, font_size=14, color=GRAY_B),
            Text("run_time=2", font=MONO, font_size=14, color=GRAY_B),
            Text("、", font=CN, font_size=14, color=GRAY_B),
            Text("rate_func=double_smooth", font=MONO, font_size=13, color=GRAY_B),
            Text("；无 ", font=CN, font_size=14, color=GRAY_B),
            Text("stage_config", font=MONO, font_size=13, color=GRAY_B),
        ).arrange(RIGHT, buff=0.03).to_edge(DOWN, buff=0.22)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.3)
