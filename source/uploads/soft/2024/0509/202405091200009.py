from manim import *
import numpy as np

CN = "STLiti"
MONO = "Consolas"


class ElbowAngleLab(Scene):
    """angle 是绕原点逆时针转的，所以转完位置也跑了。"""

    def construct(self):
        title = VGroup(
            Text("angle", font=MONO, font_size=32, color=BLUE_B),
            Text(" 绕原点转，不是原地转", font=CN, font_size=30, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16)
        title.to_edge(UP, buff=0.32)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        O = np.array([-3.15, -0.2, 0.0])
        W = 1.05
        R = W * np.sqrt(2)

        orbit = DashedVMobject(Circle(radius=R, color=GREY_C).move_to(O),
                               num_dashes=64, dashed_ratio=0.45)
        orbit.set_stroke(width=1.1, opacity=0.55)
        self.play(Create(orbit), run_time=0.7)
        self.play(GrowFromCenter(Dot(O, radius=0.045, color=GREY_A)), run_time=0.3)

        def corner_of(angle):
            return O + np.array([np.cos(angle) - np.sin(angle),
                                 np.sin(angle) + np.cos(angle), 0.0]) * W

        for a, lab in [(0, "0"), (PI / 2, "90"), (PI, "180"), (3 * PI / 2, "270")]:
            c = corner_of(a)
            d = (c - O) / np.linalg.norm(c - O)
            self.add(Dot(c, radius=0.035, color=GREY_B))
            t = Text(lab, font=MONO, font_size=15, color=GREY_B)
            t.move_to(c + d * 0.34)
            self.add(t)

        live = Elbow(width=W, angle=0, color=YELLOW).shift(O)
        live.set_stroke(width=4)
        rider = Dot(corner_of(0), radius=0.06, color=RED)
        self.play(Create(live), GrowFromCenter(rider), run_time=0.6)

        def spin(mob, alpha):
            ang = TAU * alpha
            mob.become(Elbow(width=W, angle=ang, color=YELLOW).shift(O))
            mob.set_stroke(width=4)

        def ride(mob, alpha):
            mob.move_to(corner_of(TAU * alpha))

        self.play(UpdateFromAlphaFunc(live, spin, run_time=4.0, rate_func=linear),
                  UpdateFromAlphaFunc(rider, ride, run_time=4.0, rate_func=linear),
                  run_time=4.0)

        notes = [
            ("拐点始终在这个圆上", "半径 = width x 1.414", YELLOW),
            ("形状跟着一起转", "所以位置也变了", GREY_B),
        ]
        y = 1.5
        for head, note, col in notes:
            h = Text(head, font=CN, font_size=19, color=col)
            h.move_to(RIGHT * 0.9 + UP * y, aligned_edge=LEFT)
            n = Text(note, font=CN, font_size=16, color=GREY_B)
            n.next_to(h, DOWN, buff=0.1, aligned_edge=LEFT)
            self.play(FadeIn(h, shift=RIGHT * 0.1), FadeIn(n), run_time=0.5)
            y -= 1.0

        fixed = Elbow(width=W, angle=0, color=TEAL).shift(O)
        fixed.set_stroke(width=4)
        ref = Elbow(width=W, angle=PI / 2, color=WHITE).shift(O)
        ref.set_stroke(width=2, opacity=0.45)
        self.play(Create(ref), run_time=0.4)
        self.play(Create(fixed), run_time=0.4)
        self.play(Rotate(fixed, PI / 2, about_point=O), run_time=1.4)
        self.play(FadeOut(ref), run_time=0.3)

        concl = Text("Elbow(width, angle) 就是绕原点逆时针转 angle", font=CN,
                     font_size=19, color=TEAL)
        concl.to_edge(DOWN, buff=0.45)
        self.play(FadeIn(concl, shift=UP * 0.1), run_time=0.6)
        self.wait(2.4)
