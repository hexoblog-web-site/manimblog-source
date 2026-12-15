from manim import *

CN = "STLiti"
MONO = "Consolas"


class LineCrossBasic(Scene):
    """两直线求交：0.22.1 用顶层 line_intersection，不是 Line.intersect。"""

    def construct(self):
        header = VGroup(
            Text("两直线求交：", font=CN, font_size=28, color=BLUE_B),
            Text("line_intersection", font=MONO, font_size=22, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.35)
        self.play(FadeIn(header), run_time=0.5)

        ax = Axes(x_range=[-6, 6, 1], y_range=[-4, 4, 1],
                  x_length=10.5, y_length=5.0,
                  axis_config={"color": GREY_B, "stroke_width": 1.2}, tips=False)
        ax.add_coordinates()
        self.play(Create(ax), run_time=0.6)

        # l1: y = (2/3)x，l2: y = -x + 1
        l1 = ax.plot(lambda x: (2 / 3) * x, x_range=[-6, 6], color=RED)
        l2 = ax.plot(lambda x: -x + 1, x_range=[-3, 4], color=BLUE)
        self.play(Create(l1), Create(l2), run_time=1.2)

        # line_intersection 吃「每条直线的两点」，返回屏幕坐标 np.array([x,y,0])
        p1, p2 = ax.c2p(-3, -2), ax.c2p(3, 2)
        p3, p4 = ax.c2p(-2, 3), ax.c2p(3, -2)
        ip = line_intersection([p1, p2], [p3, p4])
        o = Dot(ip, color=YELLOW, radius=0.1)
        ol = Text("O", font=MONO, font_size=22, color=YELLOW).next_to(o, UR, buff=0.08)
        self.play(FadeIn(o), FadeIn(ol), run_time=0.5)

        vg = DashedLine(o, ax.c2p(0.6, 0), color=YELLOW, dash_length=0.14)
        hg = DashedLine(o, ax.c2p(0, 0.4), color=YELLOW, dash_length=0.14)
        self.play(Create(vg), Create(hg), run_time=0.6)

        cap = VGroup(
            Text("实测交点 ", font=CN, font_size=18, color=GOLD),
            Text("(0.60, 0.40)", font=MONO, font_size=18, color=GOLD),
        ).arrange(RIGHT, buff=0.1).move_to(DOWN * 3.2)
        self.play(FadeIn(cap), run_time=0.5)
        self.wait(1.5)
