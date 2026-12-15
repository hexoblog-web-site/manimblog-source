import numpy as np
from manim import *
from manim.utils.rate_functions import smooth, there_and_back

CN = "STLiti"
MONO = "Consolas"


class SmoothMoveSuite(Scene):
    """0.22.1 综合：弧线入场 + 曲线路径 + 缓动往返，三种平滑移动串起来。"""

    def construct(self):
        header = VGroup(
            Text("综合应用：", font=CN, font_size=28, color=YELLOW),
            Text("arc + path + rate_func", font=MONO, font_size=21, color=YELLOW),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.45)
        sub = Text("弧线入场 → 沿曲线走 → 缓动返回，一次串起来", font=CN,
                   font_size=17, color=GREY_B).next_to(header, DOWN, buff=0.28)
        self.play(FadeIn(header), FadeIn(sub), run_time=0.6)

        ball = Dot(color=YELLOW, radius=0.18).move_to(LEFT * 5 + DOWN * 2.4)
        self.play(FadeIn(ball), run_time=0.4)

        # ① 弧线入场：path_arc
        self.play(ball.animate(path_arc=PI / 2, run_time=1.8).move_to(LEFT * 3.2 + UP * 1.2))
        self.wait(0.2)

        # ② 沿曲线路径：MoveAlongPath
        axes = Axes(
            x_range=[-3, 3, 1], y_range=[-2, 2, 1],
            x_length=10, y_length=5.0,
            axis_config={"color": GREY_B, "include_tip": False},
        ).move_to(DOWN * 0.35)
        curve = axes.plot(lambda x: 1.3 * np.cos(x), x_range=[-3, 3], color=TEAL, stroke_width=3.5)
        self.play(Create(axes), Create(curve), run_time=1.2)
        self.play(MoveAlongPath(ball, curve, rate_func=smooth), run_time=3)

        # ③ 缓动返回：there_and_back，先去后回
        self.play(ball.animate(rate_func=there_and_back, run_time=2.2).move_to(UP * 2.0))

        foot = VGroup(
            Text("三种平滑移动：", font=CN, font_size=15, color=GOLD),
            Text("path_arc", font=MONO, font_size=15, color=GOLD),
            Text(" 弧线、", font=CN, font_size=15, color=GOLD),
            Text("MoveAlongPath", font=MONO, font_size=15, color=GOLD),
            Text(" 曲线、", font=CN, font_size=15, color=GOLD),
            Text("rate_func", font=MONO, font_size=15, color=GOLD),
            Text(" 缓动", font=CN, font_size=15, color=GOLD),
        ).arrange(RIGHT, buff=0.05).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(foot), run_time=0.5)
        self.wait(1.0)
