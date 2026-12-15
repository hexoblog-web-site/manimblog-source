import numpy as np
from manim import *
from manim.utils.rate_functions import linear

CN = "STLiti"
MONO = "Consolas"


class CurvePathDemo(Scene):
    """0.22.1 MoveAlongPath：对象沿任意曲线路径运动，rate_func 仍可用。"""

    def construct(self):
        header = VGroup(
            Text("曲线路径：", font=CN, font_size=28, color=YELLOW),
            Text("MoveAlongPath", font=MONO, font_size=23, color=YELLOW),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.45)
        sub = Text("path_arc 只能走圆弧；任意曲线要交给 MoveAlongPath", font=CN,
                   font_size=16.5, color=GREY_B).next_to(header, DOWN, buff=0.28)
        self.play(FadeIn(header), FadeIn(sub), run_time=0.6)

        axes = Axes(
            x_range=[-3, 3, 1], y_range=[-2, 2, 1],
            x_length=10, y_length=5.2,
            axis_config={"color": GREY_B, "include_tip": False},
        ).move_to(DOWN * 0.3)
        self.play(Create(axes), run_time=0.8)

        curve = axes.plot(lambda x: 1.4 * np.sin(x), x_range=[-3, 3], color=TEAL,
                          stroke_width=4)
        self.play(Create(curve), run_time=1.2)

        dot = Dot(color=YELLOW, radius=0.16).move_to(curve.get_start())
        self.play(FadeIn(dot), run_time=0.4)

        self.play(MoveAlongPath(dot, curve, rate_func=linear), run_time=4)

        foot = VGroup(
            Text("y=1.4sin(x)：对象沿曲线匀速走完，rate_func 控制快慢节奏", font=CN,
                 font_size=15, color=GOLD),
        ).arrange(RIGHT).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(foot), run_time=0.5)
        self.wait(1.0)
