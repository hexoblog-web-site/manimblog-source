from manim import *

CN = "STLiti"
MONO = "Consolas"


class LaggedStagger(Scene):
    """LaggedStart 错峰：上排两动画不同时长却同时到达；下排四个方块按 lag_ratio 错峰淡入。"""

    def construct(self):
        title = VGroup(
            Text("LaggedStart 错峰：", font=CN, font_size=27, color=BLUE_B),
            Text("lag_ratio", font=MONO, font_size=19, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        # 上排：两动画同时到达终点的经典编排
        top_label = VGroup(
            Text("同时到达：", font=CN, font_size=20, color=TEAL),
            Text("run_time=1 + ", font=MONO, font_size=15, color=TEAL),
            Text("延迟", font=CN, font_size=17, color=TEAL),
            Text(" 0.5", font=MONO, font_size=15, color=TEAL),
        ).arrange(RIGHT, buff=0.1).move_to([-2.0, 2.05, 0])
        self.play(FadeIn(top_label), run_time=0.4)

        guide = DashedLine(
            [3.0, 1.2, 0], [3.0, 2.6, 0], color=GREEN_B, stroke_width=2, dash_length=0.1
        )
        d1 = Dot([-2.8, 1.9, 0], color=RED_B, radius=0.11)
        d2 = Dot([-2.8, 1.35, 0], color=BLUE_B, radius=0.11)
        self.add(d1, d2, guide)
        self.play(
            LaggedStart(
                d1.animate(run_time=1.0).move_to([3.0, 1.9, 0]),
                d2.animate(run_time=0.5).move_to([3.0, 1.35, 0]),
                lag_ratio=0.5,
            ),
            run_time=1.6,
        )

        # 下排：四种颜色方块按 lag_ratio=0.25 错峰淡入
        bottom_label = VGroup(
            Text("错峰淡入：", font=CN, font_size=20, color=GOLD),
            Text("lag_ratio=0.25", font=MONO, font_size=15, color=GOLD),
        ).arrange(RIGHT, buff=0.12).move_to([-2.0, 0.25, 0])
        self.play(FadeIn(bottom_label), run_time=0.4)

        squares = VGroup(*[
            Square(side_length=0.8, color=c, fill_opacity=0.45).move_to([x, -1.2, 0])
            for x, c in zip([-4.2, -1.4, 1.4, 4.2], [RED_B, TEAL, GOLD, PURPLE_B])
        ])
        self.play(
            LaggedStart(*[FadeIn(s, shift=UP * 0.5) for s in squares], lag_ratio=0.25),
            run_time=2.0,
        )
        self.wait(0.5)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=YELLOW),
            Text("LaggedStart", font=MONO, font_size=14, color=YELLOW),
            Text(" 默认 ", font=CN, font_size=15, color=YELLOW),
            Text("lag_ratio=0.05", font=MONO, font_size=13, color=YELLOW),
            Text("，继承 ", font=CN, font_size=15, color=YELLOW),
            Text("AnimationGroup", font=MONO, font_size=13, color=YELLOW),
            Text("。", font=CN, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 2.85)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)
