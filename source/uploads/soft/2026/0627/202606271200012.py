from manim import *

CN = "STLiti"
MONO = "Consolas"


class ParallelCheck(Scene):
    """平行判别：行列式 D=0 时两线平行，内置函数抛 ValueError。"""

    def construct(self):
        header = VGroup(
            Text("平行判别：", font=CN, font_size=28, color=BLUE_B),
            Text("D = 0 -> ", font=MONO, font_size=20, color=BLUE_B),
            Text("无唯一交点", font=CN, font_size=20, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.35)
        self.play(FadeIn(header), run_time=0.5)

        ax = Axes(x_range=[-6, 6, 1], y_range=[-4, 4, 1],
                  x_length=10.5, y_length=5.0,
                  axis_config={"color": GREY_B, "stroke_width": 1.2}, tips=False)
        ax.add_coordinates()

        l1 = ax.plot(lambda x: (2 / 3) * x, x_range=[-6, 6], color=RED).set_stroke(width=4)
        l2_start = ax.plot(lambda x: -x + 1, x_range=[-3, 4], color=BLUE).set_stroke(width=4)
        l2_end = ax.plot(lambda x: (2 / 3) * x - 2.2, x_range=[-3, 6], color=BLUE).set_stroke(width=4)
        self.play(Create(ax), Create(l1), Create(l2_start), run_time=1.0)

        # 把蓝线转成与红线平行（同斜率 2/3，不同截距）
        self.play(Transform(l2_start, l2_end), run_time=1.6)
        self.wait(0.3)

        det = VGroup(
            Text("D = a1*b2 - a2*b1 = ", font=MONO, font_size=18, color=GOLD),
            Text("0", font=MONO, font_size=18, color=YELLOW),
            Text("  平行，无唯一交点", font=CN, font_size=18, color=YELLOW),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 2.85)
        self.play(FadeIn(det), run_time=0.6)

        code = VGroup(
            Text("try:", font=MONO, font_size=17, color=TEAL),
            Text("    line_intersection(l1, l2)", font=MONO, font_size=17, color=TEAL),
            Text("except ValueError:", font=MONO, font_size=17, color=MAROON),
            Text("    无唯一交点", font=CN, font_size=16, color=MAROON),
        ).arrange(DOWN, buff=0.08, aligned_edge=LEFT).move_to(RIGHT * 3.8 + UP * 1.1)
        self.play(FadeIn(code), run_time=0.7)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=YELLOW),
            Text("ValueError: The lines are parallel", font=MONO, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.08).move_to(DOWN * 3.5)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.5)
