from manim import *
import numpy as np

CN = "STLiti"
MONO = "Consolas"
UNIT = 10 / (4 * PI)


class CosineOverlay(Scene):
    """余弦叠加：sin 与 cos 同一坐标系，相差 pi/2 的相位。"""

    def construct(self):
        title = VGroup(
            Text("余弦叠加：", font=CN, font_size=26, color=BLUE_B),
            Text("sin", font=MONO, font_size=21, color=BLUE_B),
            Text(" 与 ", font=CN, font_size=22, color=BLUE_B),
            Text("cos", font=MONO, font_size=21, color=BLUE_B),
            Text(" 同图对比", font=CN, font_size=22, color=BLUE_B),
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
        self.play(Create(axes), FadeIn(labels), run_time=1.3)

        sine = axes.plot(np.sin, x_range=[0, 4 * PI, 0.05],
                         color=BLUE_B, stroke_width=4)
        cosine = axes.plot(np.cos, x_range=[0, 4 * PI, 0.05],
                           color=RED, stroke_width=4)
        self.play(Create(sine), run_time=2.0)
        self.play(Create(cosine), run_time=2.0)

        formulas = VGroup(
            MathTex(r"y=\sin(x)", font_size=27, color=BLUE_B).move_to(
                RIGHT * 5.0 + UP * 2.35),
            MathTex(r"y=\cos(x)", font_size=27, color=RED).move_to(
                RIGHT * 5.0 + UP * 1.75),
        )
        self.play(FadeIn(formulas), run_time=0.4)

        phase = DoubleArrow(
            axes.c2p(0, 1.35), axes.c2p(PI / 2, 1.35),
            buff=0.02, color=TEAL, stroke_width=2,
        )
        phase_label = MathTex(r"\pi/2", font_size=20, color=TEAL).move_to(
            axes.c2p(PI / 4, 1.62))
        self.play(Create(phase), FadeIn(phase_label), run_time=0.7)

        s_dot = Dot(sine.get_start(), radius=0.075, color=BLUE_B).set_z_index(5)
        c_dot = Dot(cosine.get_start(), radius=0.075, color=RED).set_z_index(5)
        self.play(
            AnimationGroup(
                MoveAlongPath(s_dot, sine),
                MoveAlongPath(c_dot, cosine),
                lag_ratio=0,
            ),
            run_time=2.4, rate_func=linear,
        )

        note = VGroup(
            Text("cos(x) = sin(x + ", font=CN, font_size=15, color=TEAL),
            MathTex(r"\pi/2", font_size=18, color=TEAL),
            Text(")：同一波形，整体左移 ", font=CN, font_size=15, color=TEAL),
            MathTex(r"\pi/2", font_size=18, color=TEAL),
            Text("。", font=CN, font_size=15, color=TEAL),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.25)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(0.8)
