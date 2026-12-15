from manim import *

CN = "STLiti"
MONO = "Consolas"


class FullTracking(Scene):
    """综合追踪：同一 tracker 驱动动线、交点 Dot、十字准星与坐标读数。"""

    def construct(self):
        header = VGroup(
            Text("综合实战：", font=CN, font_size=28, color=BLUE_B),
            Text("直线交点实时追踪", font=CN, font_size=22, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.35)
        self.play(FadeIn(header), run_time=0.5)

        ax = Axes(x_range=[-6, 6, 1], y_range=[-4, 4, 1],
                  x_length=10.5, y_length=5.0,
                  axis_config={"color": GREY_B, "stroke_width": 1.2}, tips=False)

        t = ValueTracker(-2.0)                  # 控制动线端点 B=(3, t)
        l2 = ax.plot(lambda x: -x + 1, x_range=[-3, 4], color=BLUE)

        def a_pt():
            return ax.c2p(-4, -2)
        def b_pt():
            return ax.c2p(3, t.get_value())
        def moving_line():
            return Line(a_pt(), b_pt(), color=RED)
        l1 = always_redraw(moving_line)

        def cross_pt():
            return line_intersection([a_pt(), b_pt()],
                                     [ax.c2p(-3, 4), ax.c2p(3, -2)])

        # 屏幕坐标反解数学坐标：origin 是原点屏幕位置，ux/uy 是单位屏幕长度
        origin = ax.c2p(0, 0)
        ux = ax.c2p(1, 0)[0] - origin[0]
        uy = ax.c2p(0, 1)[1] - origin[1]
        def mx():
            return (cross_pt()[0] - origin[0]) / ux
        def my():
            return (cross_pt()[1] - origin[1]) / uy

        # 交点 + 十字准星：都从同一个 cross_pt() 取屏幕位置
        o = always_redraw(lambda: Dot(cross_pt(), color=YELLOW, radius=0.11))
        ol = Text("O", font=MONO, font_size=20, color=YELLOW)
        ol.add_updater(lambda m: m.next_to(cross_pt(), UR, buff=0.08))
        vg = always_redraw(lambda: DashedLine(
            cross_pt(), RIGHT * cross_pt()[0] + UP * origin[1],
            color=YELLOW, dash_length=0.14
        ))
        hg = always_redraw(lambda: DashedLine(
            cross_pt(), RIGHT * origin[0] + UP * cross_pt()[1],
            color=YELLOW, dash_length=0.14
        ))

        # 坐标读数用 Text（Pango 文本，不走 MathTex），只在关键帧刷新
        def readout():
            xr = VGroup(
                Text("交点横坐标 ", font=CN, font_size=16, color=GOLD),
                Text("x = %.2f" % mx(), font=MONO, font_size=16, color=GOLD),
            ).arrange(RIGHT, buff=0.08).move_to(LEFT * 4.0 + DOWN * 2.5)
            yr = VGroup(
                Text("交点纵坐标 ", font=CN, font_size=16, color=TEAL),
                Text("y = %.2f" % my(), font=MONO, font_size=16, color=TEAL),
            ).arrange(RIGHT, buff=0.08).move_to(RIGHT * 1.6 + DOWN * 2.5)
            return xr, yr

        xr, yr = readout()
        self.add(ax, l1, l2, o, ol, vg, hg, xr, yr)
        self.wait(0.5)
        self.play(t.animate.set_value(2.6), run_time=2.6)
        nr_x, nr_y = readout()
        self.play(ReplacementTransform(xr, nr_x), ReplacementTransform(yr, nr_y),
                  run_time=0.3)
        xr, yr = nr_x, nr_y
        self.play(t.animate.set_value(-2.8), run_time=2.8)
        nr_x, nr_y = readout()
        self.play(ReplacementTransform(xr, nr_x), ReplacementTransform(yr, nr_y),
                  run_time=0.3)
        xr, yr = nr_x, nr_y
        self.wait(0.5)

        fin = VGroup(
            Text("实测：", font=CN, font_size=14, color=YELLOW),
            Text("line_intersection", font=MONO, font_size=14, color=YELLOW),
            Text(" + ", font=CN, font_size=14, color=YELLOW),
            Text("always_redraw", font=MONO, font_size=14, color=YELLOW),
            Text(" = 交点逐帧跟随动线", font=CN, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.5)
        self.play(FadeIn(fin), run_time=0.5)
        self.wait(1.0)
