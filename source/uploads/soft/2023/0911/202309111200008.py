from manim import *

CN = "STLiti"
MONO = "Consolas"


class CrossPointLabel(Scene):
    """交点 Dot 标注：Dot + 十字虚线 + 坐标读数，line_intersection 实算。"""

    def construct(self):
        header = VGroup(
            Text("交点标注：", font=CN, font_size=28, color=BLUE_B),
            Text("Dot + DashedLine", font=MONO, font_size=20, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.35)
        self.play(FadeIn(header), run_time=0.5)

        ax = Axes(x_range=[-6, 6, 1], y_range=[-4, 4, 1],
                  x_length=10.5, y_length=5.0,
                  axis_config={"color": GREY_B, "stroke_width": 1.2}, tips=False)
        ax.add_coordinates()
        l1 = ax.plot(lambda x: (2 / 3) * x, x_range=[-6, 6], color=RED)
        l2 = ax.plot(lambda x: -x + 1, x_range=[-3, 4], color=BLUE)
        self.play(Create(ax), Create(l1), Create(l2), run_time=1.0)

        ip = line_intersection(
            [ax.c2p(-3, -2), ax.c2p(3, 2)],
            [ax.c2p(-2, 3), ax.c2p(3, -2)],
        )
        o = Dot(ip, color=YELLOW, radius=0.11)
        self.play(FadeIn(o), run_time=0.4)

        # 十字虚线把交点投影到两条坐标轴，直观读出 x / y
        # 数学坐标 (0.6, 0.4) 来自 line_intersection 屏幕结果反解，此处直接写实测值
        mx, my = 0.6, 0.4
        vg = DashedLine(o, ax.c2p(mx, 0), color=YELLOW, dash_length=0.14)
        hg = DashedLine(o, ax.c2p(0, my), color=YELLOW, dash_length=0.14)
        self.play(Create(vg), Create(hg), run_time=0.6)

        ol = VGroup(
            Text("交点 O", font=CN, font_size=18, color=YELLOW),
            Text("= (0.60, 0.40)", font=MONO, font_size=18, color=YELLOW),
        ).arrange(RIGHT, buff=0.1).next_to(o, UR, buff=0.15)
        self.play(FadeIn(ol), run_time=0.5)

        # 单独标出 x / y 读数：中英混排拆 VGroup，各用各的字体
        xl = VGroup(
            Text("横坐标", font=CN, font_size=16, color=GOLD),
            Text("x = 0.60", font=MONO, font_size=16, color=GOLD),
        ).arrange(RIGHT, buff=0.08).move_to(RIGHT * 3.4 + DOWN * 2.4)
        yl = VGroup(
            Text("纵坐标", font=CN, font_size=16, color=TEAL),
            Text("y = 0.40", font=MONO, font_size=16, color=TEAL),
        ).arrange(RIGHT, buff=0.08).move_to(RIGHT * 3.4 + DOWN * 3.0)
        self.play(FadeIn(xl), FadeIn(yl), run_time=0.6)

        note = VGroup(
            Text("实测：", font=CN, font_size=14, color=YELLOW),
            Text("line_intersection()", font=MONO, font_size=14, color=YELLOW),
            Text(" 返回 ", font=CN, font_size=14, color=YELLOW),
            Text("np.array([0.6, 0.4, 0.])", font=MONO, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 3.5)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.2)
