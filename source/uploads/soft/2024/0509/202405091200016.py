from manim import *
import numpy as np

CN = "STLiti"
MONO = "Consolas"

QUADS = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
COLS = [TEAL, ORANGE, PURPLE, RED_B]


class RightAngleQuadrant(Scene):
    """quadrant 选的是沿每条线往哪一端走，不是平面上的四个象限。"""

    def construct(self):
        title = VGroup(
            Text("quadrant", font=MONO, font_size=32, color=BLUE_B),
            Text(" 不是象限，是两条线各取哪一端", font=CN, font_size=30, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16)
        title.to_edge(UP, buff=0.32)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        # ---- 第一幕：四组 quadrant ----
        O = np.array([-3.2, 0.0, 0.0])
        l1 = Line(LEFT * 2.2, RIGHT * 2.2, color=GREY_B, stroke_width=2).shift(O)
        l2 = Line(DOWN * 1.9, UP * 1.9, color=GREY_B, stroke_width=2).shift(O)
        act1 = VGroup(l1, l2, Dot(O, radius=0.05, color=GREY_A))
        self.play(Create(l1), Create(l2), run_time=0.7)
        self.play(GrowFromCenter(act1[2]), run_time=0.3)

        for q, col in zip(QUADS, COLS):
            ra = RightAngle(l1, l2, length=0.55, quadrant=q, color=col)
            lab = Text("(%d, %d)" % q, font=MONO, font_size=16, color=col)
            lab.move_to(O + RIGHT * (q[0] * 1.05) + UP * (q[1] * 1.05))
            act1.add(ra, lab)
            self.play(Create(ra), FadeIn(lab), run_time=0.5)

        notes = [
            ("第一项取 line1 的哪一端", "+1 是 end，-1 是 start", TEAL),
            ("第二项取 line2 的哪一端", "两条线各自独立选", ORANGE),
            ("四种组合 = 四个角", "跟坐标系象限没关系", GREY_B),
        ]
        y = 1.35
        for head, note, col in notes:
            h = Text(head, font=CN, font_size=19, color=col)
            h.move_to(RIGHT * 1.1 + UP * y, aligned_edge=LEFT)
            n = Text(note, font=CN, font_size=16, color=GREY_B)
            n.next_to(h, DOWN, buff=0.08, aligned_edge=LEFT)
            act1.add(h, n)
            self.play(FadeIn(h, shift=RIGHT * 0.1), FadeIn(n), run_time=0.45)
            y -= 0.95

        self.wait(1.6)

        # ---- 第二幕：非垂直的两条线 ----
        self.play(FadeOut(act1), run_time=0.7)

        sub = Text("夹角不是 90° 时它照样画", font=CN, font_size=22, color=RED_B)
        sub.next_to(title, DOWN, buff=0.12)
        self.play(FadeIn(sub), run_time=0.5)

        O2 = np.array([-3.0, -0.75, 0.0])
        L2 = 2.8
        a1 = Line(O2, O2 + RIGHT * L2, color=GREY_B, stroke_width=2)
        a2 = Line(O2, O2 + L2 * np.array([0.5, 0.866, 0]), color=GREY_B, stroke_width=2)
        self.play(Create(a1), Create(a2), run_time=0.7)

        ra2 = RightAngle(a1, a2, length=0.8, quadrant=(1, 1), color=RED_B)
        ra2.set_stroke(width=5)
        self.play(Create(ra2), run_time=0.7)

        arc = Arc(radius=1.5, start_angle=0, angle=PI / 3,
                  arc_center=O2, color=YELLOW, stroke_width=2)
        val = Text("60", font=MONO, font_size=18, color=YELLOW)
        val.move_to(O2 + 1.72 * np.array([np.cos(PI / 6), np.sin(PI / 6), 0]))
        self.play(Create(arc), FadeIn(val), run_time=0.6)

        warn = Text("两线不垂直，它不报错，肘形跟着变形", font=CN,
                    font_size=20, color=RED_B)
        warn.move_to(RIGHT * 1.05 + UP * 0.75, aligned_edge=LEFT)
        self.play(FadeIn(warn, shift=RIGHT * 0.1), run_time=0.6)

        tail = Text("看上去是个直角标记，其实只有 60", font=CN,
                    font_size=18, color=GREY_A)
        tail.next_to(warn, DOWN, buff=0.3, aligned_edge=LEFT)
        self.play(FadeIn(tail), run_time=0.5)

        last = Text("两线平行时返回空对象，Create 什么都不画", font=CN,
                    font_size=18, color=YELLOW)
        last.to_edge(DOWN, buff=0.45)
        self.play(FadeIn(last, shift=UP * 0.1), run_time=0.6)
        self.wait(2.4)
