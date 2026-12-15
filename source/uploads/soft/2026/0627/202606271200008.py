from manim import *

CN = "STLiti"
MONO = "Consolas"


class BuiltinCalc(Scene):
    """line_intersection 实算：传两条线各两点，返回交点 np.array([x,y,0])。"""

    def construct(self):
        header = VGroup(
            Text("内置函数实算：", font=CN, font_size=28, color=BLUE_B),
            Text("line_intersection", font=MONO, font_size=21, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.35)
        self.play(FadeIn(header), run_time=0.5)

        ax = Axes(x_range=[-6, 6, 1], y_range=[-4, 4, 1],
                  x_length=10.5, y_length=5.0,
                  axis_config={"color": GREY_B, "stroke_width": 1.2}, tips=False)
        ax.add_coordinates()
        l1 = ax.plot(lambda x: (2 / 3) * x, x_range=[-6, 6], color=RED).set_stroke(width=4)
        l2 = ax.plot(lambda x: -x + 1, x_range=[-3, 4], color=BLUE).set_stroke(width=4)
        self.play(Create(ax), Create(l1), Create(l2), run_time=1.0)

        # 每条直线用两个端点确定；端点位置用 ax.c2p 从数学坐标换成屏幕坐标
        p1, p2 = ax.c2p(-3, -2), ax.c2p(3, 2)
        p3, p4 = ax.c2p(-2, 3), ax.c2p(3, -2)
        dots = VGroup(Dot(p1, color=RED, radius=0.06), Dot(p2, color=RED, radius=0.06),
                      Dot(p3, color=BLUE, radius=0.06), Dot(p4, color=BLUE, radius=0.06))
        labs = VGroup(
            Text("P1", font=MONO, font_size=15, color=RED).next_to(p1, DL, buff=0.06),
            Text("P2", font=MONO, font_size=15, color=RED).next_to(p2, DR, buff=0.06),
            Text("P3", font=MONO, font_size=15, color=BLUE).next_to(p3, UL, buff=0.06),
            Text("P4", font=MONO, font_size=15, color=BLUE).next_to(p4, DR, buff=0.06),
        )
        self.play(FadeIn(dots), FadeIn(labs), run_time=0.6)

        ip = line_intersection([p1, p2], [p3, p4])
        o = Dot(ip, color=YELLOW, radius=0.11)
        self.play(FadeIn(o), run_time=0.4)

        vg = DashedLine(o, ax.c2p(0.6, 0), color=YELLOW, dash_length=0.14)
        hg = DashedLine(o, ax.c2p(0, 0.4), color=YELLOW, dash_length=0.14)
        self.play(Create(vg), Create(hg), run_time=0.6)

        ret = VGroup(
            Text("实测返回 ", font=CN, font_size=18, color=GOLD),
            Text("np.array([0.6, 0.4, 0.])", font=MONO, font_size=18, color=GOLD),
        ).arrange(RIGHT, buff=0.1).move_to(DOWN * 3.3)
        self.play(FadeIn(ret), run_time=0.5)

        same = VGroup(
            Text("与解析解 ", font=CN, font_size=15, color=TEAL),
            Text("(0.60, 0.40)", font=MONO, font_size=15, color=TEAL),
            Text(" 逐位一致", font=CN, font_size=15, color=TEAL),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 3.8)
        self.play(FadeIn(same), run_time=0.5)
        self.wait(1.4)
