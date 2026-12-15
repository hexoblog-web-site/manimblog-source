from manim import *

CN = "STLiti"
MONO = "Consolas"


class TrackerFollow(Scene):
    """拖动驱动交点：ValueTracker 改截距，always_redraw 重建直线与交点 Dot。"""

    def construct(self):
        header = VGroup(
            Text("拖动驱动交点：", font=CN, font_size=28, color=BLUE_B),
            Text("ValueTracker + always_redraw", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.35)
        self.play(FadeIn(header), run_time=0.5)

        ax = Axes(x_range=[-6, 6, 1], y_range=[-4, 4, 1],
                  x_length=10.5, y_length=5.0,
                  axis_config={"color": GREY_B, "stroke_width": 1.2}, tips=False)
        ax.add_coordinates()

        k1, k2, b2 = 2 / 3, -1.0, 1.0
        tb = ValueTracker(-2.0)

        # l2 固定；l1 由 tracker 控制截距，每帧重画
        l2 = ax.plot(lambda x: k2 * x + b2, x_range=[-3, 4], color=BLUE)
        def red_line():
            return ax.plot(lambda x: k1 * x + tb.get_value(),
                           x_range=[-6, 6], color=RED)
        l1 = always_redraw(red_line)

        # 交点由 line_intersection 现算：传两条线各自的两点（屏幕坐标）
        def cross_pt():
            b = tb.get_value()
            return line_intersection(
                [ax.c2p(-3, k1 * -3 + b), ax.c2p(3, k1 * 3 + b)],
                [ax.c2p(-3, k2 * -3 + b2), ax.c2p(3, k2 * 3 + b2)],
            )
        o = always_redraw(lambda: Dot(cross_pt(), color=YELLOW, radius=0.11))
        # 文字标签只移动不重建：每帧新建 Text 会反复生成/删除 SVG，1080p60 下会触发守卫
        ol = Text("O", font=MONO, font_size=20, color=YELLOW)
        ol.add_updater(lambda m: m.next_to(cross_pt(), UR, buff=0.08))

        # 截距点 B 随 tracker 上下移动，标出「被拖动的那条线」
        bdot = Dot(ax.c2p(0, tb.get_value()), color=RED, radius=0.08)
        bdot.add_updater(lambda m: m.move_to(ax.c2p(0, tb.get_value())))
        blab = Text("B", font=MONO, font_size=18, color=RED)
        blab.add_updater(lambda m: m.next_to(ax.c2p(0, tb.get_value()), RIGHT, buff=0.08))

        self.add(ax, l1, l2, o, ol, bdot, blab)
        self.wait(0.5)
        self.play(tb.animate.set_value(2.0), run_time=2.4)
        self.play(tb.animate.set_value(-2.6), run_time=2.6)
        self.wait(0.6)

        note = VGroup(
            Text("实测：", font=CN, font_size=14, color=YELLOW),
            Text("tracker.animate.set_value", font=MONO, font_size=14, color=YELLOW),
            Text(" 逐帧推进，", font=CN, font_size=14, color=YELLOW),
            Text("always_redraw", font=MONO, font_size=14, color=YELLOW),
            Text(" 每帧重建交点和直线", font=CN, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.5)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(0.8)
