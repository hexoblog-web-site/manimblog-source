from manim import *

CN = "STLiti"
MONO = "Consolas"


class CompassBasics(Scene):
    """圆规基础：针固定、笔绕针转，about_point 指定旋转中心。0.22.1 实跑。"""

    def construct(self):
        title = VGroup(
            Text("圆规基础：两脚结构", font=CN, font_size=30, color=BLUE_B),
            Text("  Rotate · about_point", font=MONO, font_size=17, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.6)

        needle = np.array([-1.2, -0.6, 0.0])
        pen = needle + np.array([0.0, 2.1, 0.0])
        d1 = Dot(point=needle, radius=0.11, color=RED)
        d2 = Dot(point=pen, radius=0.11, color=GREEN)
        r = float(np.linalg.norm(pen - needle))
        dl = DashedLine(needle, pen, color=YELLOW, stroke_width=3)

        rmid = (needle + pen) / 2
        rcap = VGroup(
            Text("半径 r = ", font=CN, font_size=16, color=YELLOW),
            Text("%.2f" % r, font=MONO, font_size=16, color=YELLOW),
        ).arrange(RIGHT, buff=0.06).next_to(rmid, LEFT, buff=0.22)

        lab_pin = VGroup(
            Text("针 = ", font=CN, font_size=16, color=RED),
            Text("about_point", font=MONO, font_size=15, color=RED),
            Text("（不动）", font=CN, font_size=16, color=RED),
        ).arrange(RIGHT, buff=0.05).next_to(d1, DOWN, buff=0.32)
        lab_pen = VGroup(
            Text("笔 = ", font=CN, font_size=16, color=GREEN),
            Text("mobject", font=MONO, font_size=15, color=GREEN),
            Text("（旋转）", font=CN, font_size=16, color=GREEN),
        ).arrange(RIGHT, buff=0.05).next_to(d2, RIGHT, buff=0.25)

        self.play(FadeIn(d1, d2, dl, rcap, lab_pin, lab_pen), run_time=0.8)
        self.wait(0.3)

        def follow(z):
            z.become(DashedLine(d1.get_center(), d2.get_center(),
                                color=YELLOW, stroke_width=3))

        dl.add_updater(follow)
        self.play(
            Rotate(d2, about_point=needle, axis=OUT, angle=PI / 2, rate_func=linear),
            run_time=2.0,
        )
        dl.clear_updaters()

        cap = VGroup(
            Text("axis=OUT：笔从正上方转到正左方，", font=CN, font_size=15, color=BLUE_B),
            Text("angle=PI/2", font=MONO, font_size=14, color=BLUE_B),
            Text(" 是增量", font=CN, font_size=15, color=BLUE_B),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 1.75)
        self.play(FadeIn(cap), run_time=0.5)

        note = VGroup(
            Text("Rotate 签名：", font=CN, font_size=14, color=GRAY_B),
            Text("mobject, angle, axis=OUT, about_point=None", font=MONO, font_size=13, color=GRAY_B),
        ).arrange(RIGHT, buff=0.06).to_edge(DOWN, buff=0.42)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.6)
