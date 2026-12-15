from manim import *

CN = "STLiti"
MONO = "Consolas"


class ParallelCase(Scene):
    """平行特殊情况：0.22.1 的 line_intersection 抛 ValueError，必须 try/except。"""

    def construct(self):
        header = VGroup(
            Text("平行特殊情况：", font=CN, font_size=28, color=BLUE_B),
            Text("try / except ValueError", font=MONO, font_size=19, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.35)
        self.play(FadeIn(header), run_time=0.5)

        ax = Axes(x_range=[-6, 6, 1], y_range=[-4, 4, 1],
                  x_length=10.5, y_length=5.0,
                  axis_config={"color": GREY_B, "stroke_width": 1.2}, tips=False)
        ax.add_coordinates()
        tk = ValueTracker(-1.5)                 # 动线斜率，从 -1.5 转到 0（平行）

        # l2 固定水平线 y=2；l1: y=k*x 过原点
        l2 = ax.plot(lambda x: 2, x_range=[-6, 6], color=BLUE)
        def moving_line():
            return ax.plot(lambda x: tk.get_value() * x,
                           x_range=[-6, 6], color=RED)
        l1 = always_redraw(moving_line)

        def cross_pt():
            k = tk.get_value()
            try:
                return line_intersection(
                    [ax.c2p(-3, -3 * k), ax.c2p(3, 3 * k)],
                    [ax.c2p(-3, 2), ax.c2p(3, 2)],
                )
            except ValueError:
                return None                     # 平行：无唯一交点

        o = Dot(color=YELLOW, radius=0.11)
        def update_o(m):
            pt = cross_pt()
            if pt is None or abs(pt[0]) > 8:
                m.set_opacity(0)                # 交点跑出画面或不存在，隐藏
            else:
                m.set_opacity(1).move_to(pt)
        o.add_updater(update_o)

        warn = VGroup(
            Text("平行：", font=CN, font_size=20, color=MAROON),
            Text("ValueError", font=MONO, font_size=20, color=MAROON),
            Text(" 无唯一交点", font=CN, font_size=20, color=MAROON),
        ).arrange(RIGHT, buff=0.08).move_to(DOWN * 2.8)
        warn.set_opacity(0)
        def update_warn(m):
            m.set_opacity(1 if abs(tk.get_value()) < 0.04 else 0)
        warn.add_updater(update_warn)

        self.add(ax, l1, l2, o, warn)
        self.wait(0.5)
        self.play(tk.animate.set_value(-0.4), run_time=2.0)
        self.play(tk.animate.set_value(0), run_time=2.2)   # 恰好平行
        self.wait(1.2)
        self.play(tk.animate.set_value(1.2), run_time=2.0)
        self.wait(0.6)

        note = VGroup(
            Text("实测：", font=CN, font_size=14, color=YELLOW),
            Text("line_intersection", font=MONO, font_size=14, color=YELLOW),
            Text(" 平行时抛 ", font=CN, font_size=14, color=YELLOW),
            Text("ValueError", font=MONO, font_size=14, color=YELLOW),
            Text("，不是返回 nan", font=CN, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.6)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(0.8)
