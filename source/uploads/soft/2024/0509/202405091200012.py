from manim import *
import numpy as np

CN = "STLiti"
MONO = "Consolas"


class ElbowAsMark(Scene):
    """拿 Elbow 当直角标记：三行代码，还得自己算拐点。RightAngle 一行。"""

    def construct(self):
        title = VGroup(
            Text("Elbow", font=MONO, font_size=32, color=BLUE_B),
            Text(" 能当直角标记吗", font=CN, font_size=32, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16)
        title.to_edge(UP, buff=0.32)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        LX, RX, CY = -3.45, 3.45, 0.95

        def cross(cx):
            h = Line(LEFT * 1.95, RIGHT * 1.95, color=GREY_B, stroke_width=2)
            v = Line(DOWN * 1.35, UP * 1.35, color=GREY_B, stroke_width=2)
            return VGroup(h, v).move_to(RIGHT * cx + UP * CY)

        lc, rc = cross(LX), cross(RX)
        self.play(Create(lc), Create(rc), run_time=0.8)

        cap_l = Text("手动摆", font=CN, font_size=21, color=YELLOW)
        cap_l.move_to(RIGHT * LX + UP * (CY + 1.62))
        cap_r = Text("RightAngle 一行", font=CN, font_size=21, color=GREEN)
        cap_r.move_to(RIGHT * RX + UP * (CY + 1.62))
        self.play(FadeIn(cap_l), FadeIn(cap_r), run_time=0.5)

        C = np.array([LX, CY, 0.0])

        elbow = Elbow(width=0.6, color=YELLOW).move_to(C + RIGHT * 0.38 + UP * 0.38)
        self.play(Create(elbow), run_time=0.6)

        s1 = Text("1  Elbow(width=0.6)", font=MONO, font_size=17, color=YELLOW)
        s1.move_to(LEFT * 4.4 + DOWN * 1.55, aligned_edge=LEFT)
        self.play(FadeIn(s1, shift=RIGHT * 0.1), run_time=0.4)
        self.wait(0.4)

        s2 = Text("2  shift(-get_corner(UR))", font=MONO, font_size=17, color=YELLOW)
        s2.next_to(s1, DOWN, buff=0.22, aligned_edge=LEFT)
        self.play(FadeIn(s2, shift=RIGHT * 0.1), run_time=0.4)
        self.play(elbow.animate.shift(C - elbow.get_corner(UR)), run_time=0.9)

        s3 = Text("3  rotate(PI, about=ORIGIN)", font=MONO, font_size=17, color=YELLOW)
        s3.next_to(s2, DOWN, buff=0.22, aligned_edge=LEFT)
        self.play(FadeIn(s3, shift=RIGHT * 0.1), run_time=0.4)
        self.play(Rotate(elbow, PI, about_point=C), run_time=0.9)

        s4 = Text("RightAngle(l1, l2, length=0.6)", font=MONO, font_size=17, color=GREEN)
        s4.move_to(RIGHT * 2.5 + DOWN * 1.55, aligned_edge=LEFT)
        self.play(FadeIn(s4, shift=RIGHT * 0.1), run_time=0.4)
        ra = RightAngle(rc[0], rc[1], length=0.6, quadrant=(1, 1), color=GREEN)
        self.play(Create(ra), run_time=0.9)

        self.wait(0.4)
        verdict = Text("三行 vs 一行，中间还得自己算拐点在哪", font=CN,
                       font_size=21, color=RED_B)
        verdict.to_edge(DOWN, buff=0.42)
        self.play(FadeIn(verdict, shift=UP * 0.1), run_time=0.6)
        self.wait(2.4)
