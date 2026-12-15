from manim import *

CN = "STLiti"
MONO = "Consolas"


class ChineseLimit(Scene):
    """0.22.1 实跑：中文不能进 LaTeX，正解是 Text + MathTex 混排。"""

    def construct(self):
        title = VGroup(
            Text("中文限制与混排正解", font=CN, font_size=34, color=BLUE_B),
            Text("  Text(font=\"STLiti\") + MathTex", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.2).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.6)

        bad = VGroup(
            Text("错：", font=CN, font_size=22, color=MAROON),
            VGroup(
                Text('MathTex("', font=MONO, font_size=19, color=MAROON),
                Text("中文", font=CN, font_size=19, color=MAROON),
                Text('")  ->  Unicode ', font=MONO, font_size=19, color=MAROON),
                Text("报错", font=CN, font_size=19, color=MAROON),
            ).arrange(RIGHT, buff=0.02),
        ).arrange(RIGHT, buff=0.1).move_to(UP * 2.2)
        self.play(FadeIn(bad), run_time=0.5)

        bad2 = VGroup(
            Text("错：", font=CN, font_size=22, color=MAROON),
            VGroup(
                Text('MathTex(r"', font=MONO, font_size=19, color=MAROON),
                Text("\\text{", font=MONO, font_size=19, color=MAROON),
                Text("能量", font=CN, font_size=19, color=MAROON),
                Text("}", font=MONO, font_size=19, color=MAROON),
                Text('")  ->  ', font=MONO, font_size=19, color=MAROON),
                Text("同样报错", font=CN, font_size=19, color=MAROON),
            ).arrange(RIGHT, buff=0.02),
        ).arrange(RIGHT, buff=0.1).next_to(bad, DOWN, buff=0.4)
        self.play(FadeIn(bad2), run_time=0.5)

        good = VGroup(
            Text("对：", font=CN, font_size=22, color=GREEN),
            Text("VGroup(", font=MONO, font_size=19, color=TEAL),
            Text("Text", font=MONO, font_size=19, color=TEAL),
            Text(" + ", font=MONO, font_size=19, color=GREY_B),
            Text("MathTex", font=MONO, font_size=19, color=TEAL),
            Text(").arrange(RIGHT)", font=MONO, font_size=19, color=TEAL),
        ).arrange(RIGHT, buff=0.08).move_to(UP * 0.3)
        self.play(FadeIn(good), run_time=0.5)

        mixed = VGroup(
            Text("质能方程：", font=CN, font_size=40, color=BLUE_B),
            MathTex(r"E = mc^2", font_size=40),
        ).arrange(RIGHT, buff=0.2).move_to(DOWN * 1.3)
        self.play(Write(mixed), run_time=1.0)

        note = VGroup(
            Text("中文交给 STLiti 的 Text，公式交给 MathTex，", font=CN, font_size=18, color=GREY_B),
            Text("VGroup(...).arrange(RIGHT)", font=MONO, font_size=18, color=TEAL),
            Text(" 并排不错位。", font=CN, font_size=18, color=GREY_B),
        ).arrange(RIGHT, buff=0.1).move_to(DOWN * 3.0)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.5)
