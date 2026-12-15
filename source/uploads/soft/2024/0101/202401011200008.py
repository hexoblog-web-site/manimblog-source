from manim import *

CN = "STLiti"
MONO = "Consolas"


class RateFuncCurves(Scene):
    """0.22.1 实跑：rate_func 在 get_sub_alpha 里生效，不改 interpolate 收到的 alpha。"""

    def construct(self):
        title = VGroup(
            Text("rate_func 决定快慢节奏", font=CN, font_size=29, color=BLUE_B),
            Text("linear / smooth / there_and_back", font=MONO,
                 font_size=17, color=BLUE_B),
        ).arrange(RIGHT, buff=0.22).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.5)

        axes = Axes(
            x_range=[0, 1, 0.25], y_range=[0, 1, 0.25],
            x_length=4.5, y_length=2.7,
            axis_config={"stroke_color": GREY_B, "include_tip": False,
                         "font_size": 11},
        ).move_to([3.8, -0.45, 0])
        self.play(Create(axes), run_time=0.5)

        curves = VGroup(
            axes.plot(lambda t: t, color=BLUE_B),
            axes.plot(lambda t: smooth(t), color=TEAL),
            axes.plot(lambda t: there_and_back(t), color=GOLD),
        )
        self.play(LaggedStart(*[Create(c) for c in curves], lag_ratio=0.18),
                  run_time=1.3)

        legend = VGroup(
            Text("linear", font=MONO, font_size=14, color=BLUE_B),
            Text("smooth", font=MONO, font_size=14, color=TEAL),
            Text("there_and_back", font=MONO, font_size=14, color=GOLD),
        ).arrange(RIGHT, buff=0.35).move_to([3.8, 1.65, 0])
        self.play(FadeIn(legend), run_time=0.35)

        dots, names = VGroup(), VGroup()
        for i, (col, rf, nm) in enumerate([
            (BLUE_B, linear, "linear"),
            (TEAL, smooth, "smooth"),
            (GOLD, there_and_back, "there_and_back"),
        ]):
            y = 1.35 - i * 1.35
            track = Line([-6.2, y, 0], [-0.4, y, 0],
                         stroke_color=GREY_B, stroke_width=2)
            dot = Dot(color=col, radius=0.17).move_to([-6.2, y, 0])
            name = Text(nm, font=MONO, font_size=14, color=col).move_to(
                [-6.2, y + 0.42, 0])
            self.play(FadeIn(VGroup(track, dot, name)), run_time=0.25)
            self.play(dot.animate.shift(RIGHT * 5.6), run_time=1.1, rate_func=rf)
            dots.add(dot)
            names.add(name)

        note = VGroup(
            Text("实测：", font=CN, font_size=14, color=YELLOW),
            Text("interpolate", font=MONO, font_size=14, color=YELLOW),
            Text(" 收到的原始 alpha 相同，", font=CN, font_size=14, color=YELLOW),
            Text("get_sub_alpha", font=MONO, font_size=14, color=YELLOW),
            Text(" 里才被映射。", font=CN, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to([0, -3.15, 0])
        self.play(FadeIn(note), run_time=0.4)
        self.wait(0.7)
