from manim import *

CN = "STLiti"
MONO = "Consolas"


class PointAtAngle(Scene):
    """point_at_angle：实例方法，返回已乘 radius 的真实圆周坐标（0° 最右、逆时针）。"""

    def construct(self):
        title = VGroup(
            Text("圆上取点：", font=CN, font_size=28, color=BLUE_B),
            Text("Circle.point_at_angle()", font=MONO, font_size=20, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        c = Circle(radius=2, color=BLUE_B).shift(DOWN * 0.25)
        self.play(Create(c), run_time=1.0)

        data = [
            (0, "0°  (2, 0)", RED_B, RIGHT),
            (90, "90°  (0, 2)", TEAL, UP),
            (180, "180°  (-2, 0)", GOLD, LEFT),
            (270, "270°  (0, -2)", GREEN_B, DOWN),
        ]
        dots = VGroup()
        for deg, lab, col, direc in data:
            p = c.point_at_angle(deg * PI / 180) + DOWN * 0.25
            d = Dot(p, radius=0.11, color=col)
            lbl = Text(lab, font=MONO, font_size=15, color=col)
            lbl.next_to(p, direc * 0.72, buff=0.16)
            dots.add(VGroup(d, lbl))
        self.play(LaggedStart(*[FadeIn(x) for x in dots], lag_ratio=0.2), run_time=1.6)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=YELLOW),
            Text("radius=2", font=MONO, font_size=15, color=YELLOW),
            Text(" 时返回 (2,0)、(0,2) 等真实坐标，不是单位圆；", font=CN, font_size=15, color=YELLOW),
            Text("0°", font=MONO, font_size=15, color=YELLOW),
            Text(" 在最右，逆时针递增。", font=CN, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 3.65)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(1.0)
