from manim import *
import numpy as np

CN = "STLiti"
MONO = "Consolas"


class AlphaLinearVsSmooth(Scene):
    """rate_func 决定了 alpha 怎么走，正弦轨迹会被它改形。"""

    def construct(self):
        title = Text("rate_func 不是装饰", font=CN, font_size=32, color=BLUE_B)
        title.to_edge(UP, buff=0.28)
        self.play(FadeIn(title, shift=DOWN * 0.15), run_time=0.6)

        ax = Axes(x_range=[0, 1, 0.5], y_range=[0, 1, 0.5],
                  x_length=3.2, y_length=2.3,
                  axis_config={"color": GREY_B, "stroke_width": 2,
                               "include_ticks": False, "include_tip": True,
                               "tip_width": 0.12, "tip_height": 0.12})
        ax.move_to(LEFT * 3.7 + UP * 0.9)

        cu_lin = ax.plot(lambda t: linear(t), x_range=[0, 1], color=GREEN,
                         use_smoothing=False, stroke_width=3)
        cu_smo = ax.plot(lambda t: smooth(t), x_range=[0, 1], color=ORANGE,
                         use_smoothing=False, stroke_width=3)

        xl = Text("t / T", font=MONO, font_size=15, color=GREY_B)
        xl.next_to(ax.x_axis.get_right(), DOWN, buff=0.1)
        yl = Text("alpha", font=MONO, font_size=15, color=GREY_B)
        yl.next_to(ax.y_axis.get_top(), LEFT, buff=0.08)

        lg = VGroup(
            VGroup(Line(ORIGIN, RIGHT * 0.32, color=GREEN, stroke_width=3),
                   Text("linear", font=MONO, font_size=16, color=GREEN)).arrange(RIGHT, buff=0.12),
            VGroup(Line(ORIGIN, RIGHT * 0.32, color=ORANGE, stroke_width=3),
                   Text("smooth 默认", font=CN, font_size=16, color=ORANGE)).arrange(RIGHT, buff=0.12),
        ).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        lg.move_to(LEFT * 0.55 + UP * 1.7)

        self.play(Create(ax), FadeIn(xl), FadeIn(yl), run_time=0.7)
        self.play(Create(cu_lin), Create(cu_smo), FadeIn(lg), run_time=1.0)

        expl = VGroup(
            Text("alpha 是时间进度，0 到 1", font=CN, font_size=19, color=GREY_A),
            Text("rate_func 把它改写成另一条曲线", font=CN, font_size=19, color=GREY_A),
            Text("正弦位置会被这条曲线拉变形", font=CN, font_size=19, color=ORANGE),
        ).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
        expl.next_to(lg, DOWN, buff=0.55, aligned_edge=LEFT)
        self.play(FadeIn(expl, shift=RIGHT * 0.1), run_time=0.7)

        # 下方两条轨道
        yA, yB = -1.35, -2.15
        trA = Line(LEFT * 5.4 + UP * yA, RIGHT * 5.4 + UP * yA, color=GREY_C, stroke_width=2)
        trB = Line(LEFT * 5.4 + UP * yB, RIGHT * 5.4 + UP * yB, color=GREY_C, stroke_width=2)
        labA = Text("linear", font=MONO, font_size=17, color=GREEN)
        labA.next_to(trA, LEFT, buff=0.25)
        labB = Text("smooth", font=MONO, font_size=17, color=ORANGE)
        labB.next_to(trB, LEFT, buff=0.25)

        dA = Dot(trA.point_from_proportion(0.5), radius=0.13, color=GREEN)
        dB = Dot(trB.point_from_proportion(0.5), radius=0.13, color=ORANGE)

        self.play(Create(trA), Create(trB), FadeIn(labA), FadeIn(labB),
                  FadeIn(dA), FadeIn(dB), run_time=0.7)

        def move_on(track):
            def f(mob, alpha):
                mob.move_to(track.point_from_proportion(0.5 + 0.5 * np.sin(alpha * 2 * TAU)))
            return f

        aA = UpdateFromAlphaFunc(dA, move_on(trA), run_time=4.2, rate_func=linear)
        aB = UpdateFromAlphaFunc(dB, move_on(trB), run_time=4.2, rate_func=smooth)
        self.play(aA, aB, run_time=4.2)

        tip = Text("smooth 把中间压缩、两端拉长，球会在端点卡住", font=CN,
                   font_size=19, color=RED_B)
        tip.to_edge(DOWN, buff=0.28)
        self.play(FadeIn(tip, shift=UP * 0.1), run_time=0.6)
        self.wait(1.8)
