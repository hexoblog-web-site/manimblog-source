from manim import *

CN = "STLiti"
MONO = "Consolas"


class DetSolve(Scene):
    """解析解推导：行列式 D 判定 + 克拉默法则算出交点坐标。"""

    def construct(self):
        header = VGroup(
            Text("解析解推导：", font=CN, font_size=28, color=BLUE_B),
            Text("行列式 + 克拉默法则", font=CN, font_size=22, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.35)
        self.play(FadeIn(header), run_time=0.5)

        ax = Axes(x_range=[-6, 6, 1], y_range=[-4, 4, 1],
                  x_length=10.5, y_length=5.0,
                  axis_config={"color": GREY_B, "stroke_width": 1.2}, tips=False)
        l1 = ax.plot(lambda x: (2 / 3) * x, x_range=[-6, 6], color=RED).set_stroke(width=4)
        l2 = ax.plot(lambda x: -x + 1, x_range=[-3, 4], color=BLUE).set_stroke(width=4)
        self.play(Create(ax), Create(l1), Create(l2), run_time=1.0)

        # 两条直线的一般式：a*x + b*y + c = 0
        e1 = Text("l1: -4x + 6y + 0 = 0", font=MONO, font_size=19, color=RED)
        e2 = Text("l2:  5x + 5y - 5 = 0", font=MONO, font_size=19, color=BLUE)
        eqs = VGroup(e1, e2).arrange(DOWN, buff=0.10, aligned_edge=LEFT).move_to(RIGHT * 3.9 + UP * 1.3)
        self.play(FadeIn(eqs), run_time=0.6)

        # 行列式 D = a1*b2 - a2*b1，非 0 才有唯一交点
        det = VGroup(
            Text("D = a1*b2 - a2*b1 = ", font=MONO, font_size=18, color=GOLD),
            Text("-50 != 0", font=MONO, font_size=18, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 2.65)
        self.play(FadeIn(det), run_time=0.6)

        # 克拉默法则：x = (b1*c2 - b2*c1)/D, y = (c1*a2 - c2*a1)/D
        xrule = VGroup(
            Text("x = (b1*c2 - b2*c1)/D = ", font=MONO, font_size=17, color=TEAL),
            Text("0.60", font=MONO, font_size=17, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 3.2)
        yrule = VGroup(
            Text("y = (c1*a2 - c2*a1)/D = ", font=MONO, font_size=17, color=TEAL),
            Text("0.40", font=MONO, font_size=17, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 3.75)
        self.play(FadeIn(xrule), FadeIn(yrule), run_time=0.7)

        o = Dot(ax.c2p(0.6, 0.4), color=YELLOW, radius=0.11)
        self.play(FadeIn(o), run_time=0.5)
        self.wait(1.6)
