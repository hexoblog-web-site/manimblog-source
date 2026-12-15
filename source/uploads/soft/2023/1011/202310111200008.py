from manim import *

CN = "STLiti"
MONO = "Consolas"


class ListAnimation(Scene):
    """逐条出现动画：LaggedStart 对 BulletedList 每一项做 FadeIn，对比 lag_ratio。"""

    def construct(self):
        title = VGroup(
            Text("逐条动画：", font=CN, font_size=28, color=BLUE_B),
            Text("LaggedStart", font=MONO, font_size=22, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        left = BulletedList("alpha", "beta", "gamma", "delta", font_size=24, buff=0.35)
        right = BulletedList("alpha", "beta", "gamma", "delta", font_size=24, buff=0.35)
        left.move_to(UP * 0.3 + LEFT * 3.4)
        right.move_to(UP * 0.3 + RIGHT * 3.4)

        lcap = VGroup(
            Text("重叠多 ", font=CN, font_size=14, color=TEAL),
            Text("lag_ratio=0.1", font=MONO, font_size=14, color=TEAL),
        ).arrange(RIGHT, buff=0.04).next_to(left, UP, buff=0.5)
        rcap = VGroup(
            Text("逐个播 ", font=CN, font_size=14, color=GOLD),
            Text("lag_ratio=0.7", font=MONO, font_size=14, color=GOLD),
        ).arrange(RIGHT, buff=0.04).next_to(right, UP, buff=0.5)
        self.play(FadeIn(lcap), FadeIn(rcap), run_time=0.5)

        # 关键：把列表拆成 submobject 逐项交给 LaggedStart
        self.play(
            LaggedStart(*[FadeIn(item, shift=UP * 0.25) for item in left], lag_ratio=0.1),
            LaggedStart(*[FadeIn(item, shift=UP * 0.25) for item in right], lag_ratio=0.7),
            run_time=2.6,
        )

        note = VGroup(
            Text("实测：", font=CN, font_size=14, color=YELLOW),
            Text("LaggedStart", font=MONO, font_size=14, color=YELLOW),
            Text(" 默认 ", font=CN, font_size=14, color=YELLOW),
            Text("lag_ratio=0.05", font=MONO, font_size=14, color=YELLOW),
            Text("；值越大越接近逐个播完", font=CN, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.25)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)
