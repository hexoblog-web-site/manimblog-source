from manim import *

CN = "STLiti"
MONO = "Consolas"


class IntegerIncrement(Scene):
    """整数递增动画：set_value / increment_value 插值，Integer 每帧 round 成整数显示。"""

    def construct(self):
        title = VGroup(
            Text("整数递增动画", font=CN, font_size=30, color=BLUE_B),
            Text("  set_value / increment_value", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.6)

        num = Integer(0).scale(3.4).set_color(YELLOW)
        cap = VGroup(
            Text("计数：", font=CN, font_size=18, color=GRAY_B),
            Text("Integer", font=MONO, font_size=18, color=GRAY_B),
        ).arrange(RIGHT, buff=0.06).next_to(num, UP, buff=0.55)
        self.play(FadeIn(num), FadeIn(cap), run_time=0.6)

        for v in (3, 7, 12, 20):
            self.play(num.animate.set_value(v), run_time=0.7)
            self.wait(0.15)

        hint = VGroup(
            Text("increment_value(5)", font=MONO, font_size=17, color=TEAL),
            Text("  每次加 5", font=CN, font_size=17, color=TEAL),
        ).arrange(RIGHT, buff=0.08).next_to(num, DOWN, buff=0.75)
        self.play(FadeIn(hint), run_time=0.5)
        self.play(num.animate.increment_value(5), run_time=0.9)
        self.wait(1.2)
