from manim import *

CN = "STLiti"
MONO = "Consolas"


class CoincidentCheck(Scene):
    """重合判别：D=0 且系数成比例；内置函数仍抛 ValueError，需自己加判据。"""

    def construct(self):
        header = VGroup(
            Text("重合判别：", font=CN, font_size=28, color=BLUE_B),
            Text("D = 0 ", font=MONO, font_size=19, color=BLUE_B),
            Text("且系数成比例", font=CN, font_size=19, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.35)
        self.play(FadeIn(header), run_time=0.5)

        ax = Axes(x_range=[-6, 6, 1], y_range=[-4, 4, 1],
                  x_length=10.5, y_length=5.0,
                  axis_config={"color": GREY_B, "stroke_width": 1.2}, tips=False)
        ax.add_coordinates()

        # 红线宽、蓝线窄，重合时两条都看得见
        l1 = ax.plot(lambda x: (2 / 3) * x, x_range=[-6, 6], color=RED).set_stroke(width=8)
        l2_start = ax.plot(lambda x: (2 / 3) * x + 1.6, x_range=[-6, 6], color=BLUE).set_stroke(width=3)
        l2_end = ax.plot(lambda x: (2 / 3) * x, x_range=[-6, 6], color=BLUE).set_stroke(width=3)
        self.play(Create(ax), Create(l1), Create(l2_start), run_time=1.0)
        self.play(Transform(l2_start, l2_end), run_time=1.5)
        self.wait(0.3)

        cond = VGroup(
            Text("D = a1*b2 - a2*b1 = ", font=MONO, font_size=17, color=GOLD),
            Text("0", font=MONO, font_size=17, color=YELLOW),
            Text("  且  ", font=CN, font_size=17, color=GOLD),
            Text("a1*c2 - a2*c1 = ", font=MONO, font_size=17, color=GOLD),
            Text("0", font=MONO, font_size=17, color=YELLOW),
        ).arrange(RIGHT, buff=0.03).move_to(DOWN * 2.75)
        self.play(FadeIn(cond), run_time=0.6)

        res = VGroup(
            Text("重合：", font=CN, font_size=19, color=MAROON),
            Text("无穷多交点", font=CN, font_size=19, color=MAROON),
        ).arrange(RIGHT, buff=0.1).move_to(DOWN * 3.3)
        self.play(FadeIn(res), run_time=0.5)

        note = VGroup(
            Text("实测：", font=CN, font_size=14, color=YELLOW),
            Text("line_intersection", font=MONO, font_size=14, color=YELLOW),
            Text(" 重合也抛 ", font=CN, font_size=14, color=YELLOW),
            Text("ValueError", font=MONO, font_size=14, color=YELLOW),
            Text("，分不清平行/重合", font=CN, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.8)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.5)
