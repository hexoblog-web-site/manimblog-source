from manim import *
import numpy as np

CN = "STLiti"
MONO = "Consolas"
UNIT = 10 / (4 * PI)


class PlotSine(Scene):
    """plot 正弦：Axes.plot 返回 ParametricFunction，Create 逐点展开。"""

    def construct(self):
        title = VGroup(
            Text("Axes.plot：", font=CN, font_size=26, color=BLUE_B),
            Text("np.sin", font=MONO, font_size=21, color=BLUE_B),
            Text(" 直接画正弦曲线", font=CN, font_size=22, color=BLUE_B),
        ).arrange(RIGHT, buff=0.1).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        axes = Axes(
            x_range=[0, 4 * PI, PI / 2],
            y_range=[-2, 2, 1],
            x_length=10,
            y_length=4 * UNIT,
            tips=False,
            axis_config={"color": BLUE_B, "stroke_width": 2.5},
        ).shift(RIGHT * 1.0)
        labels = VGroup(
            Text("x", font=MONO, font_size=18, color=BLUE_B).next_to(
                axes.c2p(4 * PI, 0), RIGHT, buff=0.12),
            Text("y", font=MONO, font_size=18, color=BLUE_B).next_to(
                axes.c2p(0, 2), UP, buff=0.12),
            *[MathTex(r"\pi" if k == 1 else r"%d\pi" % k,
                      font_size=20, color=GREY_B).move_to(axes.c2p(k * PI, -0.32))
              for k in range(1, 5)],
        )
        self.play(Create(axes), FadeIn(labels), run_time=1.4)

        graph = axes.plot(
            np.sin, x_range=[0, 4 * PI, 0.05],
            color=YELLOW, stroke_width=4,
        )
        self.play(Create(graph), run_time=3.2)

        formula = MathTex(r"y=\sin(x)", font_size=30, color=RED).move_to(
            RIGHT * 5.0 + UP * 2.25)
        self.play(FadeIn(formula), run_time=0.4)

        dot = Dot(graph.get_start(), radius=0.08, color=YELLOW).set_z_index(5)
        self.play(MoveAlongPath(dot, graph), run_time=2.6, rate_func=linear)

        note = VGroup(
            Text("plot 返回 ", font=CN, font_size=15, color=TEAL),
            Text("ParametricFunction", font=MONO, font_size=14, color=TEAL),
            Text("；x_range 第三项 0.05 是采样步长，越小越光滑。", font=CN, font_size=15, color=TEAL),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.25)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(0.9)
