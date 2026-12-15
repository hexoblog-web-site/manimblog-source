from manim import *

CN = "STLiti"
MONO = "Consolas"


class AnimationParams(Scene):
    """run_time / rate_func / lag_ratio 三个旋钮。"""

    def construct(self):
        title = Text("动画的三个旋钮", font=CN, font_size=34, color=BLUE_B)
        title.to_edge(UP, buff=0.42)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        ax = Axes(
            x_range=[0, 1, 0.25], y_range=[0, 1, 0.5],
            x_length=4.0, y_length=2.1,
            axis_config={"stroke_color": GREY_B, "stroke_width": 2,
                         "include_tip": False, "tick_size": 0.04},
        ).move_to(LEFT * 3.55 + UP * 1.15)

        c_smooth = ax.plot(lambda x: smooth(x), x_range=[0, 1], color=BLUE, stroke_width=4)
        c_linear = ax.plot(lambda x: x, x_range=[0, 1], color=ORANGE, stroke_width=3)
        self.play(Create(ax), run_time=0.5)
        self.play(Create(c_smooth), Create(c_linear), run_time=1.0)

        def legend(y, col, name):
            dash = Line(ORIGIN, RIGHT * 0.42, color=col, stroke_width=4)
            lab = Text(name, font=MONO, font_size=21, color=col)
            return VGroup(dash, lab).arrange(RIGHT, buff=0.16).move_to(LEFT * -0.35 + UP * y)

        lg1 = legend(1.95, BLUE, "smooth")
        lg2 = legend(1.45, ORANGE, "linear")
        self.play(FadeIn(lg1, shift=LEFT * 0.1), FadeIn(lg2, shift=LEFT * 0.1), run_time=0.6)

        cap = Text("横轴时间，纵轴完成度", font=CN, font_size=19, color=GREY_B)
        cap.next_to(ax, DOWN, buff=0.22)
        self.play(FadeIn(cap), run_time=0.5)

        rows = VGroup(
            self.mk_row("run_time", "默认 1.0 秒", BLUE, CN),
            self.mk_row("rate_func", "默认 smooth", TEAL, CN),
            self.mk_row("lag_ratio", "Animation 0.0 / Create 1.0", ORANGE, MONO),
        ).arrange(DOWN, buff=0.42, aligned_edge=LEFT).move_to(RIGHT * 3.55 + UP * 1.2)
        for r in rows:
            self.play(FadeIn(r, shift=LEFT * 0.12), run_time=0.4)
        self.wait(0.4)

        def block(n, col):
            g = VGroup(*[Square(side_length=0.52, stroke_color=col, stroke_width=2.5,
                                fill_color=col, fill_opacity=0.22) for _ in range(n)])
            return g.arrange(RIGHT, buff=0.1)

        g1 = block(1, BLUE).move_to(LEFT * 4.6 + DOWN * 1.9)
        g2 = block(1, TEAL).move_to(LEFT * 1.7 + DOWN * 1.9)
        g3 = block(4, ORANGE).move_to(RIGHT * 2.6 + DOWN * 1.9)

        n1 = Text("run_time=1.0", font=MONO, font_size=19, color=BLUE)
        n2 = Text("run_time=2.2 linear", font=MONO, font_size=19, color=TEAL)
        n3 = Text("lag_ratio=1.0", font=MONO, font_size=19, color=ORANGE)
        for g, n in [(g1, n1), (g2, n2), (g3, n3)]:
            n.next_to(g, DOWN, buff=0.22)

        self.play(Create(g1), FadeIn(n1), run_time=1.0)
        self.play(Create(g2), FadeIn(n2), run_time=2.2, rate_func=linear)
        self.play(Create(g3), FadeIn(n3), run_time=2.6)
        self.wait(0.6)

        tip = Text("Create 内部 lag_ratio 就是 1.0，子对象依次画出", font=CN, font_size=20, color=YELLOW)
        tip.move_to(DOWN * 3.15)
        self.play(FadeIn(tip, shift=UP * 0.15), run_time=0.7)
        self.wait(2.0)

    @staticmethod
    def mk_row(key, val, col, vfont=CN):
        k = Text(key, font=MONO, font_size=26, color=col)
        v = Text(val, font=vfont, font_size=20, color=GREY_B)
        return VGroup(k, v).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
