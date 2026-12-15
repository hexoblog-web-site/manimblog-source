from manim import *

CN = "STLiti"
MONO = "Consolas"


class GroupVsSuccession(Scene):
    """AnimationGroup 并行 vs Succession 顺序：左右对照 3 个点同时动 / 逐个动。"""

    def construct(self):
        title = VGroup(
            Text("编排对照：", font=CN, font_size=28, color=BLUE_B),
            Text("AnimationGroup", font=MONO, font_size=18, color=BLUE_B),
            Text(" vs ", font=MONO, font_size=18, color=BLUE_B),
            Text("Succession", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        left_label = VGroup(
            Text("并行：", font=CN, font_size=22, color=TEAL),
            Text("lag_ratio=0", font=MONO, font_size=16, color=TEAL),
        ).arrange(RIGHT, buff=0.12).move_to([-3.3, 1.95, 0])
        right_label = VGroup(
            Text("顺序：", font=CN, font_size=22, color=GOLD),
            Text("lag_ratio=1", font=MONO, font_size=16, color=GOLD),
        ).arrange(RIGHT, buff=0.12).move_to([3.3, 1.95, 0])
        self.play(FadeIn(VGroup(left_label, right_label)), run_time=0.5)

        left_dots = VGroup(*[
            Dot([-4.8, y, 0], color=RED_B, radius=0.13)
            for y in [0.9, 0.0, -0.9]
        ])
        right_dots = VGroup(*[
            Dot([1.8, y, 0], color=PURPLE_B, radius=0.13)
            for y in [0.9, 0.0, -0.9]
        ])
        self.add(left_dots, right_dots)

        self.play(
            AnimationGroup(*[
                d.animate(run_time=1.2).shift(RIGHT * 3.2) for d in left_dots
            ]),
            run_time=1.2,
        )
        self.play(
            Succession(*[
                d.animate(run_time=0.4).shift(RIGHT * 3.2) for d in right_dots
            ]),
            run_time=1.2,
        )
        self.wait(0.4)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=YELLOW),
            Text("AnimationGroup", font=MONO, font_size=13, color=YELLOW),
            Text(" 默认并行；", font=CN, font_size=15, color=YELLOW),
            Text("Succession", font=MONO, font_size=13, color=YELLOW),
            Text(" 默认严格顺序，两者都继承 ", font=CN, font_size=15, color=YELLOW),
            Text("Animation", font=MONO, font_size=13, color=YELLOW),
            Text("。", font=CN, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 2.85)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)
